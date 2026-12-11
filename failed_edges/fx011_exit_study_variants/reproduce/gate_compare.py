"""EXPLORATORY (seen data, 3 pairs 2011-2026): ATR/price gate vs cost/ATR gate vs both, true R.
Requested by the other agent. Does not modify frozen files."""
import sys, numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import scan, mr_engine as E
P = ["GBPCAD", "EURCAD", "AUDCAD"]
D = {}
for s in P:
    d = scan.load(s); d["sym"] = s; scan.prep_rolls(d); D[s] = d
def gates(d):
    atrp = np.r_[np.nan, (d["atr"] / d["c"])[:-1]]
    cost_atr = (d["spread"] + d["commv"] + 0.3) / (d["atr"] / d["pipv"])
    return {"none": None, "ATR/price>=0.12%": np.nan_to_num(atrp >= 0.0012).astype(bool),
            "cost/ATR<=0.13": cost_atr <= 0.13,
            "both": np.nan_to_num((atrp >= 0.0012) & (cost_atr <= 0.13)).astype(bool)}
G = {s: gates(D[s]) for s in P}
for name in ["none", "ATR/price>=0.12%", "cost/ATR<=0.13", "both"]:
    for lab, cm, sl, sw in [("base", 1, 0.15, 1), ("stress", 2, 0.5, 2)]:
        T = pd.concat([E.trades(D[s], cm, sl, sw, G[s][name]) for s in P], ignore_index=True)
        T = T[T.entry >= "2011-01-01"]
        r = T.R
        mo = T.groupby(T.entry.dt.to_period("M")).R.sum()
        mo = mo.reindex(pd.period_range("2011-01", "2026-10", freq="M"), fill_value=0)
        yrs = T.groupby(T.entry.dt.year).R.sum()
        curve = E.mtm_curve(D, T)
        dd = (curve.cummax() - curve).max()
        print(f"{name:18s} {lab:6s} n={len(r):5d} /mo {len(r)/len(mo):4.1f} meanR {r.mean():+.3f} "
              f"t {r.mean()/r.std()*np.sqrt(len(r)):5.2f} R/mo {mo.mean():+.2f} mo mean/sd {mo.mean()/mo.std():.2f} "
              f"maxDD {dd:5.1f}R posY {(yrs>0).sum()}/{len(yrs)}")
