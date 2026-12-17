"""Final robustness evaluation with slippage, cost stress and volatility regimes.

Base costs are measured IC spread + $7/lot + 0.15 pip slippage per side. Volatility
is handled two ways: returns are ATR-normalised, and scenarios compress ATR
(lower volatility -> costs are a larger fraction of risk) plus delay entries.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan

CFG = (168, 2.5, 0.1, 3.5, 36)
PAIRS3 = ["GBPCAD", "EURCAD", "AUDCAD"]
PAIRS5 = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]


def load(s):
    d = scan.load(s)
    scan.prep_rolls(d)
    d["atr30"] = pd.Series(d["atr"]).rolling(720).median().values
    return d


def run(d, cost_mult, slip, vol_mult, delay, vol_filter):
    idx, side = scan.make_candidates("mrz", CFG, d)
    if vol_filter:
        ratio = d["atr"] / np.maximum(d["atr30"], 1e-12)
        if vol_filter == 1:
            ok = (ratio >= 0.5) & (ratio <= 2.0)
        elif vol_filter == 2:
            ok = ratio > 1.0
        else:
            ok = np.ones(len(idx), bool)
        keep = ok[idx]
        idx, side = idx[keep], side[keep]
    if delay:
        idx = idx + delay
        keep = idx < d["n"] - 1
        idx, side = idx[keep], side[keep]
    L = CFG[0]
    mu = d["rolls"][("sma", L)]
    sd = np.maximum(d["rolls"][("std", L)], 1e-12)
    zz = (d["c"] - mu) / sd
    ei, xi, ret, gross = scan.simulate_z(idx, side, zz, d["o"], d["h"], d["l"], d["c"],
                           d["spread"] * cost_mult, d["commv"] * cost_mult + 2 * slip,
                           d["swap_lv"], d["swap_sv"], d["dow"], d["atr"] * vol_mult,
                           0.1, 3.5, 36, d["pipv"], d["date"])
    # 2026-11-06 fix: simulate_z returns ATR units; the stop is 3.5 ATR, so true R = ret / 3.5
    return d["t"][ei], ret / CFG[3]


def metrics(name, trades, risk=0.002):
    t = pd.DatetimeIndex(np.concatenate([x[0] for x in trades]))
    r = np.concatenate([x[1] for x in trades])
    df = pd.DataFrame(dict(t=t, r=r)).sort_values("t")
    df["date"] = df.t.dt.normalize()
    daily = df.groupby("date").r.sum() * risk
    eq = (1 + daily).cumprod()
    dd = (1 - eq / eq.cummax()).max()
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    by = daily.groupby(daily.index.year).sum()
    conc = r[r > 0].sum()
    top = np.sort(r)[-max(1, len(r) // 20):].sum() / max(conc, 1e-9)
    print(f"{name:26s} n={len(r):5d} win={np.mean(r>0):.2f} meanR={r.mean():+.3f} "
          f"CAGR={100*(eq.iloc[-1]**(1/yrs)-1):5.1f}% DD={100*dd:4.1f}% "
          f"Sh={daily.mean()/daily.std()*np.sqrt(252):4.2f} posY={(by>0).sum()}/{len(by)} "
          f"top5%={100*top:3.0f}%")


def main():
    pairs = PAIRS3 if len(sys.argv) < 2 or sys.argv[1] == "3" else PAIRS5
    D = {s: load(s) for s in pairs}
    scen = [
        ("base", 1.0, 0.15, 1.0, 0, False),
        ("vol_filter", 1.0, 0.15, 1.0, 0, True),
        ("lowvol x0.7", 1.0, 0.15, 0.7, 0, True),
        ("delay 1h", 1.0, 0.15, 1.0, 1, True),
        ("cost x2 +0.5", 2.0, 0.5, 1.0, 0, True),
        ("cost x3 +0.8", 3.0, 0.8, 1.0, 0, True),
        ("lowvol + x2", 2.0, 0.5, 0.8, 0, True),
        ("delay2 + x3", 3.0, 0.8, 1.0, 2, True),
        ("highvol x1.5", 1.0, 0.15, 1.5, 0, True),
        ("vol>1", 1.0, 0.15, 1.0, 0, 2),
        ("vol>1 cost x2", 2.0, 0.5, 1.0, 0, 2),
        ("vol>1 cost x3", 3.0, 0.8, 1.0, 0, 2),
    ]
    for name, cm, sl, vm, dl, vf in scen:
        tr = []
        for s, d in D.items():
            tr.append(run(d, cm, sl, vm, dl, vf))
        metrics(name, tr)


if __name__ == "__main__":
    main()
