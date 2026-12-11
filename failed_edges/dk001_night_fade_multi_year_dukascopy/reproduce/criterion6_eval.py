"""Criterion 6 (PREREGISTERED_addendum_1.md): worst calendar year at 3 %-max-DD sizing.

Frozen 2026-11-02 before any holdout data. Uses holdout_eval's variant
definitions and flags. For each variant on the 2011-2019 holdout (3 main pairs
combined, nightly P&L in pips after COST), scales so the max drawdown equals
3 % of the account: year % = year pips / max-DD pips * 3. Reports the worst
year, the worst month, losing months, and PASS (worst year >= -1.2 %),
MARGINAL (-1.2 .. -1.9 %) or FAIL (< -1.9 %).

usage: COST=1.3 python3 criterion6_eval.py night_conditions.csv
"""
import sys

import numpy as np
import pandas as pd

import holdout_eval as H


def main():
    f = pd.read_csv(sys.argv[1], parse_dates=["night"]).sort_values(["sym", "night"])
    f = f[f["sym"].isin(H.MAIN)]
    full = {s: g.reset_index(drop=True) for s, g in f.groupby("sym")}
    mask = {s: ((g["night"] >= "2011-01-01") & (g["night"] <= "2019-12-31")).values for s, g in full.items()}
    print(f"Criterion 6, holdout 2011-2019, cost {H.COST} pips/trade, sized to 3% max DD")
    print(f"{'id':4s} {'worst year %':>12s} {'worst month %':>13s} {'losing months':>13s}  result")
    for vid, (on, n_down, mode) in H.VARIANTS.items():
        parts = []
        for s, g in full.items():
            fl = H.flags(g["rel_volume"].values, on, n_down)[mask[s]]
            h = g[mask[s]]
            traded = h["pips"].notna().values
            size = np.where(fl, 0.0 if mode == "skip" else 0.5, 1.0) * traded
            parts.append(pd.Series(size * (h["pips"].fillna(0).values - H.COST), index=h["night"].values))
        nightly = pd.concat(parts).groupby(level=0).sum().sort_index()
        eq = nightly.cumsum()
        dd = max((eq.cummax().clip(lower=0) - eq).max(), 1e-9)
        scale = 3.0 / dd                                   # % of account per pip
        yearly = nightly.groupby(nightly.index.year).sum() * scale
        monthly = nightly.groupby(nightly.index.to_period("M")).sum() * scale
        worst = yearly.min()
        verdict = "PASS" if worst >= -1.2 else "MARGINAL" if worst >= -1.9 else "FAIL"
        print(f"{vid:4s} {worst:12.2f} {monthly.min():13.2f} {(monthly < 0).sum():6d}/{len(monthly):<6d}  {verdict}  "
              f"{ {int(y): round(v, 1) for y, v in yearly.items()} }")


if __name__ == "__main__":
    main()
