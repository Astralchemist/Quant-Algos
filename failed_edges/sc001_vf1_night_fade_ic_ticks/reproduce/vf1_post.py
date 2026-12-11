"""Battery / variants / 3D for the vendor-F1-research reruns (research.py -> trades_research.csv.gz, research_momo.py ->
trades_momo.csv.gz). IC M1 bars 2025-01..2026-10 (SEEN; vendor-reconstruction screening). EXPLORATORY.
R = net pips / 45 (the 45-pip stop in both scripts). Net pips already include the source's 0.7-pip commission
and the bid/ask spread on the path. Gross (approx.) = net + 0.7 + entry spread (exit spread is inside the path
and not separable from the dump). Exit time is not in the dump: exit_time = entry + 5 h (rule flat by 04:00).
Main rules = the Vendor-F1 reconstruction cell (entry 22:55, prior-day range, zone 0.3, fade, no filters) pooled over the
vendor's pairs EURAUD+AUDCAD; momo main = entry 23:00, lookback 60, min move 3, EURAUD+AUDCAD.
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import run_battery, key_row, sharpe, pbo_cscv
from report import write_edge, write_variants
from lib3d import surface, describe_surface

SL, COMM = 45.0, 0.7
PAIRS = ["EURAUD", "AUDCAD"]
DAYS = pd.date_range("2025-01-01", "2026-10-31", freq="D")
MON = pd.period_range("2025-01", "2026-10", freq="M")
CM = [0, 0.5, 1, 1.5, 2, 3]


def tr_of(d):
    t = pd.DataFrame({"entry_time": pd.to_datetime(d["time"]), "pair": d["sym"], "side": d["side"]})
    t["exit_time"] = t["entry_time"] + pd.Timedelta(hours=5)
    t["r_net"] = d["pips"].values / SL
    t["cost_comm_r"] = COMM / SL
    t["cost_spread_r"] = (d["spr"].values / SL) if "spr" in d else 0.0  # momo dump has no spread: gross = net + commission only
    t["r_gross"] = t["r_net"] + t["cost_comm_r"] + t["cost_spread_r"]
    return t.sort_values("exit_time").reset_index(drop=True)


def daily(t):
    return t.groupby(t["exit_time"].dt.normalize())["r_net"].sum().reindex(DAYS, fill_value=0).to_numpy()


def family(fam, df, keys, main_sel, sx, sy, fixed, title):
    rows, mats, srs, groups = [], [], [], {}
    for k, g in df.groupby(keys, dropna=False):
        kd = dict(zip(keys, k if isinstance(k, tuple) else (k,)))
        for scope, gg in (("pooled_EURAUD_AUDCAD", g[g.sym.isin(PAIRS)]),) + tuple((s, g[g.sym == s]) for s in sorted(g.sym.unique())):
            if len(gg) < 10:
                continue
            t = tr_of(gg)
            m = run_battery(t, risk_pct=0.01, label=str(kd))
            rows.append(dict(variant="|".join(f"{a}={b}" for a, b in kd.items()) + f"|{scope}", scope=scope,
                             source="existing (source grid row, rerun)", **kd, **key_row(m)))
            if scope == "pooled_EURAUD_AUDCAD":
                groups[tuple(str(v) for v in kd.values())] = t
                d = daily(t); mats.append(d); srs.append(sharpe(d, 1))
    # cost-multiplier variants (new) for the pooled scope
    for kk, t in groups.items():
        for c in CM:
            if c == 1:
                continue
            tc = t.assign(r_net=t["r_gross"] - c * (t["cost_comm_r"] + t["cost_spread_r"]))
            m = run_battery(tc, risk_pct=0.01, label=f"{kk} cost x{c}")
            rows.append(dict(variant="|".join(kk) + f"|pooled|cost x{c}", scope="pooled_EURAUD_AUDCAD", source="new (EXPLORATORY cost multiplier)",
                             cost_mult=c, **dict(zip(keys, kk)), **key_row(m)))
    V = pd.DataFrame(rows)
    write_variants(fam, V)
    n_trials = len(V)
    M = np.array(mats).T
    sel = tuple(str(main_sel[k]) for k in keys)
    T = groups[sel]
    m = run_battery(T, risk_pct=0.01, n_trials=n_trials, n_trials_source=f"{n_trials} variant rows (grid x scope + cost multipliers), ~/vendor-F1-research/RUNS.md",
                    trial_sharpes=srs, grid_matrix=M, pbo_splits=16, pbo_max_combos=2000, label=f"{fam} main {main_sel}")
    g = run_battery(T.assign(r_net=T["r_gross"]), risk_pct=0.01, label="gross (approx.)")
    write_edge(fam, m, T, gross_metrics=g, header=f"# {fam}: {main_sel}, EURAUD+AUDCAD, IC M1 2025-2026 (EXPLORATORY, seen)",
               extra={"R": "net pips / 45", "PBO": "daily pooled, S=16, 2000 combos", "exit time": "entry + 5 h (not in dump)"})
    # 3D
    def Z_of(fn):
        xs = sorted(df[sx].dropna().unique(), key=lambda v: float(v) if str(v).replace('.', '', 1).isdigit() else str(v))
        ys = sorted(df[sy].dropna().unique(), key=lambda v: float(v) if str(v).replace('.', '', 1).isdigit() else str(v))
        Z = np.full((len(ys), len(xs)), np.nan)
        for a, x in enumerate(xs):
            for b, y in enumerate(ys):
                kd = dict(main_sel); kd[sx] = x; kd[sy] = y
                t = groups.get(tuple(str(kd[k]) for k in keys))
                if t is not None and len(t) >= 10:
                    Z[b, a] = fn(t)
        return xs, ys, Z
    xs, ys, Z = Z_of(lambda t: sharpe(t.groupby(t.exit_time.dt.to_period("M"))["r_net"].sum().reindex(MON, fill_value=0).to_numpy(), 12))
    si = (ys.index(main_sel[sy]), xs.index(main_sel[sx])) if main_sel[sy] in ys and main_sel[sx] in xs else None
    surface(fam, f"sharpe_{sx}_x_{sy}", [str(x) for x in xs], [str(y) for y in ys], Z, sx, sy, "net Sharpe (ann.)",
            f"{title}: {describe_surface(Z, si, 'Sharpe')}", x_is_cat=True, y_is_cat=True,
            mark=(str(main_sel[sx]), str(main_sel[sy])) if si else None, subtitle="IC M1 2025-2026, EURAUD+AUDCAD pooled; EXPLORATORY")
    Zc = np.full((len(CM), len(xs)), np.nan)
    for a, x in enumerate(xs):
        kd = dict(main_sel); kd[sx] = x
        t = groups.get(tuple(str(kd[k]) for k in keys))
        if t is None:
            continue
        for b, c in enumerate(CM):
            Zc[b, a] = (t["r_gross"] - c * (t["cost_comm_r"] + t["cost_spread_r"])).mean()
    surface(fam, f"cost_x_{sx}_meanR", [str(x) for x in xs], CM, Zc, sx, "cost multiplier", "mean net R/trade",
            f"{title}: {np.mean(Zc[CM.index(1)] > 0)*100:.0f}% of {sx} values > 0 at 1x cost, {np.mean(Zc[0] > 0)*100:.0f}% at zero cost",
            x_is_cat=True, mark=(str(main_sel[sx]), 1))
    Zm = np.full((len(MON), len(xs)), np.nan)
    for a, x in enumerate(xs):
        kd = dict(main_sel); kd[sx] = x
        t = groups.get(tuple(str(kd[k]) for k in keys))
        if t is not None:
            Zm[:, a] = t.groupby(t.exit_time.dt.to_period("M"))["r_net"].sum().reindex(MON, fill_value=0).values
    surface(fam, f"month_x_{sx}_netR", [str(x) for x in xs], [str(p) for p in MON], Zm, sx, "month", "net R",
            f"{title}: {np.mean(Zm > 0)*100:.0f}% of month x {sx} cells > 0", x_is_cat=True, y_is_cat=True)
    print(fam, "rows", n_trials)


def main():
    r = pd.read_csv(HERE / "trades_research.csv.gz")
    for c in ["entry", "range", "zone", "dir", "max_spread", "min_range"]:
        r[c] = r[c].astype(str)
    family("vendor-F1-research", r, ["entry", "range", "zone", "dir", "max_spread", "min_range"],
           dict(entry="1375", range="prev", zone="0.3", dir="fade", max_spread="nan", min_range="nan"),
           "zone", "entry", {}, "Vendor-F1 prior-range fade")
    m = pd.read_csv(HERE / "trades_momo.csv.gz")
    for c in ["entry", "lookback", "min_move"]:
        m[c] = m[c].astype(str)
    family("vf1_momo", m, ["entry", "lookback", "min_move"], dict(entry="1380", lookback="60", min_move="3"),
           "lookback", "min_move", {}, "Vendor-F1 last-move fade")


if __name__ == "__main__":
    main()
