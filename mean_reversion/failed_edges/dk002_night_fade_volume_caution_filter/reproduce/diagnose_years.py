"""Why did the night fade rule make money in some years and lose in others?

Per pair and year, for the 'A shared' rule (fade the last 60 min at 23:00):
  trades, win rate, average win / loss (pips), stops hit and pips lost to them,
  gross pips, cost pips (commission + swap), net pips,
and for the market itself on every Mon-Thu night:
  median 23:00-04:00 range (pips), and the continuation rate: how often the
  60-min move into 23:00 kept going by >= 10 pips before reverting by 4 pips
  (the case a fade strategy loses on).

usage: python3 diagnose_years.py <npz_dir> <ic_ticks_dir>
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import sim_candles as S


def market_profile(t, mid, pip):
    tv = t.values
    mod = (t.hour * 60 + t.minute).values
    c, h, l = mid["c"], mid["h"], mid["l"]
    rows = []
    for k in np.flatnonzero((mod == 23 * 60) & (t.dayofweek <= 3)):
        j = int(np.searchsorted(tv, tv[k] - np.timedelta64(60, "m")))
        night = pd.Timestamp(tv[k]).normalize()
        end = int(np.searchsorted(tv, np.datetime64(night + pd.Timedelta(days=1, hours=4))))
        if j >= k or end <= k:
            continue
        move = c[k - 1] - c[j]
        rng = (h[k:end].max() - l[k:end].min()) / pip
        d = np.sign(move)
        path = (c[k:end] - c[k - 1]) * d / pip          # + = move continues, - = reverts
        cont = np.flatnonzero(path >= 10)
        rev = np.flatnonzero(path <= -4)
        continued = len(cont) and (not len(rev) or cont[0] < rev[0])
        rows.append((night.year, rng, bool(continued), abs(move) / pip))
    return pd.DataFrame(rows, columns=["year", "range", "continued", "move"])


def main():
    sp = S.specs()
    out = []
    for sym in S.PAIRS:
        try:
            t, mid = S.load(sym)
        except FileNotFoundError:
            continue
        spr = S.ic_spread_profile(sym)
        if spr is None:
            continue
        spec = sp.loc[sym]
        tr = S.simulate(sym, t, mid, spr, spec, S.RULES["A shared"])
        tr["cost_pips"] = (tr["pips"] * spec["usd_pip_lot"] - tr["usd"]) / spec["usd_pip_lot"]
        mk = market_profile(t, mid, spec["pip"])
        for y, g in tr.groupby(tr["night"].dt.year):
            m = mk[mk["year"] == y]
            stops = g[g["pips"] <= -S.RULES["A shared"][4] + 0.01]
            out.append(dict(
                pair=sym, year=y, trades=len(g), win=round((g["pips"] > 0).mean(), 2),
                avg_win=round(g.loc[g["pips"] > 0, "pips"].mean(), 1),
                avg_loss=round(g.loc[g["pips"] <= 0, "pips"].mean(), 1),
                stops=len(stops), stop_pips=round(stops["pips"].sum()),
                gross=round(g["pips"].sum()), costs=round(g["cost_pips"].sum()),
                net=round(g["pips"].sum() - g["cost_pips"].sum()),
                night_range=round(m["range"].median(), 1),
                continuation=f"{m['continued'].mean():.0%}",
                usd_per_lot=round(g["usd"].sum())))
    r = pd.DataFrame(out)
    r.to_csv("diagnosis.csv", index=False)
    pd.set_option("display.width", 220)
    print(r.to_string(index=False))
    if not r.empty:
        print("\ncorrelation across pair-years with net pips:")
        x = r.assign(cont=r["continuation"].str.rstrip("%").astype(float))
        for col in ("night_range", "cont", "stops", "costs"):
            print(f"  {col:12s} {x[col].corr(x['net']):+.2f}")


if __name__ == "__main__":
    main()
