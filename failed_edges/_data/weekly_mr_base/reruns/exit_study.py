"""Exit study: does any exit keep more of the MFE than the base z-exit?

All variants use the same entries, 3.5 ATR initial stop, same costs. Returns
are in R (risk units). MFE/MAE are recorded to measure give-back.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

sys.path.insert(0, str(Path(__file__).parent))
import scan

OUT = Path("~/failed-edges/reruns/weekly_mr_base/out")
CFG = (168, 2.5, 0.1, 3.5, 36)


@njit(cache=True)
def sim(entries, sides, z, o, h, l, c, spread, comm, swap_l, swap_s, dow, atr,
        exit_z, hold, partial_r, be_r, trail_atr, fixed_tp_r, pip, day):
    n = len(o)
    ret = np.empty(len(entries)); mfe = np.empty(len(entries)); mae = np.empty(len(entries)); ei = np.empty(len(entries), np.int64)
    m = 0; last = -1
    for q in range(len(entries)):
        k = entries[q]
        if k <= last or k < 1 or k >= n - 1:
            continue
        side = sides[q]; a = atr[k]; risk = 3.5 * a
        half = (spread[k] + comm) * pip / 2.0
        entry = o[k] + side * half
        sl = entry - side * risk
        tp = entry + side * fixed_tp_r * risk if fixed_tp_r > 0 else 0.0
        end = min(k + hold, n - 1)
        j = k
        part_done = False; rem = 1.0; pnl = 0.0
        fav = 0.0; adv = 0.0
        while j <= end:
            # gap
            if j > k:
                if side > 0:
                    if o[j] <= sl:
                        pnl += rem * ((o[j] - entry) - (spread[j] + comm) * pip / 2.0) / risk
                        rem = 0.0; break
                else:
                    if o[j] >= sl:
                        pnl += rem * ((entry - o[j]) - (spread[j] + comm) * pip / 2.0) / risk
                        rem = 0.0; break
            # favorable / adverse excursion
            if side > 0:
                f = (h[j] - entry) / risk; ad = (entry - l[j]) / risk
            else:
                f = (entry - l[j]) / risk; ad = (h[j] - entry) / risk
            if f > fav: fav = f
            if ad > adv: adv = ad
            # partial
            if partial_r > 0 and not part_done and f >= partial_r:
                px = entry + side * partial_r * risk
                pnl += 0.5 * ((px - entry) * side - (spread[j] + comm) * pip / 2.0) / risk
                rem = 0.5; part_done = True
                if be_r > 0:
                    sl = entry
            # breakeven / trail
            if be_r > 0 and not part_done and f >= be_r:
                sl = entry if side > 0 else entry
            if trail_atr > 0:
                if side > 0:
                    new_sl = entry + (f - trail_atr) * risk
                    if new_sl > sl: sl = new_sl
                else:
                    new_sl = entry - (f - trail_atr) * risk
                    if new_sl < sl: sl = new_sl
            # fixed TP
            if tp > 0 and ((side > 0 and h[j] >= tp) or (side < 0 and l[j] <= tp)):
                pnl += rem * ((tp - entry) * side - (spread[j] + comm) * pip / 2.0) / risk
                rem = 0.0; break
            # stop
            if side > 0:
                if l[j] <= sl:
                    pnl += rem * ((sl - entry) - (spread[j] + comm) * pip / 2.0) / risk
                    rem = 0.0; break
            else:
                if h[j] >= sl:
                    pnl += rem * ((entry - sl) - (spread[j] + comm) * pip / 2.0) / risk
                    rem = 0.0; break
            # z exit
            if j > k and ((side > 0 and z[j] >= exit_z) or (side < 0 and z[j] <= -exit_z)):
                pnl += rem * ((c[j] - entry) * side - (spread[j] + comm) * pip / 2.0) / risk
                rem = 0.0; break
            j += 1
        if rem > 0:
            pnl += rem * ((c[end] - entry) * side - (spread[end] + comm) * pip / 2.0) / risk
        nights = 0
        for w in range(k, min(j, n - 1)):
            if day[w + 1] != day[w]:
                nights += 1 + (2 if dow[w] == 2 else 0)
        pnl -= (swap_l if side > 0 else swap_s) * nights / risk * pip
        ei[m] = k; ret[m] = pnl; mfe[m] = fav; mae[m] = adv
        last = j; m += 1
    return ei[:m], ret[:m], mfe[:m], mae[:m]


def run(d, p):
    exit_z, hold, partial_r, be_r, trail, tp = p
    idx, side = scan.make_candidates("mrz", CFG, d)
    mu = d["rolls"][("sma", 168)]; sd = np.maximum(d["rolls"][("std", 168)], 1e-12)
    z = (d["c"] - mu) / sd
    return sim(idx, side, z, d["o"], d["h"], d["l"], d["c"], d["spread"], d["commv"] + 0.3,
               d["swap_lv"], d["swap_sv"], d["dow"], d["atr"], exit_z, hold,
               partial_r, be_r, trail, tp, d["pipv"], d["date"])


def main():
    D = {}
    for s in ["GBPCAD", "EURCAD", "AUDCAD"]:
        d = scan.load(s); scan.prep_rolls(d); D[s] = d
    params = []
    for exit_z in [0.1, 0.25, 0.5]:
        for hold in [18, 24, 36, 48, 72]:
            for partial, be, trail, tp in itertools.product([0.0, 1.0], [0.0, 1.0], [0.0, 1.5, 2.5], [0.0, 2.0, 3.0]):
                params.append((exit_z, hold, partial, be, trail, tp))
    rows = []
    for pi, p in enumerate(params):
        tr = []
        for s, d in D.items():
            ei, r, mfe, mae = run(d, p)
            if len(r) < 20: continue
            tr.append((r, mfe, mae, d["t"][ei]))
        if not tr: continue
        r = np.concatenate([x[0] for x in tr]); mfe = np.concatenate([x[1] for x in tr])
        mae = np.concatenate([x[2] for x in tr]); t = pd.DatetimeIndex(np.concatenate([x[3] for x in tr]))
        o = np.argsort(t.values); r, mfe, mae, t = r[o], mfe[o], mae[o], t[o]
        df = pd.DataFrame(dict(t=t, r=r)); df["date"] = df.t.dt.normalize()
        daily = df.groupby("date").r.sum() * 0.002
        cal = pd.date_range(daily.index.min(), daily.index.max(), freq="D"); daily = daily.reindex(cal, fill_value=0)
        eq = (1 + daily).cumprod(); dd = (1 - eq / eq.cummax()).max()
        dint = df.date.values.astype("datetime64[D]").astype(np.int64); yr = df.t.dt.year.values
        st = scan.pstats(r, dint, yr, 2006, 2015); sv = scan.pstats(r, dint, yr, 2016, 2020)
        stt = scan.pstats(r, dint, yr, 2021, 2025)
        if not (st and sv and stt): continue
        rows.append(dict(exit_z=p[0], hold=p[1], partial=p[2], be=p[3], trail=p[4], tp=p[5],
                         n=len(r), mean=r.mean(), fit=st["t"], val=sv["t"], test=stt["t"],
                         sharpe=daily.mean() / daily.std() * np.sqrt(365), dd=dd,
                         mfe=mfe.mean(), mae=mae.mean(),
                         giveback=(mfe - r).mean()))
        if pi % 100 == 0: print(pi, len(rows), file=sys.stderr, flush=True)
    x = pd.DataFrame(rows)
    x.to_csv(OUT / "exit_study.csv", index=False)
    print(x.sort_values("sharpe", ascending=False).head(20).to_string())


if __name__ == "__main__":
    main()
