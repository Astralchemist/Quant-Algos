"""vendor-F1-research config grids that only exist as per-config fit/test summaries (no per-period returns):
tick_grid.csv (sim_ticks.py, 25,920 rows), icm_grid.csv (icm_research.py, 288), gold_grid.csv (sim_gold.py, 180).
The tick sources: ticks_*.csv (IC 2026, still present) but the gold day-tick CSV is a dangling symlink (Vendor-F1 RUNS.md I-2).
These are NOT rerun here (sim_ticks/icm are tick-level; the copy rerun would need a free CPU slot for hours);
everything below is computed from the stored CSVs. Fit = Jan-Jun 2026, test = Jul-Oct 2026 (sim_ticks.py docstring).
Overfitting check without periods: Spearman(fit, test) and the test result of the top-decile-by-fit configs.
3D: param A x param B x TEST annualised return (other params at the best-fit config, marked); the 'time' surface
is fit vs test (the only two periods that exist).
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import to_jsonable
from report import write_variants
from lib3d import surface, describe_surface

ROOT = Path("~/failed-edges")


def overfit(df, fit, test, minfit=None):
    d = df.dropna(subset=[fit, test])
    rho = stats.spearmanr(d[fit], d[test]).correlation
    top = d[d[fit] >= d[fit].quantile(0.9)]
    best = d.loc[d[fit].idxmax()]
    return dict(n_configs=len(d), spearman_fit_test=rho, top_decile_by_fit_test_mean=top[test].mean(),
                top_decile_test_positive_pct=100 * (top[test] > 0).mean(), all_test_positive_pct=100 * (d[test] > 0).mean(),
                best_fit_value=best[fit], best_fit_test_value=best[test], best_fit_config=best.drop([fit, test]).to_dict())


def write(fam, df, ov, src, note):
    df = df.assign(source="existing (stored grid row)")
    write_variants(fam, df)
    d = ROOT / "metrics" / fam
    (d / "metrics.json").write_text(json.dumps({"net": to_jsonable(ov), "source": src, "note": note}, indent=1, default=str))
    md = [f"# {fam}: grid summary battery (reduced: fit/test summaries only)", "", "| Metric | Value |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in to_jsonable(ov).items()]
    md += ["", f"Source: {src}. {note}"]
    (d / "metrics.md").write_text("\n".join(md) + "\n")


def surf_from(df, fam, name, a, b, z, fit, fixed, title_prefix, mark_cfg):
    sub = df.copy()
    for k, v in fixed.items():
        if k not in (a, b):
            sub = sub[sub[k] == v]
    P = sub.pivot_table(index=b, columns=a, values=z, aggfunc="mean")
    xs, ys = list(P.columns), list(P.index)
    Z = P.values
    sel = (ys.index(mark_cfg[b]), xs.index(mark_cfg[a])) if mark_cfg[b] in ys and mark_cfg[a] in xs else None
    surface(fam, name, xs, ys, Z, a, b, z, f"{title_prefix}: {describe_surface(Z, sel, 'test return')}",
            mark=(mark_cfg[a], mark_cfg[b]) if sel else None, subtitle="other params at the best-fit config; stored CSV")


def main():
    # tick grid
    t = pd.read_csv("~/vendor-F1-research/tick_grid.csv")
    t["test_ann_ret_pct"] = t["test_ann_ret_pct"].astype(float)
    ok = t[t.fit_trades >= 20]
    ov = overfit(ok.drop(columns=[c for c in ok.columns if c.startswith(("fit_", "test_")) and c not in ("fit_ann_ret_pct", "test_ann_ret_pct")]),
                 "fit_ann_ret_pct", "test_ann_ret_pct")
    write("vf1_tick_grid", t, ov, "~/vendor-F1-research/tick_grid.csv (sim_ticks.py, Vendor-F1 RUNS.md #3)",
          "Fit Jan-Jun 2026 / test Jul-Oct 2026, IC ticks, sized to 3% DD in fit.")
    best = ok.loc[ok.fit_ann_ret_pct.idxmax()]
    cfg = best.to_dict()
    sym = best["sym"]
    ts = t[t.sym == sym]
    surf_from(ts, "vf1_tick_grid", "test_ret_tp_x_sl", "tp", "sl", "test_ann_ret_pct", "fit_ann_ret_pct",
              {k: cfg[k] for k in ["lookback", "min_move", "max_move", "max_spread", "exit_h"]}, f"{sym} tick grid", cfg)
    surf_from(ts, "vf1_tick_grid", "test_ret_lookback_x_minmove", "lookback", "min_move", "test_ann_ret_pct", "fit_ann_ret_pct",
              {k: cfg[k] for k in ["tp", "sl", "max_move", "max_spread", "exit_h"]}, f"{sym} tick grid", cfg)
    # fit vs test ('time') x tp
    sub = ts
    for k in ["lookback", "min_move", "max_move", "max_spread", "exit_h", "sl"]:
        sub = sub[sub[k] == cfg[k]]
    P = sub.set_index("tp")[["fit_ann_ret_pct", "test_ann_ret_pct"]].sort_index()
    surface("vf1_tick_grid", "period_x_tp_ret", list(P.index), ["fit Jan-Jun 2026", "test Jul-Oct 2026"], P.values.T,
            "TP (pips)", "period", "annualised return (%)", f"{sym}: fit winners {'reverse' if P.test_ann_ret_pct.mean() < 0 else 'hold'} out of sample",
            y_is_cat=True, mark=(cfg["tp"], "fit Jan-Jun 2026"))
    (ROOT / "models3d" / "vf1_tick_grid" / "NOTE.md").write_text(
        "Cost surface not produced: tick_grid.csv was computed at one fixed IC cost (sim_ticks.py), so no cost axis exists "
        "without a tick-level rerun. The time surface has only 2 periods (fit/test).\n")
    # icm grid
    g = pd.read_csv("~/vendor-F1-research/icm_grid.csv")
    ov = overfit(g[["sym", "entry", "lookback", "min_move", "tp", "sl", "fit_ann", "test_ann"]], "fit_ann", "test_ann")
    write("vf1_icm_grid", g, ov, "~/vendor-F1-research/icm_grid.csv (icm_research.py, Vendor-F1 RUNS.md #4)",
          "IC Markets Vendor-F2 night entries reconstruction, IC ticks 2026 fit/test.")
    best = g.loc[g.fit_ann.idxmax()].to_dict()
    gs = g[(g.sym == best["sym"]) & (g.entry == best["entry"])]
    surf_from(gs, "vf1_icm_grid", "test_ret_tp_x_sl", "tp", "sl", "test_ann", "fit_ann",
              {"lookback": best["lookback"], "min_move": best["min_move"]}, f"{best['sym']} ICM grid", best)
    (ROOT / "models3d" / "vf1_icm_grid" / "NOTE.md").write_text("Cost and year surfaces not possible: fixed cost, fit/test only (icm_grid.csv).\n")
    # gold grid (sim_gold.py)
    gg = pd.read_csv("~/vendor-F1-research/gold_grid.csv")
    for sysname in gg.system.unique():
        s = gg[gg.system == sysname]
        ov = overfit(s[["cfg", "fit_ann", "test_ret"]], "fit_ann", "test_ret")
        write(f"vf1_gold_grid_{sysname}", s, ov, "~/vendor-F1-research/gold_grid.csv (~/myfxbook-algos/sim_gold.py, Vendor-F1 RUNS.md #5; gold.out empty)",
              "Fit/test stats per config; the gold tick CSV symlink is dangling, so no rerun is possible from raw ticks.")
        (ROOT / "models3d" / f"vf1_gold_grid_{sysname}").mkdir(parents=True, exist_ok=True)
        (ROOT / "models3d" / f"vf1_gold_grid_{sysname}" / "NOTE.md").write_text(
            "No 3D surface: configs are stored as opaque tuples in one 'cfg' column of gold_grid.csv with fit/test summary "
            "stats only; see metrics/" + f"vf1_gold_grid_{sysname}" + "/metrics.md for the fit-vs-test overfitting check.\n")
    print("ok")


if __name__ == "__main__":
    main()
