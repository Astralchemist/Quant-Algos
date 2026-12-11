"""Daily-bar scan: lower-turnover families where costs are a small fraction of ATR."""
from __future__ import annotations

import itertools
import os
import sys
from multiprocessing import Pool, set_start_method
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan

OUT = Path(os.environ.get("SCAN_OUT", "~/failed-edges/reruns/weekly_mr_base/out"))
SYMS = os.environ.get("SYMS", "GBPCAD,EURAUD,USDCAD,EURCAD,AUDCAD,XAUUSD").split(",")
COST_MULT = float(os.environ.get("COST_MULT", "1"))
SLIP = float(os.environ.get("SLIP", "0"))


def daily(sym):
    z = np.load(scan.DATA / f"h1_{sym}.npz")
    d = {k: z[k] for k in z.files}
    t = d["t"].astype("datetime64[m]")
    # bars from 02:00 to 23:00 each day; open at 02:00
    hour = ((t.astype(np.int64) // 60) % 24)
    keep = hour >= 2
    t, o, h, l, c = t[keep], d["o"][keep], d["h"][keep], d["l"][keep], d["c"][keep]
    spr = d["spread"][keep]
    day = t.astype("datetime64[D]").astype(np.int64)
    ch = np.r_[True, day[1:] != day[:-1]]
    st = np.flatnonzero(ch)
    en = np.r_[st[1:], len(t)] - 1
    t2 = t[st]
    o2 = o[st]; h2 = np.maximum.reduceat(h, st); l2 = np.minimum.reduceat(l, st); c2 = c[en]
    spr2 = spr[st]
    pc = np.r_[np.nan, c2[:-1]]
    tr = np.maximum(h2 - l2, np.maximum(np.abs(h2 - pc), np.abs(l2 - pc)))
    atr = pd.Series(tr).rolling(14).mean().shift(1).bfill().values
    atr = np.maximum(atr, 1e-9)
    pv = float(np.ravel(d["pip"])[0]); cv = float(np.ravel(d["comm"])[0])
    slv = float(np.ravel(d["swap_long"])[0]); ssv = float(np.ravel(d["swap_short"])[0])
    dd = dict(t=t2, o=o2, h=h2, l=l2, c=c2, spread=spr2, comm=np.full(len(t2), cv),
              swap_long=np.full(len(t2), slv), swap_short=np.full(len(t2), ssv),
              dow=(t2.astype("datetime64[D]").astype(np.int64) + 3) % 7,
              minute=np.full(len(t2), 120), pip=np.full(len(t2), pv),
              atr=atr, n=len(t2), year=t2.astype("datetime64[Y]").astype(np.int64) + 1970,
              date=day[st])
    dd["pipv"] = float(np.ravel(dd["pip"])[0]); dd["commv"] = float(np.ravel(dd["comm"])[0])
    dd["swap_lv"] = float(np.ravel(dd["swap_long"])[0]); dd["swap_sv"] = float(np.ravel(dd["swap_short"])[0])
    prep_rolls_daily(dd)
    return dd


def prep_rolls_daily(d):
    r = {}
    c, h, l = d["c"], d["h"], d["l"]
    for L in (3, 5, 10, 20, 40, 80, 160):
        r[("hh", L)] = pd.Series(h).rolling(L).max().shift(1).values
        r[("ll", L)] = pd.Series(l).rolling(L).min().shift(1).values
        r[("sma", L)] = pd.Series(c).rolling(L).mean().shift(1).values
        r[("std", L)] = pd.Series(c).rolling(L).std().shift(1).values
    d["rolls"] = r


def candidates(fam, cfg, d):
    r = d["rolls"]; c, atr = d["c"], d["atr"]; n = d["n"]
    idx0 = np.arange(n)
    if fam == "dmom":
        L, th, mx, dr, tp, sl, hold = cfg
        idx = idx0[idx0 >= max(L, 20)]
        mv = (c[idx - 1] - c[idx - 1 - L]) / atr[idx - 1]
        ok = (np.abs(mv) >= th) & ((mx <= 0) | (np.abs(mv) <= mx))
        idx, mv = idx[ok], mv[ok]
        side = (-np.sign(mv) if dr == 0 else np.sign(mv)).astype(np.int64)
        return idx, side
    if fam == "dbrk":
        L, buf, dr, tp, sl, hold = cfg
        idx = idx0[idx0 >= max(L, 20)]
        hh, ll = r[("hh", L)][idx - 1], r[("ll", L)][idx - 1]
        up = c[idx - 1] > hh + buf * atr[idx - 1]
        dn = c[idx - 1] < ll - buf * atr[idx - 1]
        ok = up | dn
        idx = idx[ok]
        side = np.where(up[ok], 1, -1).astype(np.int64)
        if dr == 0:
            side = -side
        return idx, side
    if fam == "dseason":
        dow_, side_, hold = cfg
        idx = np.flatnonzero((d["dow"] == dow_) & (idx0 >= 20))
        return idx, np.full(len(idx), side_, np.int64)
    raise ValueError(fam)


def cfgs(fam):
    if fam == "dmom":
        for L, th, mx, dr, tp, sl, hold in itertools.product(
                [3, 5, 10, 20, 40, 80], [0.5, 1.0, 1.5, 2.0], [0, 2, 3],
                [0, 1], [2.0, 3.0, 4.0], [1.0, 2.0, 3.0], [5, 10, 20]):
            yield (L, th, mx, dr, tp, sl, hold)
    elif fam == "dbrk":
        for L, buf, dr, tp, sl, hold in itertools.product(
                [5, 10, 20, 40, 80], [0.0, 0.25], [0, 1], [2.0, 3.0, 4.0], [1.0, 2.0], [5, 10, 20]):
            yield (L, buf, dr, tp, sl, hold)
    elif fam == "dseason":
        for dow_, side_, hold in itertools.product([0, 1, 2, 3, 4], [1, -1], [1, 5, 20]):
            yield (dow_, side_, hold)


def one(job):
    fam, cfg = job
    rows = {}
    for sym in SYMS:
        d = G[sym]
        if fam == "dmom":
            L, th, mx, dr, tp, sl, hold = cfg
        elif fam == "dbrk":
            L, buf, dr, tp, sl, hold = cfg
        else:
            dow_, side_, hold = cfg
            tp, sl = 3.0, 2.0
        idx, side = candidates(fam, cfg, d)
        if len(idx) < 20:
            continue
        ei, xi, ret, gross = scan.simulate(idx, side, d["o"], d["h"], d["l"], d["c"],
                                           d["spread"] * COST_MULT, d["commv"] * COST_MULT + 2 * SLIP,
                                           d["swap_lv"], d["swap_sv"], d["dow"], d["atr"],
                                           tp, sl, hold, -1, d["pipv"], d["date"])
        if len(ret) >= 10:
            rows[sym] = (d["t"][ei], ret)
    if not rows:
        return None
    ts = np.concatenate([v[0] for v in rows.values()])
    ret = np.concatenate([v[1] for v in rows.values()])
    order = np.argsort(ts, kind="stable")
    ts, ret = ts[order], ret[order]
    yr = ts.astype("datetime64[Y]").astype(np.int64) + 1970
    date = ts.astype("datetime64[D]").astype(np.int64)
    row = dict(fam=fam, cfg=repr(cfg))
    keys = ("n", "days", "mean", "t", "pf", "pos", "years", "dd", "total")
    for sp in scan.SPLITS:
        for k in keys:
            row[f"{sp}_{k}"] = ""
    for sp, (a, b) in scan.SPLITS.items():
        st = scan.pstats(ret, date, yr, int(a[:4]), int(b[:4]))
        if st:
            for k, v in st.items():
                row[f"{sp}_{k}"] = v
    return row


G = {}
if __name__ == "__main__":
    set_start_method("fork", force=True)
    print("building daily", file=sys.stderr)
    for s in SYMS:
        G[s] = daily(s)
        print(s, G[s]["n"], file=sys.stderr)
    fams = sys.argv[1].split(",") if len(sys.argv) > 1 else ["dmom", "dbrk", "dseason"]
    import csv
    for fam in fams:
        cs = list(cfgs(fam))
        print(fam, len(cs), file=sys.stderr)
        path = OUT / f"daily_{fam}.csv"
        n = 0
        with open(path, "w", newline="") as fh, Pool(int(os.environ.get("HEAVY_WORKERS", 1))) as p:
            w = None
            for row in p.imap_unordered(one, [(fam, c) for c in cs], chunksize=10):
                if not row or "fit_n" not in row:
                    continue
                if w is None:
                    w = csv.DictWriter(fh, fieldnames=list(row.keys()))
                    w.writeheader()
                w.writerow(row); n += 1
        print("done", fam, n, file=sys.stderr)
