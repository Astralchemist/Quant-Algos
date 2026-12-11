"""Post-process the night-fade engine outputs (validate.csv, trades_base/, grid_cfg.csv, grid_mo.npy):
metrics for duka_night_fade_books (A shared + B book) and duka_night_fade_cost (18 prereg cost variants),
variants.csv for both, PBO/DSR over every config run, 3D surfaces in models3d/duka_night_fade/.
All EXPLORATORY (seen data) except the prereg cost-variant holdout 2006-2010 rows.
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import run_battery, key_row, sharpe, pbo_cscv, newey_west_t, max_drawdown
from report import write_edge, write_variants
from lib3d import surface, describe_surface

PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
MONTHS = pd.period_range("2006-01", "2025-12", freq="M")
MAIN = [0, 1, 2]
FAM3D = "duka_night_fade"


def load_trades(name):
    t = pd.read_csv(HERE / "trades_base" / f"{name}.csv", parse_dates=["night", "entry_time", "exit_time"])
    return t.sort_values("exit_time").reset_index(drop=True)


def risk_for(t):
    cum = t["r_net"].cumsum()
    mdd = (cum - cum.cummax().clip(lower=0)).min()
    return 0.03 / abs(mdd) if mdd < 0 else 0.01


def main():
    C = pd.read_csv(HERE / "grid_cfg.csv")
    MO = np.load(HERE / "grid_mo.npy")              # cfg x pair x month x [n, gross, spread, comm, swap]
    net = MO[..., 1] - MO[..., 2] - MO[..., 3] - MO[..., 4]
    n = MO[..., 0]
    pooled = net[:, MAIN, :].sum(1)                  # cfg x month (R), 3 main pairs
    pooled_n = n[:, MAIN, :].sum(1)
    pooled_g = MO[:, :3, :, 1].sum(1)
    pooled_c = MO[:, :3, :, 2:5].sum(axis=(1, 3))
    # trial count: every config run here (x per-pair/pooled views are not new trials) + ledger variants
    LEDGER = {"caution V0-V10 (duka #5)": 11, "cost variants (duka #6)": 18, "books A/B rules (duka #11)": 5,
              "in-sample design V0-V10 (duka #4)": 11}
    n_trials = len(C) + sum(LEDGER.values())
    srs = np.array([sharpe(pooled[i], 1) for i in range(len(C))])
    srs_f = srs[np.isfinite(srs)]
    act = pooled_n.sum(1) >= 50
    pb = pbo_cscv(pooled[act].T, n_splits=16, max_combos=3000)
    rows = []
    for i, c in C.iterrows():
        tot = pooled_n[i].sum()
        if tot == 0:
            continue
        y = pd.Series(pooled[i], index=MONTHS)
        yy = y.groupby(y.index.year).sum()
        t, _ = newey_west_t(pooled[i], 3)
        rows.append(dict(variant=c["id"], source=c["source"], **{k: c[k] for k in ["entry_h", "lb", "mn", "mx", "tp", "sl", "exit_off", "dirn", "etype", "elim", "be", "smult"]},
                         n_trades=int(tot), expectancy_R=pooled[i].sum() / tot, gross_expectancy_R=pooled_g[i].sum() / tot,
                         cost_R_per_trade=pooled_c[i].sum() / tot, sum_R=pooled[i].sum(),
                         sharpe_ann_monthly=sharpe(pooled[i], 12), nw_t_monthly=t, max_dd_R=max_drawdown(np.cumsum(pooled[i])),
                         pct_positive_years=100 * (yy > 0).mean(),
                         holdout_2006_2010_R=y["2006":"2010"].sum(), seen_2011_2025_R=y["2011":"2025"].sum(),
                         first_half_mean_R=pooled[i][:120].sum() / max(pooled_n[i][:120].sum(), 1),
                         second_half_mean_R=pooled[i][120:].sum() / max(pooled_n[i][120:].sum(), 1),
                         breakeven_cost_multiplier=(pooled_g[i].sum() / pooled_c[i].sum()) if pooled_c[i].sum() > 0 else np.nan,
                         **{f"R_{p}": net[i, j].sum() for j, p in enumerate(PAIRS)}))
    V = pd.DataFrame(rows)
    V["pbo_family"] = pb["pbo"]
    write_variants("duka_night_fade_books", V)
    prov = {"trial count for DSR": f"{n_trials} = {len(C)} engine configs (grid_cfg.csv) + ledger {LEDGER}",
            "PBO": f"CSCV S=16, 3000 of 12870 combos, {act.sum()} configs with >=50 trades, monthly pooled 3-pair net R 2006-2025",
            "engine": "nf_engine.py (numba port of ~/duka/sim_candles.py / cost_eval.py), check: validate.csv vs ~/duka/cost_holdout.out & full_test.out",
            "R": "net pips / stop pips", "risk": "3% / |max DD in R| over 2006-2025 (source's 3%-DD sizing)"}
    # A shared (book A) main battery
    A = load_trades("A_shared")
    iA = C.index[C.id == "A_shared"][0]
    m = run_battery(A, risk_pct=risk_for(A), n_trials=n_trials, n_trials_source=prov["trial count for DSR"],
                    trial_sharpes=srs_f, grid_matrix=pooled[act].T, pbo_splits=16, pbo_max_combos=3000,
                    null_trades=None, label="A shared, GBPCAD+EURAUD+USDCAD, 2006-2025 (book A)", cost_unit_pips=None)
    # random-direction twin: follow is a deterministic flip; use the S4 follow config at X4 as the opposite-direction twin
    tw = C.index[C.id == "S4_exit1680_dir-1"]
    if len(tw):
        j = tw[0]
        m["opposite_direction_mean_R"] = float(pooled[j].sum() / max(pooled_n[j].sum(), 1))
        m["notes"].append("no random-direction twin in the source pipeline; 'opposite_direction_mean_R' = same rule, follow direction")
    g = run_battery(A.assign(r_net=A["r_gross"]), risk_pct=risk_for(A), label="gross (mid-to-mid)")
    write_edge("duka_night_fade_books", m, A, gross_metrics=g,
               header="# duka_night_fade_books: 'A shared' night fade, book A (3 pairs), Dukascopy M1 2006-2025 (EXPLORATORY, seen; prereg cost holdout 2006-10 inside)",
               extra=prov)
    B = pd.concat([load_trades(f"B_{s}") for s in ["GBPCAD", "EURAUD", "USDCAD"]]).sort_values("exit_time")
    mb = run_battery(B, risk_pct=risk_for(B), n_trials=n_trials, n_trials_source=prov["trial count for DSR"], trial_sharpes=srs_f,
                     label="book B (per-pair B rules), 2006-2025")
    write_edge("duka_night_fade_books/book_B", mb, B, header="# book B: B GBPCAD + B EURAUD + B USDCAD", extra=prov)
    # cost variants: prereg holdout 2006-2010
    val = pd.read_csv(HERE / "validate.csv")
    cv = val[val.variant.str.match(r"^X[4R]-")].copy()
    cv["variant_id"] = cv["variant"] + "-C" + cv["comm"].map(lambda x: f"{x:g}")
    cv["source"] = "existing (prereg PREREGISTERED_cost_variants.md)"
    write_variants("duka_night_fade_cost", cv)
    X4 = load_trades("X4-M")
    H = X4[(X4.night >= "2006-01-01") & (X4.night <= "2010-12-31")].copy()
    mh = run_battery(H, risk_pct=risk_for(H), n_trials=18 + len(C), n_trials_source="18 prereg cost variants + engine grid",
                     trial_sharpes=srs_f, label="X4-M-C7 prereg holdout 2006-2010 (FAIL in source)")
    gh = run_battery(H.assign(r_net=H["r_gross"]), risk_pct=risk_for(H), label="gross")
    write_edge("duka_night_fade_cost", mh, H, gross_metrics=gh,
               header="# duka_night_fade_cost: cost variant X4-M-C7 (base execution), prereg holdout 2006-2010",
               extra={"source table": "~/duka/cost_holdout.out", **prov})
    # ---------------- 3D ----------------
    def Zof(prefix, xs, ys, key, fx, fy):
        Z = np.full((len(ys), len(xs)), np.nan)
        for a, x in enumerate(xs):
            for b, y in enumerate(ys):
                k = C.index[C.id == prefix.format(x=fx(x), y=fy(y))]
                if len(k):
                    i = k[0]
                    Z[b, a] = key(i)
        return Z
    shp = lambda i: sharpe(pooled[i], 12)
    LB, MN = [15, 30, 60, 90, 120], [2, 3, 5, 8]
    Z = Zof("S1_lb{x}_mn{y}", LB, MN, shp, int, int)
    surface(FAM3D, "sharpe_lookback_x_minmove", LB, MN, Z, "lookback (min)", "min move (pips)", "net Sharpe (ann.)",
            f"Night fade: {describe_surface(Z, (MN.index(3), LB.index(60)), 'Sharpe')}", mark=(60, 3),
            subtitle="3 pairs pooled, 2006-2025, TP4/SL45/flat 04:00, IC costs; EXPLORATORY")
    TP, SL = [2, 3, 4, 6, 8], [15, 30, 45, 60, 250]
    Z = Zof("S2_tp{x}_sl{y}", TP, SL, shp, int, int)
    surface(FAM3D, "sharpe_tp_x_sl", TP, SL, Z, "take profit (pips)", "stop (pips)", "net Sharpe (ann.)",
            f"Night fade: {describe_surface(Z, (SL.index(45), TP.index(4)), 'Sharpe')}", mark=(4, 45))
    CM = [0, 0.5, 1, 1.5, 2, 3]
    Zc = np.full((len(CM), len(TP)), np.nan)
    for a, tp in enumerate(TP):
        i = C.index[C.id == f"S2_tp{tp}_sl45"][0]
        nn = pooled_n[i].sum()
        for b, k in enumerate(CM):
            Zc[b, a] = (pooled_g[i].sum() - k * pooled_c[i].sum()) / nn
    surface(FAM3D, "cost_x_tp_meanR", TP, CM, Zc, "take profit (pips)", "cost multiplier (spread+comm+swap)", "mean net R/trade",
            f"Gross positive, net crosses zero below 1x cost at every TP ({np.mean(Zc[CM.index(1)] > 0)*100:.0f}% of TPs > 0 at 1x)",
            mark=(4, 1), subtitle="post-hoc cost scaling of S2 slice (SL45); exact spread-mult reruns in cost_x_tp_meanR_spreadexact")
    SM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
    Z = Zof("S3_spread{y}_tp{x}", TP, SM, lambda i: pooled[i].sum() / max(pooled_n[i].sum(), 1), int, lambda v: v)
    surface(FAM3D, "cost_x_tp_meanR_spreadexact", TP, SM, Z, "take profit (pips)", "IC spread multiplier (path re-simulated)",
            "mean net R/trade", "Exact re-simulation: even zero spread leaves commission+swap > edge" if np.nanmax(Z[0]) <= 0 else
            "Exact re-simulation: positive only at reduced spread", mark=(4, 1.0))
    yrs = list(range(2006, 2026))
    Zy = np.full((len(yrs), len(TP)), np.nan)
    for a, tp in enumerate(TP):
        i = C.index[C.id == f"S2_tp{tp}_sl45"][0]
        s = pd.Series(pooled[i], index=MONTHS)
        Zy[:, a] = s.groupby(s.index.year).sum().reindex(yrs).values
    surface(FAM3D, "year_x_tp_netR", TP, yrs, Zy, "take profit (pips)", "year", "net R per year",
            f"Regime-driven: {np.mean(Zy > 0)*100:.0f}% of year x TP cells > 0; 2006-10 (prereg holdout) all negative" if np.all(Zy[:5] <= 0) else
            f"Regime-driven: {np.mean(Zy > 0)*100:.0f}% of year x TP cells > 0", mark=(4, 2008))
    EX = [23 * 60 + 58, 24 * 60 + 120, 24 * 60 + 240, 24 * 60 + 360, 24 * 60 + 480]
    Z = Zof("S4_exit{x}_dir{y}", EX, [1, -1], shp, int, int)
    surface(FAM3D, "sharpe_exit_x_direction", ["23:58", "02:00", "04:00", "06:00", "08:00"], ["fade", "follow"], Z,
            "flat time", "direction", "net Sharpe (ann.)", "Neither fade nor follow is positive at any flat time" if np.nanmax(Z) <= 0 else
            f"Direction/exit: max Sharpe {np.nanmax(Z):.2f}", x_is_cat=True, y_is_cat=True, mark=("04:00", "fade"))
    # random sample marginal: lookback x tp, median Sharpe over the sample
    R = V[V.variant.str.startswith("R")]
    P = R.pivot_table(index="tp", columns="lb", values="sharpe_ann_monthly", aggfunc="median")
    surface(FAM3D, "sample_median_sharpe_lb_x_tp", list(P.columns), list(P.index), P.values, "lookback (min)", "take profit (pips)",
            "median net Sharpe over sampled configs", f"Random sample of the 160k space: {describe_surface(P.values, None, 'median Sharpe')}",
            subtitle=f"{len(R)} configs sampled from {R.source.iloc[0] if len(R) else ''}")
    print("rows", len(V), "PBO", pb["pbo"], "n_trials", n_trials)


if __name__ == "__main__":
    main()
