"""Score the pre-registered caution variants V0-V10 on the 2011-2019 holdout.

Frozen with PREREGISTERED_caution_filter.md (2026-11-02). Reads
night_conditions.csv produced by night_conditions.py on the full candle data,
keeps only holdout nights (2011-01-01 .. 2019-12-31), and reports for each
variant: net pips after costs, trades, stop-outs per 100 trades, positive
years, the circular-shift permutation p-value vs V0, Holm-adjusted p, and
PASS/FAIL against the five pre-registered criteria. Run with COST=<pips> for
normal costs and again with the stress cost.

usage: COST=1.3 STRESS_COST=<pips> python3 holdout_eval.py night_conditions.csv
"""
import os
import sys

import numpy as np
import pandas as pd

COST = float(os.environ.get("COST", "1.3"))
STRESS_COST = float(os.environ.get("STRESS_COST", "2.0"))
MAIN = ["GBPCAD", "EURAUD", "USDCAD"]
VARIANTS = {   # id: (on, n_down, mode) ; n_down 0 = that night only ; on None = no filter
    "V0": (None, 0, "skip"), "V1": (1.7, 0, "skip"), "V2": (2.3, 0, "skip"),
    "V3": (1.7, 2, "skip"), "V4": (1.7, 2, "half"), "V5": (1.7, 3, "skip"),
    "V6": (1.7, 3, "half"), "V7": (2.3, 2, "skip"), "V8": (2.3, 2, "half"),
    "V9": (2.3, 3, "skip"), "V10": (2.3, 3, "half"),
}
BAND = 1.3
STOP = -44.9
N_PERM = 2000


def flags(vol, on, n_down):
    if on is None:
        return np.zeros(len(vol), bool)
    caution, downs, prev, out = False, 0, None, []
    for v in vol:
        if pd.notna(v):
            if v > on:
                caution, downs = True, 0
            elif caution:
                if n_down == 0:
                    caution = False
                else:
                    downs = downs + 1 if (prev is not None and v < prev and v < BAND) else 0
                    if downs >= n_down:
                        caution, downs = False, 0
            prev = v
        out.append(caution)
    return np.array(out)


def score(groups, fl_by_sym, mode, cost):
    net = trades = stops = 0.0
    years = {}
    for sym, g in groups.items():
        fl = fl_by_sym[sym]
        traded = g["pips"].notna().values
        size = np.where(fl, 0.0 if mode == "skip" else 0.5, 1.0) * traded
        pnl = size * (g["pips"].fillna(0).values - cost)
        net += pnl.sum()
        trades += size.sum()
        stops += (size * (g["pips"].fillna(0).values <= STOP)).sum()
        for y, v in pd.Series(pnl, index=g["night"].dt.year).groupby(level=0).sum().items():
            years[y] = years.get(y, 0) + v
    return net, trades, stops, years


def holm(pvals):
    order = sorted(pvals, key=pvals.get)
    m, adj, running = len(order), {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (m - i) * pvals[k]))
        adj[k] = running
    return adj


def main():
    f = pd.read_csv(sys.argv[1], parse_dates=["night"]).sort_values(["sym", "night"])
    f = f[f["sym"].isin(MAIN)]
    # flags use the whole series (rolling volume needs history), scoring uses holdout nights only
    full = {s: g.reset_index(drop=True) for s, g in f.groupby("sym")}
    hold_mask = {s: ((g["night"] >= "2011-01-01") & (g["night"] <= "2019-12-31")).values for s, g in full.items()}
    groups = {s: g[hold_mask[s]].reset_index(drop=True) for s, g in full.items()}
    rng = np.random.default_rng(7)
    rows, pvals = {}, {}
    base = {}
    for vid, (on, n_down, mode) in VARIANTS.items():
        fl = {s: flags(full[s]["rel_volume"].values, on, n_down)[hold_mask[s]] for s in full}
        net, trades, stops, years = score(groups, fl, mode, COST)
        s_net = score(groups, fl, mode, STRESS_COST)[0]
        rows[vid] = dict(net=net, trades=trades, stops_per_100=100 * stops / max(trades, 1),
                         pos_years=sum(v > 0 for v in years.values()), n_years=len(years),
                         stress_net=s_net, years={y: round(v) for y, v in sorted(years.items())})
        if vid == "V0":
            base = rows[vid]
            continue
        null = []
        for _ in range(N_PERM):
            sh = {s: np.roll(fl[s], rng.integers(max(len(fl[s]), 1))) for s in fl}
            null.append(score(groups, sh, mode, COST)[0])
        pvals[vid] = (np.array(null) >= net).mean()
    adj = holm(pvals)
    print(f"Holdout 2011-2019, pairs {MAIN}, cost {COST} pips/trade, stress {STRESS_COST}")
    print(f"{'id':4s} {'net':>7s} {'trades':>7s} {'stops/100':>9s} {'+years':>7s} {'stress':>7s} {'p':>6s} {'p_holm':>6s}  result  per-year")
    for vid, r in rows.items():
        if vid == "V0":
            verdict, p, pa = "baseline", "", ""
        else:
            ok = [r["net"] > base["net"], r["stops_per_100"] < base["stops_per_100"], adj[vid] < 0.05,
                  r["pos_years"] >= 6, r["stress_net"] > 0]
            verdict = "PASS" if all(ok) else "FAIL " + "".join("x" if not o else "." for o in ok)
            p, pa = f"{pvals[vid]:.3f}", f"{adj[vid]:.3f}"
        print(f"{vid:4s} {r['net']:7.0f} {r['trades']:7.0f} {r['stops_per_100']:9.2f} "
              f"{r['pos_years']:>3d}/{r['n_years']:<3d} {r['stress_net']:7.0f} {p:>6s} {pa:>6s}  {verdict:9s} {r['years']}")
    print("criteria order in FAIL marks: net>V0, fewer stops, Holm p<0.05, >=6 positive years, stress net>0")


if __name__ == "__main__":
    main()
