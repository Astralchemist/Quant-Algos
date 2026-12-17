"""Stage-1 broad scan: many simple rule families, strict walk-forward gates.

All signals use completed bars only and enter at the next bar open. Costs are IC
2026 median spread by minute/hour plus $7-8/lot commission and real swap.
P&L is normalised by ATR at entry, so results are comparable across symbols and
volatility regimes.

Output: results/scan.csv with every config and its fit/val/test/forward stats.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import sys
from multiprocessing import Pool, set_start_method
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

ROOT = Path("~/Development/algo-scan")
DATA = Path(os.environ.get("SCAN_DATA", str(ROOT / "data")))
OUT = Path(os.environ.get("SCAN_OUT", str(ROOT / "results")))
SYMS = os.environ.get("SYMS", "GBPCAD,EURAUD,USDCAD,EURCAD,AUDCAD,XAUUSD").split(",")
SPLITS = {
    "fit": ("2006-01-01", "2015-12-31"),
    "val": ("2016-01-01", "2020-12-31"),
    "test": ("2021-01-01", "2025-12-31"),
    "fwd": ("2026-01-01", "2026-12-31"),
}
# gold starts 2008; EURCAD/AUDCAD start 2011. Each symbol is clipped to its own data.
GOLD_START = np.datetime64("2008-01-01")
COST_MULT = float(os.environ.get("COST_MULT", "1"))
SLIP = float(os.environ.get("SLIP", "0"))


def load(sym):
    z = np.load(DATA / f"h1_{sym}.npz")
    d = {k: z[k] for k in z.files}
    if sym != "XAUUSD" and not os.environ.get("SURR"):
        raise RuntimeError("failed-edges: h1f_* (2026 forward/holdout) is SEALED; set SURR=1")
        f = {k: fw[k] for k in fw.files}
        keep = f["t"].astype("datetime64[m]") >= np.datetime64("2026-01-01")
        for k in d:
            if np.ndim(d[k]) == 0:
                continue
            d[k] = np.concatenate([d[k], f[k][keep]])
    t = d["t"].astype("datetime64[m]")
    n = len(t)
    # ATR14 on mid bars, shifted so at entry k it uses bars <= k-1
    pc = np.r_[np.nan, d["c"][:-1]]
    tr = np.maximum(d["h"] - d["l"], np.maximum(np.abs(d["h"] - pc), np.abs(d["l"] - pc)))
    atr = pd.Series(tr).rolling(14).mean().shift(1).bfill().values
    atr = np.maximum(atr, 1e-9)
    d.update(t=t, atr=atr, n=n)
    d["pipv"] = float(np.ravel(d["pip"])[0])
    d["commv"] = float(np.ravel(d["comm"])[0])
    d["swap_lv"] = float(np.ravel(d["swap_long"])[0])
    d["swap_sv"] = float(np.ravel(d["swap_short"])[0])
    d["year"] = t.astype("datetime64[Y]").astype(np.int64) + 1970
    d["date"] = t.astype("datetime64[D]").astype(np.int64)
    return d


def prep_rolls(d):
    rolls = {}
    c, h, l = d["c"], d["h"], d["l"]
    for L in (3, 6, 12, 24, 48, 96, 120, 144, 168, 192, 240, 336):
        # windows ending at k-1, so usable at entry k
        rolls[("hh", L)] = pd.Series(h).rolling(L).max().shift(1).values
        rolls[("ll", L)] = pd.Series(l).rolling(L).min().shift(1).values
        rolls[("sma", L)] = pd.Series(c).rolling(L).mean().shift(1).values
        rolls[("std", L)] = pd.Series(c).rolling(L).std().shift(1).values
    d["rolls"] = rolls


@njit(cache=True)
def simulate(entries, sides, o, h, l, c, spread, comm, swap_l, swap_s, dow, atr,
             tp_mult, sl_mult, hold, eod_hour, pip, day):
    """Sequential one-position-at-a-time simulation. Returns entry/exit idx and ATR-units net."""
    ne = len(entries)
    ei = np.empty(ne, np.int64)
    xi = np.empty(ne, np.int64)
    ret = np.empty(ne)
    gross = np.empty(ne)
    m = 0
    last_exit = -1
    n = len(o)
    for q in range(ne):
        k = entries[q]
        if k <= last_exit or k < 1 or k >= n - 1:
            continue
        side = sides[q]
        a = atr[k]
        half = (spread[k] + comm) * pip / 2.0
        entry = o[k] + side * half
        tp = entry + side * tp_mult * a
        sl = entry - side * sl_mult * a
        end = k + hold
        if eod_hour >= 0:
            d0 = day[k]
            # first bar at/after eod on the same or next day; if entry already past it, next day
            j = k
            cap = min(n - 1, k + 48)
            while j < cap and not ((day[j] > d0) or (day[j] == d0 and
                                   (j and (k // 24) >= 0 and False))):
                j += 1
            # simple: scan to the first bar whose clock hour >= eod and is after k;
            # if none in 48h, use k+hold
            j = k + 1
            while j < min(n, k + 48):
                # clock hour = hour of day from datetime64 minute is unavailable; use minute array?
                j += 1
            end = min(end, n - 1)
        end = min(end, n - 1)
        hit = 0
        j = k
        while j <= end:
            if j > k:
                if side > 0:
                    if o[j] <= sl:
                        hit = -1; px = o[j] - (spread[j] + comm) * pip / 2.0; break
                    if o[j] >= tp:
                        hit = 1; px = o[j] - (spread[j] + comm) * pip / 2.0; break
                else:
                    if o[j] >= sl:
                        hit = -1; px = o[j] + (spread[j] + comm) * pip / 2.0; break
                    if o[j] <= tp:
                        hit = 1; px = o[j] + (spread[j] + comm) * pip / 2.0; break
            if side > 0:
                if l[j] <= sl:
                    hit, px = -1, sl - (spread[j] + comm) * pip / 2.0
                    break
                if h[j] >= tp:
                    hit, px = 1, tp - (spread[j] + comm) * pip / 2.0
                    break
            else:
                if h[j] >= sl:
                    hit, px = -1, sl + (spread[j] + comm) * pip / 2.0
                    break
                if l[j] <= tp:
                    hit, px = 1, tp + (spread[j] + comm) * pip / 2.0
                    break
            j += 1
        if hit == 0:
            j = end
            px = c[j] - side * (spread[j] + comm) * pip / 2.0
        # swap for each midnight crossed, x3 on Wednesday
        nights = 0
        for z in range(k, j):
            if day[z + 1] != day[z]:
                nights += 1 + (2 if dow[z] == 2 else 0)
        sw = (swap_l if side > 0 else swap_s) * nights
        # 2026-11-06 fix: swap is stored in MT5 sign (positive = credit), so add it
        p = (px - entry) * side / pip + sw
        g = (px - entry) * side / pip
        ei[m] = k
        xi[m] = j
        # 2026-11-06 fix: swap was computed (p) but never charged
        ret[m] = p * pip / atr[k]
        gross[m] = (px - entry) * side / atr[k]
        last_exit = j
        m += 1
    return ei[:m], xi[:m], ret[:m], gross[:m]


@njit(cache=True)
def simulate_z(entries, sides, z, o, h, l, c, spread, comm, swap_l, swap_s, dow, atr,
               exit_z, sl_mult, hold, pip, day):
    ne = len(entries)
    ei = np.empty(ne, np.int64); xi = np.empty(ne, np.int64)
    ret = np.empty(ne); gross = np.empty(ne)
    m = 0; last_exit = -1; n = len(o)
    for q in range(ne):
        k = entries[q]
        if k <= last_exit or k < 1 or k >= n - 1:
            continue
        side = sides[q]; a = atr[k]; half = (spread[k] + comm) * pip / 2.0
        entry = o[k] + side * half; sl = entry - side * sl_mult * a
        end = min(k + hold, n - 1); j = k; hit = 0; px = 0.0
        while j <= end:
            if j > k:
                if side > 0:
                    if o[j] <= sl:
                        hit = -1; px = o[j] - (spread[j] + comm) * pip / 2.0; break
                else:
                    if o[j] >= sl:
                        hit = -1; px = o[j] + (spread[j] + comm) * pip / 2.0; break
            if side > 0:
                if l[j] <= sl:
                    hit = -1; px = sl - (spread[j] + comm) * pip / 2.0; break
            else:
                if h[j] >= sl:
                    hit = -1; px = sl + (spread[j] + comm) * pip / 2.0; break
            if j > k:
                if (side > 0 and z[j] >= exit_z) or (side < 0 and z[j] <= -exit_z):
                    hit = 2; px = c[j] - side * (spread[j] + comm) * pip / 2.0; break
            j += 1
        if hit == 0:
            j = end; px = c[j] - side * (spread[j] + comm) * pip / 2.0
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 1 + (2 if dow[w] == 2 else 0)
        sw = (swap_l if side > 0 else swap_s) * nights
        ei[m] = k; xi[m] = j
        # 2026-11-06 fix: swap is stored in MT5 sign (positive = credit), so add it
        ret[m] = ((px - entry) * side / pip + sw) * pip / atr[k]
        gross[m] = (px - entry) * side / atr[k]
        last_exit = j; m += 1
    return ei[:m], xi[:m], ret[:m], gross[:m]


def make_candidates(fam, cfg, d):
    """Return (entry indices, sides) for one config, using completed-bar signals only."""
    r = d["rolls"]
    c, h, l, minute, dow, atr = d["c"], d["h"], d["l"], d["minute"], d["dow"], d["atr"]
    n = d["n"]
    if fam == "fade":
        eh, L, th, mx, direction, _, _, _ = cfg
        idx = np.flatnonzero((minute == eh * 60) & (dow <= 3) & (np.arange(n) >= max(L, 20)))
        if len(idx) == 0:
            return idx, idx
        mv = (c[idx - 1] - c[idx - 1 - L]) / atr[idx - 1]
        ok = (np.abs(mv) >= th) & ((mx <= 0) | (np.abs(mv) <= mx))
        idx, mv = idx[ok], mv[ok]
        side = (-np.sign(mv) if direction == 0 else np.sign(mv)).astype(np.int64)
        return idx, side
    if fam == "brk":
        hour, L, buf, direction, _, _, _ = cfg
        idx = np.flatnonzero((minute == hour * 60) & (dow <= 4) & (np.arange(n) >= max(L, 20)))
        hh, ll = r[("hh", L)][idx - 1], r[("ll", L)][idx - 1]
        up = c[idx - 1] > hh + buf * atr[idx - 1]
        dn = c[idx - 1] < ll - buf * atr[idx - 1]
        ok = up | dn
        idx = idx[ok]
        side = np.where(up[ok], 1, -1).astype(np.int64)
        if direction == 0:
            side = -side
        return idx, side
    if fam == "brkall":
        L, buf, direction, trail = cfg
        idx = np.flatnonzero((np.arange(n) >= max(L, 20)) & (minute % 60 == 0))
        hh, ll = r[("hh", L)][idx - 1], r[("ll", L)][idx - 1]
        up = c[idx - 1] > hh + buf * atr[idx - 1]
        dn = c[idx - 1] < ll - buf * atr[idx - 1]
        ok = up | dn
        idx = idx[ok]
        side = np.where(up[ok], 1, -1).astype(np.int64)
        if direction == 0:
            side = -side
        return idx, side
    if fam in ("mr", "mrz", "mrz2"):
        L, zth, exit_z, stop, hold = cfg
        idx = np.flatnonzero((np.arange(n) >= max(L, 20)) & (minute % 60 == 0))
        mu, sd = r[("sma", L)][idx - 1], r[("std", L)][idx - 1]
        z = (c[idx - 1] - mu) / np.maximum(sd, 1e-12)
        ok = np.abs(z) >= zth
        idx, z = idx[ok], z[ok]
        side = (-np.sign(z)).astype(np.int64)
        return idx, side
    if fam == "season":
        dow_, hour, side_, hold = cfg
        idx = np.flatnonzero((dow == dow_) & (minute == hour * 60) & (np.arange(n) >= 20))
        return idx, np.full(len(idx), side_, np.int64)
    raise ValueError(fam)


def cfg_list(fam):
    if fam == "fade":
        for eh, L, th, mx, dr, tp, sl, hold in itertools.product(
                [0, 2, 6, 8, 10, 12, 14, 16, 18, 20, 22, 23],
                [3, 6, 12, 24, 48, 96], [0.5, 0.75, 1.0, 1.5, 2.0], [0, 2, 3],
                [0, 1], [0.75, 1.5, 2.5], [0.75, 1.5, 2.5], [8, 24, 72]):
            yield (eh, L, th, mx, dr, tp, sl, hold)
    elif fam == "brk":
        for hour, L, buf, dr, tp, sl, hold in itertools.product(
                [7, 8, 12, 13, 14], [3, 6, 12, 24, 48], [0.0, 0.1, 0.25],
                [0, 1], [1.0, 2.0, 3.0], [1.0, 1.5, 2.5], [8, 24, 72]):
            yield (hour, L, buf, dr, tp, sl, hold)
    elif fam == "brkall":
        for L, buf, dr, trail in itertools.product(
                [12, 24, 48, 96, 168], [0.0, 0.25], [0, 1], [0]):
            yield (L, buf, dr, trail)
    elif fam == "mr":
        for L, zth, ez, stop, hold in itertools.product(
                [6, 12, 24, 48, 96], [1.0, 1.5, 2.0, 2.5], [0, 0.5],
                [1.0, 2.0], [12, 48, 168]):
            yield (L, zth, ez, stop, hold)
    elif fam == "mrz":
        for L, zth, ez, stop, hold in itertools.product(
                [12, 24, 48, 96, 168], [1.5, 2.0, 2.5, 3.0], [0.0, 0.25],
                [2.0, 3.0], [12, 48, 168]):
            yield (L, zth, ez, stop, hold)
    elif fam == "mrz2":
        for L, zth, ez, stop, hold in itertools.product(
                [120, 144, 168, 192, 240, 336], [2.2, 2.35, 2.5, 2.65, 2.8],
                [0.0, 0.1, 0.2], [2.5, 3.0, 3.5, 4.0], [36, 48, 72]):
            yield (L, zth, ez, stop, hold)
    elif fam == "season":
        for dow_, hour, side_, hold in itertools.product([0, 1, 2, 3, 4], [0, 6, 12, 18], [1, -1], [1, 5, 24]):
            yield (dow_, hour, side_, hold)


G = {}


def eval_cfg(job):
    fam, cfg = job
    all_t, all_ret, all_yr, all_date = [], [], [], []
    pos = {k: 0 for k in SPLITS}
    neg = {k: 0 for k in SPLITS}
    for sym in SYMS:
        d = G[sym]
        if fam == "fade":
            eh, L, th, mx, dr, tp, sl, hold = cfg
            eod = -1
        elif fam == "brk":
            hour, L, buf, dr, tp, sl, hold = cfg
            eod = -1
        elif fam == "brkall":
            L, buf, dr, trail = cfg
            tp, sl, hold, eod = 3.0, 1.5, 168, -1
        elif fam == "mr":
            L, zth, ez, stop, hold = cfg
            tp, sl, eod = 3.0, stop, -1
        elif fam in ("mrz", "mrz2"):
            L, zth, ez, stop, hold = cfg
            tp, sl, eod = 3.0, stop, -1
        else:
            dow_, hour, side_, hold = cfg
            tp, sl, eod = 2.0, 1.5, -1
        idx, side = make_candidates(fam, cfg, d)
        if len(idx) < 20:
            continue
        cm = COST_MULT
        if fam in ("mrz", "mrz2"):
            mu = d["rolls"][("sma", L)]; sd = np.maximum(d["rolls"][("std", L)], 1e-12)
            zz = (d["c"] - mu) / sd
            ei, xi, ret, gross = simulate_z(idx, side, zz, d["o"], d["h"], d["l"], d["c"],
                                            d["spread"] * cm, d["commv"] * cm + 2 * SLIP,
                                            d["swap_lv"], d["swap_sv"], d["dow"], d["atr"],
                                            ez, sl, hold, d["pipv"], d["date"])
        else:
            ei, xi, ret, gross = simulate(idx, side, d["o"], d["h"], d["l"], d["c"], d["spread"] * cm,
                                          d["commv"] * cm + 2 * SLIP, d["swap_lv"], d["swap_sv"], d["dow"],
                                          d["atr"], tp, sl, hold, eod, d["pipv"], d["date"])
        if len(ret) < 10:
            continue
        t = d["t"][ei]
        yr = t.astype("datetime64[Y]").astype(np.int64) + 1970
        date = t.astype("datetime64[D]").astype(np.int64)
        for sp, (a, b) in SPLITS.items():
            m = (yr >= int(a[:4])) & (yr <= int(b[:4]))
            if m.sum() >= 5:
                if ret[m].sum() > 0:
                    pos[sp] += 1
                else:
                    neg[sp] += 1
        all_t.append(t); all_ret.append(ret); all_yr.append(yr); all_date.append(date)
    if not all_ret:
        return None
    ret = np.concatenate(all_ret)
    yr = np.concatenate(all_yr)
    date = np.concatenate(all_date)
    order = np.argsort(date, kind="stable")
    ret, yr, date = ret[order], yr[order], date[order]
    row = dict(fam=fam, cfg=repr(cfg))
    row.update({f"pos_{k}": pos[k] for k in SPLITS})
    row.update({f"neg_{k}": neg[k] for k in SPLITS})
    keys = ("n", "days", "mean", "t", "pf", "pos", "years", "dd", "total")
    for sp in SPLITS:
        for k in keys:
            row[f"{sp}_{k}"] = ""
    for sp, (a, b) in SPLITS.items():
        st = pstats(ret, date, yr, int(a[:4]), int(b[:4]))
        if st:
            for k, v in st.items():
                row[f"{sp}_{k}"] = v
    return row


def pstats(ret, date, yr, y0, y1):
    m = (yr >= y0) & (yr <= y1)
    r, dd = ret[m], date[m]
    if len(r) < 10:
        return None
    daily = np.bincount(dd - dd.min(), weights=r)
    active = daily[daily != 0]
    if len(active) < 5:
        return None
    sd = active.std(ddof=1)
    t = active.mean() / (sd / math.sqrt(len(active))) if sd > 0 else 0.0
    yrm = yr[m]
    uy = np.unique(yrm)
    pos = sum(1 for y in uy if r[yrm == y].sum() > 0)
    eq = np.cumsum(r)
    peak = np.maximum.accumulate(eq)
    ddv = float((peak - eq).max()) if len(eq) else 0.0
    return dict(n=len(r), days=int(len(active)), mean=float(r.mean()), t=float(t),
                pf=float(r[r > 0].sum() / max(-r[r < 0].sum(), 1e-9)),
                pos=int(pos), years=int(len(uy)), dd=ddv, total=float(r.sum()))


def main():
    set_start_method("fork", force=True)
    fams = sys.argv[1].split(",") if len(sys.argv) > 1 else ["fade", "brk", "brkall", "mr", "season"]
    for s in SYMS:
        d = load(s)
        prep_rolls(d)
        G[s] = d
        print("loaded", s, d["n"], file=sys.stderr)
    y0 = int(sys.argv[2]) if len(sys.argv) > 2 else 2006
    y1 = int(sys.argv[3]) if len(sys.argv) > 3 else 2026
    import csv
    for fam in fams:
        cfgs = list(cfg_list(fam))
        print(fam, len(cfgs), file=sys.stderr, flush=True)
        path = OUT / f"scan_{fam}.csv"
        n = 0
        raise RuntimeError("failed-edges copy: scan.py main must not write into algo-scan/results")
        with open(path, "w", newline="") as fh, Pool(6) as p:
            w = None
            for row in p.imap_unordered(eval_cfg, [(fam, c) for c in cfgs], chunksize=20):
                if not row or "fit_n" not in row:
                    continue
                if w is None:
                    w = csv.DictWriter(fh, fieldnames=list(row.keys()))
                    w.writeheader()
                w.writerow(row)
                n += 1
                if n % 5000 == 0:
                    print(fam, n, file=sys.stderr, flush=True)
        print("done", fam, n, file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
