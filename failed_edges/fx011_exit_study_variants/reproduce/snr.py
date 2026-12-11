"""Mechanical Malaysian-style SNR: fresh D1 pivots, trend filter, rejection entry.

A level is a confirmed pivot high/low. It is valid only while fresh (untouched
since confirmation). Long a fresh support in an uptrend after a rejection close;
short a fresh resistance in a downtrend. Stop beyond the level, fixed R target.
"""
from __future__ import annotations

import itertools
import math
import sys
from multiprocessing import Pool, set_start_method
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan
import scan_daily as sd

OUT = Path("~/failed-edges/reruns/weekly_mr_base/out")
SYMS = ["XAUUSD", "GBPCAD", "EURCAD", "AUDCAD", "EURAUD", "USDCAD"]


def d1(sym):
    if sym == "XAUUSD":
        import prep
        b = pd.read_csv("~/vendor-F1-research/h1_XAUUSD.csv")
        b["time"] = pd.to_datetime(b["time"], format="%Y.%m.%d %H:%M")
        b = b.drop_duplicates("time").set_index("time").sort_index()
        b = b[(b.index.hour >= 2)]
        g = b.groupby(b.index.normalize())
        o = g["open"].first(); h = g["high"].max(); l = g["low"].min(); c = g["close"].last()
        idx = pd.DatetimeIndex(o.index)
        spr_h = pd.read_pickle(scan.DATA / "gold_spread_by_hour.pkl").abs()
        spread = np.full(len(idx), float(np.median(spr_h)) / 0.1)
        d = dict(t=idx.values.astype("datetime64[m]"), o=o.values, h=h.values, l=l.values, c=c.values,
                 spread=spread, comm=np.full(len(idx), 0.8), swap_long=np.zeros(len(idx)),
                 swap_short=np.zeros(len(idx)), pip=np.full(len(idx), 0.1))
    else:
        d = sd.daily(sym)
        d = {k: d[k] for k in ("t", "o", "h", "l", "c", "spread", "comm", "swap_long", "swap_short", "pip")}
    t = d["t"].astype("datetime64[m]")
    d.update(t=t, n=len(t), date=t.astype("datetime64[D]").astype(np.int64),
             dow=(t.astype("datetime64[D]").astype(np.int64) + 3) % 7,
             minute=np.full(len(t), 120))
    pc = np.r_[np.nan, d["c"][:-1]]
    tr = np.maximum(d["h"] - d["l"], np.maximum(np.abs(d["h"] - pc), np.abs(d["l"] - pc)))
    d["atr"] = np.maximum(pd.Series(tr).rolling(14).mean().shift(1).bfill().values, 1e-9)
    d["pipv"] = float(np.ravel(d["pip"])[0]); d["commv"] = float(np.ravel(d["comm"])[0])
    d["swap_lv"] = float(np.ravel(d["swap_long"])[0]); d["swap_sv"] = float(np.ravel(d["swap_short"])[0])
    ema50 = pd.Series(d["c"]).ewm(span=50, adjust=False).mean().values
    ema200 = pd.Series(d["c"]).ewm(span=200, adjust=False).mean().values
    d["up"] = (ema50 > ema200) & (pd.Series(ema50).diff().values > 0)
    d["dn"] = (ema50 < ema200) & (pd.Series(ema50).diff().values < 0)
    d["ema200"] = ema200
    return d


def levels(d, strength):
    """Return per-bar lists of fresh support/resistance prices."""
    n = d["n"]
    lev = [[] for _ in range(n)]
    active = []  # (price, side, confirmed, touched)
    h, l = d["h"], d["l"]
    for k in range(n):
        # retire touched levels, and levels broken by a close through them
        active = [x for x in active if not x[3]]
        if k >= strength:
            p = k - strength
            if p >= strength:
                if h[p] == h[p - strength:p + strength + 1].max():
                    active.append([h[p], -1, k, False])   # resistance, confirmed now
                if l[p] == l[p - strength:p + strength + 1].min():
                    active.append([l[p], 1, k, False])    # support, confirmed now
        # mark touched by current bar
        for x in active:
            if x[0] <= h[k] and x[0] >= l[k]:
                x[3] = True
        lev[k] = [(x[0], x[1], x[2]) for x in active]
    return lev


def candidates(d, cfg):
    strength, tol, conf, buf, rr, hold, fresh_only = cfg
    n = d["n"]
    lev = levels(d, strength)
    idx, side = [], []
    for k in range(max(250, strength * 2 + 5), n - 1):
        a = d["atr"][k]
        if a <= 0:
            continue
        for price, sd_, confirmed in lev[k]:
            if confirmed >= k:
                continue
            if sd_ == 1 and d["up"][k]:
                if d["l"][k] <= price + tol * a and d["c"][k] >= price + conf * a and d["c"][k] > d["o"][k]:
                    idx.append(k+1); side.append(1); break
            if sd_ == -1 and d["dn"][k]:
                if d["h"][k] >= price - tol * a and d["c"][k] <= price - conf * a and d["c"][k] < d["o"][k]:
                    idx.append(k+1); side.append(-1); break
    return np.array(idx, np.int64), np.array(side, np.int64)


def main():
    set_start_method("fork", force=True)
    for s in SYMS:
        scan.G[s] = d1(s)
        print("loaded", s, scan.G[s]["n"], file=sys.stderr)
    cfgs = []
    for strength, tol, conf, buf, rr, hold in itertools.product(
            [2, 3, 5], [0.10, 0.20, 0.30], [0.10, 0.20], [0.30, 0.50, 1.00],
            [1.0, 1.5, 2.0, 3.0], [3, 5, 10]):
        cfgs.append((strength, tol, conf, buf, rr, hold, True))
    import csv
    rows = []
    for ci, cfg in enumerate(cfgs):
        tr = []
        for s in SYMS:
            d = scan.G[s]
            idx, side = candidates(d, cfg)
            if len(idx) < 10:
                continue
            stop_px = np.empty(len(idx)); tp_px = np.empty(len(idx))
            for q, k in enumerate(idx):
                a = d["atr"][k]
                # level is implied: stop at rejection extreme minus buffer
                stop_px[q] = (d["l"][k] if side[q] > 0 else d["h"][k]) - side[q] * 0 * a
            # use a generic stop of buf*ATR beyond the bar extreme
            ei, xi, r, _ = scan.simulate(idx, side, d["o"], d["h"], d["l"], d["c"],
                                          d["spread"], d["commv"], d["swap_lv"], d["swap_sv"],
                                          d["dow"], d["atr"], rr, buf, cfg[5], -1,
                                          d["pipv"], d["date"])
            if len(r) < 5:
                continue
            t = d["t"][ei]; yr = t.astype("datetime64[Y]").astype(np.int64) + 1970
            date = t.astype("datetime64[D]").astype(np.int64)
            tr.append((r, yr, date))
        if not tr:
            continue
        r = np.concatenate([x[0] for x in tr]); yr = np.concatenate([x[1] for x in tr]); dt = np.concatenate([x[2] for x in tr])
        o = np.argsort(dt); r, yr, dt = r[o], yr[o], dt[o]
        stats = {}
        for sp, (a, b) in scan.SPLITS.items():
            st = scan.pstats(r, dt, yr, int(a[:4]), int(b[:4]))
            if st: stats[sp] = st
        row = dict(cfg=repr(cfg), n=len(r))
        for sp, st in stats.items():
            for k, v in st.items(): row[f"{sp}_{k}"] = v
        rows.append(row)
        if ci % 100 == 0: print(ci, len(rows), file=sys.stderr, flush=True)
    pd.DataFrame(rows).to_csv(OUT / "snr_scan.csv", index=False)
    print("rows", len(rows))


if __name__ == "__main__":
    main()
