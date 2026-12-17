"""Grid-level families: time map (part A trade-level light rerun + stored cells), passive fade (stored),
M1 atlas (stored).  Fork B 2026-11-12.  usage: python run_grids.py timemap|passive|atlas

Sealed-data rule: timemap.py / passive_fade.py read cost inputs from data/h1f_*.npz (2026 forward files),
so they are NOT re-run.  The time-map part A rerun below rebuilds the H1 open->close returns from
2007-2025 bars only and takes the per-pair, per-hour cost from the stored output timemap_cells.csv
(cost is constant per pair-hour in timemap.py: cost24[hour]), so no sealed file is opened.
"""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "~/failed-edges/metrics")
sys.path.insert(0, "~/failed-edges/models3d")
sys.path.insert(0, "~/failed-edges/reruns/weekly_mr_base")
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

ALGO = Path("~/Development/algo-scan")
PROT = ALGO / "protocol_2026-11-08"
COSTK = [0, 0.5, 1, 1.5, 2, 3]
FE = Path("~/failed-edges")


def timemap():
    import scan  # patched copy (no h1f)
    HERE = FE / "reruns/timemap"; (HERE / "out").mkdir(parents=True, exist_ok=True)
    log = open(HERE / "out/run_grids_timemap.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))
    C = pd.read_csv(PROT / "timemap_cells.csv")
    A = C[C.part == "A"].copy()
    A["pair"] = A.key.str.split(" ").str[0]
    A["hour"] = A.key.str.split(" ").str[1].str[1:].astype(int)
    A["wd"] = A.key.str.split(" ").str[2].str[2:].astype(int)
    cost24 = A.groupby(["pair", "hour"]).cost.first()
    HOLD16 = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "NZDUSD", "EURGBP", "EURJPY", "GBPJPY", "AUDJPY",
              "EURCHF", "AUDNZD", "GBPAUD", "NZDCAD", "EURNZD", "GBPCHF"]
    pairs = sorted(A.pair.unique())
    rows, mats, ids, ylist = [], [], [], {}
    months = pd.period_range("2007-01", "2025-12", freq="M")
    chk = {}
    for s in pairs:
        scan.DATA = ALGO / ("holdout_mp" if s in HOLD16 else "data")
        d = scan.load(s)
        t = pd.DatetimeIndex(d["t"]); pip = 0.01 if s.endswith("JPY") else 1e-4
        f = pd.DataFrame(dict(o=d["o"], c=d["c"]), index=t)
        f = f[~f.index.duplicated()].sort_index()
        f["r"] = (f.c - f.o) / pip; f["hour"] = f.index.hour; f["wd"] = f.index.dayofweek
        y = f.index.year
        f["per"] = np.where((y >= 2007) & (y <= 2016), 0, np.where((y >= 2017) & (y <= 2025), 1, -1))
        f["cost"] = cost24.loc[s].reindex(range(24)).values[f.hour.values]
        for (h, wd), g in f.groupby(["hour", "wd"]):
            key = f"{s} h{h:02d} wd{wd}"
            x = g.r.values; per = g.per.values; dd = per == 0; cc = per == 1
            if dd.sum() < 2 or cc.sum() < 2:
                continue
            dirn = 1.0 if x[dd].mean() >= 0 else -1.0
            net = dirn * x - g.cost.values
            day = g.index.normalize()
            s_ = pd.Series(net[cc]).groupby(day[cc]).sum(); sd = s_.std(ddof=1)
            tchk = s_.mean() / (sd / math.sqrt(len(s_))) if sd > 0 else 0.0
            chk[key] = dict(n_disc=int(dd.sum()), n_chk=int(cc.sum()), gross_chk=float(dirn * x[cc].mean()),
                            net_chk=float(net[cc].mean()), t_chk=float(tchk), dir=dirn)
            ok = per >= 0
            mo = pd.Series(net[ok], index=g.index[ok].to_period("M")).groupby(level=0).sum().reindex(months, fill_value=0.0)
            gr = pd.Series(dirn * x[ok], index=g.index[ok].to_period("M")).groupby(level=0).sum().reindex(months, fill_value=0.0)
            mats.append(mo.to_numpy() / 10.0); ids.append(key)          # R = 10 pips
            ylist[key] = (pd.Series(net[ok], index=g.index[ok].year).groupby(level=0).mean(), g.cost.values[0],
                          pd.Series(dirn * x[ok], index=g.index[ok].year).groupby(level=0).mean())
            if key == SELKEY_TM:
                sel_tr = pd.DataFrame(dict(pair=s, entry_time=g.index[ok], exit_time=g.index[ok] + pd.Timedelta(minutes=59),
                                           side=int(dirn), r_net=net[ok] / 10.0, r_gross=dirn * x[ok] / 10.0,
                                           cost_spread_r=g.cost.values[ok] / 10.0))
        P(f"pair {s} done")
    # reproduction check vs stored cells
    R_ = pd.DataFrame(chk).T
    J = A.set_index("key").join(R_, rsuffix="_mine", how="inner")
    dif = {c: float(np.nanmax(np.abs(J[c].astype(float) - J[c + "_mine"].astype(float)))) for c in ["n_disc", "n_chk", "gross_chk", "net_chk", "t_chk", "dir"]}
    P(f"REPRO part A: {len(J)} of {len(A)} stored cells matched; max |diff| {dif}")
    M = np.vstack(mats).T
    np.savez_compressed(HERE / "out/partA_monthly.npz", M=M, ids=np.array(ids))
    n_trials = 4224 + 3 * 4224 + 144        # prereg cells + 3 matched-noise draws (timemap.py NNOISE) + passive fade cells
    srs = np.array([B.sharpe(M[:, j], 1) for j in range(M.shape[1])])
    sv = float(np.nanvar(srs, ddof=1))
    for j, key in enumerate(ids):
        mo = M[:, j]; c = chk[key]
        rows.append(dict(variant_id=key, source="existing", what_changed="timemap part A cell (pair, server hour, weekday), direction from 2007-16",
                         n_trades=c["n_disc"] + c["n_chk"], net_chk_pips=c["net_chk"], gross_chk_pips=c["gross_chk"], t_chk=c["t_chk"],
                         sum_R=float(mo.sum()), sharpe_ann_monthly=B.sharpe(mo, 12), nw_t_monthly=B.newey_west_t(mo, 3)[0],
                         max_dd_R=B.max_drawdown(np.cumsum(mo)), psr_vs0_monthly=B.probabilistic_sharpe(mo),
                         dsr=B.deflated_sharpe(mo, n_trials, sv)[0], dsr_n_trials=n_trials))
    # cost-multiplier variants (new): every cell at k x cost
    V = pd.DataFrame(rows)
    write_variants("timemap", V)
    pbo = B.pbo_cscv(M, n_splits=16)
    P(f"PBO part A 2280 cells (monthly, R=10 pips): {pbo['pbo']:.3f}")
    extra = {"family": "pre-registered time map, part A: pair x server hour x weekday, one H1 bar open->close",
             "selected": f"{SELKEY_TM} (best 2017-25 check t in timemap.out)", "unit": "R = 10 pips (source reports pips)",
             "costs": "spread + commission per pair-hour taken from stored timemap_cells.csv (originally from 2026 IC spread table)",
             "status": "pre-registered test FAILED (0 survivors of 4,224, PROTOCOL_REPORT.md); this battery is EXPLORATORY",
             "dsr_trials": f"{n_trials} = 4,224 prereg cells + 3x4,224 matched-noise draws + 144 passive-fade cells",
             "repro_max_abs_diff": dif, "pbo_partA": pbo["pbo"]}
    m = B.run_battery(sel_tr, risk_pct=0.01, start="2007-01-01", end="2025-12-31 23:59", n_trials=n_trials,
                      n_trials_source="PREREGISTERED_timemap.md NCELLS + noise draws + passive fade", trial_sharpes=srs,
                      grid_matrix=M, label=f"timemap {SELKEY_TM}")
    G = sel_tr.copy(); G["r_net"] = G["r_gross"]; G["cost_spread_r"] = 0
    mg = B.run_battery(G, risk_pct=0.01, start="2007-01-01", end="2025-12-31 23:59", label="GROSS")
    write_edge("timemap", m, sel_tr, extra=extra, gross_metrics=mg, header="# timemap: time & neighbours map, part A best cell")
    P("battery", m["sharpe_ann_monthly"], m.get("dsr"), m.get("pbo"), m["max_dd_R"])
    # 3D: hour x weekday x mean net (pooled over pairs) ; cost x hour ; year x hour
    hrs = list(range(24)); wds = list(range(5))
    Z1 = np.full((5, 24), np.nan)
    for h in hrs:
        for w in wds:
            v = [chk[k]["net_chk"] for k in chk if int(k.split(" ")[1][1:]) == h and int(k.split(" ")[2][2:]) == w]
            if v: Z1[w, h] = np.mean(v)
    surface("timemap", "hour_x_weekday_netchk", hrs, wds, Z1, "server hour", "weekday (0=Mon)", "mean net pips/trade 2017-25",
            title=f"No hour-weekday cell pays after cost on average: {np.mean(Z1>0)*100:.0f}% of 120 pooled cells > 0",
            subtitle="part A, 19 pairs pooled, direction fixed on 2007-16", mark=(10, 1))
    Z2 = np.full((24, len(COSTK)), np.nan)
    for i, k in enumerate(COSTK):
        for h in hrs:
            v = [chk[q]["gross_chk"] - k * cost24.loc[q.split(" ")[0]][h] for q in chk if int(q.split(" ")[1][1:]) == h]
            Z2[h, i] = np.mean(v)
    surface("timemap", "cost_x_hour_netchk", COSTK, hrs, Z2, "cost multiplier", "server hour", "mean net pips/trade 2017-25",
            title=f"Gross 2017-25 edge averages {np.mean(Z2[:,0]):+.2f} pips vs ~{cost24.median():.2f} pips cost: zero plane crossed before 1x",
            subtitle="pooled over pairs and weekdays; zero plane drawn", mark=(1, 10), x_is_cat=True)
    yrs = list(range(2007, 2026))
    Z3 = np.full((len(yrs), 24), np.nan)
    for h in hrs:
        ks = [q for q in ylist if int(q.split(" ")[1][1:]) == h]
        tab = pd.concat([ylist[q][0] for q in ks], axis=1).mean(axis=1)
        Z3[:, h] = tab.reindex(yrs).values
    surface("timemap", "year_x_hour_net", hrs, yrs, Z3, "server hour", "year", "mean net pips/trade",
            title=f"Negative in {np.mean(Z3<0)*100:.0f}% of year x hour cells; no hour positive every year",
            subtitle="part A pooled over pairs/weekdays, direction fixed on 2007-16 (2007-16 in-sample)", mark=(10, 2025))
    P("timemap done")


SELKEY_TM = "EURCAD h10 wd1"


def passive():
    HERE = FE / "reruns/passive_fade"; (HERE / "out").mkdir(parents=True, exist_ok=True)
    C = pd.read_csv(PROT / "passive_fade_cells.csv")
    real = C[~C.twin].copy(); tw = C[C.twin].set_index(["sig", "h", "entry", "exit", "filt"])
    real["twin_net_1725"] = [tw.loc[(r.sig, r.h, r.entry, r.exit, r.filt)].net_1725 for r in real.itertuples()]
    real["variant_id"] = real.sig + "_h" + real.h.astype(str) + "_" + real.entry + "_" + real.exit + "_" + real.filt
    real["source"] = "existing"; real["what_changed"] = "passive_fade.py cell (stored passive_fade_cells.csv)"
    real["real_minus_twin_1725"] = real.net_1725 - real.twin_net_1725
    write_variants("passive_fade", real)
    best = real.sort_values("t_1725", ascending=False).iloc[0]
    m = {"label": "passive_fade (grid-level only)", "n_cells": int(len(real)), "cells_net_1725_positive": int((real.net_1725 > 0).sum()),
         "best_cell": best.variant_id, "best_cell_net_1725_pips": float(best.net_1725), "best_cell_t_1725": float(best.t_1725),
         "median_net_1725_pips": float(real.net_1725.median()), "median_real_minus_twin_pips": float(real.real_minus_twin_1725.median()),
         "notes": ["Trade-level battery NOT computed: passive_fade.py charges commission from data/h1f_*.npz (sealed 2026 files), "
                   "and its cells store only period means/t. Numbers copied from protocol_2026-11-08/passive_fade_cells.csv.",
                   "DSR/PBO not computable without per-period returns; Sharpe/Max DD n/a."]}
    write_edge("passive_fade", m, extra={"source": "protocol_2026-11-08/passive_fade_cells.csv, passive_fade.out",
                                         "verdict as stated": "144 cells, 0 positive; 'Unsupported that passive entry rescues the minute fade' (RUNS.md #51)"})
    d = FE / "models3d/passive_fade"; d.mkdir(parents=True, exist_ok=True)
    sigs = sorted(real.sig.unique()); hs = sorted(real.h.unique())
    for (en, ex, fl), g in real.groupby(["entry", "exit", "filt"]):
        Z = np.full((len(hs), len(sigs)), np.nan)
        for r in g.itertuples():
            Z[hs.index(r.h), sigs.index(r.sig)] = r.net_1725
        surface("passive_fade", f"signal_x_horizon_net1725_{en}_{ex}_{fl}", sigs, hs, Z, "signal", "horizon (min)", "net pips/trade 2017-25",
                title=f"Every cell below zero: best {np.nanmax(Z):+.2f} pips ({en} entry, {ex} exit, {fl})",
                subtitle="stored cells; zero plane drawn", x_is_cat=True, y_is_cat=True)
    (d / "NOTE.md").write_text("Passive fade: surfaces built from the stored cell table only (signal x horizon x net, one per entry/exit/filter).\n"
                               "No cost-multiplier or year surface: cells store only period means, and a re-run would need the sealed\n"
                               "data/h1f_* commission field. Cost axis: every cell is already negative at 1x; gross is not stored.\n")
    print("passive done", m)


def atlas():
    HERE = FE / "reruns/atlas_m1"; (HERE / "out").mkdir(parents=True, exist_ok=True)
    A = pd.read_csv(ALGO / "atlas/atlas_keys.csv")
    A["variant_id"] = A.key; A["source"] = "existing"; A["what_changed"] = "atlas.py pattern (stored atlas_keys.csv)"
    A["all_net_mean_pips"] = (A.disc_net * A.disc_n + A.val_net * A.val_n + A.test_net * A.test_n) / (A.disc_n + A.val_n + A.test_n)
    write_variants("atlas_m1", A)
    best = A.sort_values("disc_t", ascending=False).iloc[0]
    m = {"label": "atlas_m1 (grid-level only)", "n_tests": int(len(A)), "discovery_pass": int(((A.disc_net > 0) & (A.disc_t >= 3) & (A.disc_n >= 200)).sum()),
         "share_gross_gt_cost_test": float((A.test_gross > A.test_cost).mean()),
         "best_disc_key": best.key, "best_disc_t": float(best.disc_t), "best_val_net_pips": float(best.val_net), "best_test_net_pips": float(best.test_net),
         "median_test_net_pips": float(A.test_net.median()), "median_test_cost_pips": float(A.test_cost.median()),
         "notes": ["Trade-level battery NOT computed: atlas.py keeps per-day pooled P&L only in memory (DAY array, not saved) and reads the "
                   "MT5 tick-spec file; numbers copied from atlas/atlas_keys.csv (4,392 tests; RUNS.md #21 'discovery pass 4 validation pass 0').",
                   "DSR/PBO need per-period returns: not available."]}
    write_edge("atlas_m1", m, extra={"source": "algo-scan/atlas/atlas_keys.csv, atlas.out"})
    mv = A[A.fam == "MOVE"].copy()
    p = mv.key.str.split(" ", expand=True); mv["L"] = p[1].astype(int); mv["k"] = p[2].astype(int); mv["sess"] = p[3]
    mv["h"] = p[4].astype(int); mv["dir"] = p[5]
    Ls, Hs = sorted(mv.L.unique()), sorted(mv.h.unique())
    for dr in ("fade", "follow"):
        Z = np.full((len(Hs), len(Ls)), np.nan)
        for (L, h), g in mv[(mv.dir == dr) & (mv.sess == "all")].groupby(["L", "h"]):
            Z[Hs.index(h), Ls.index(L)] = g.test_net.max()
        surface("atlas_m1", f"move_lookback_x_horizon_testnet_{dr}", Ls, Hs, Z, "move lookback (min)", "horizon (min)",
                "best net pips 2023-25 (over k)", title=f"MOVE {dr}: best test-period net {np.nanmax(Z):+.2f} pips; most cells below zero",
                subtitle="stored atlas_keys.csv, session all", x_is_cat=True, y_is_cat=True)
    sel = mv[(mv.L == 240) & (mv.k == 4) & (mv.sess == "all") & (mv.dir == "fade")].sort_values("h")
    Z = np.array([[r.test_gross - k * r.test_cost for k in COSTK] for r in sel.itertuples()])
    surface("atlas_m1", "cost_x_horizon_move240k4fade", COSTK, list(sel.h), Z, "cost multiplier", "horizon (min)", "net pips 2023-25",
            title="MOVE 240/4 fade, 2023-25: net > 0 only at 0-0.5x cost on 5-15 min horizons; every cell < 0 at 1x",
            subtitle="net = test gross - k x test cost; zero plane drawn", x_is_cat=True, y_is_cat=True)
    per = ["disc 2011-18", "val 2019-22", "test 2023-25"]
    Z = np.array([[g.disc_net.max() for _, g in mv[mv.dir == "fade"].groupby("h")],
                  [g.val_net.max() for _, g in mv[mv.dir == "fade"].groupby("h")],
                  [g.test_net.max() for _, g in mv[mv.dir == "fade"].groupby("h")]])
    surface("atlas_m1", "period_x_horizon_best_move_fade", sorted(mv.h.unique()), per, Z, "horizon (min)", "period", "best net pips",
            title="Best-of-grid net is unstable across splits; test-period best near zero at 60-240 min (per split, best over k/session)", x_is_cat=True, y_is_cat=True)
    se = A[A.fam == "SEASON"].copy(); p = se.key.str.split(" ", expand=True)
    se["slot"] = p[1].astype(int); se["h"] = p[2].astype(int); se["dir"] = p[3]
    slots, hs = sorted(se.slot.unique()), sorted(se.h.unique())
    Z = np.full((len(hs), len(slots)), np.nan)
    for (sl, h), g in se[se.dir == "fade"].groupby(["slot", "h"]):
        Z[hs.index(h), slots.index(sl)] = g.test_net.mean()
    surface("atlas_m1", "season_slot_x_horizon_testnet_fade", [s / 60 for s in slots], hs, Z, "slot (server hour)", "horizon (min)",
            "mean net pips 2023-25 (5 pairs)", title=f"SEASON fade: {np.mean(Z>0)*100:.0f}% of slot x horizon cells > 0 after cost",
            y_is_cat=True)
    print("atlas done", m)





def snr():
    import ast
    HERE = FE / "reruns/snr_levels"; (HERE / "out").mkdir(parents=True, exist_ok=True)
    S = pd.read_csv(ALGO / "results/snr_scan.csv")
    c = S.cfg.apply(ast.literal_eval)
    for i, nm in enumerate(["strength", "tol", "conf", "buf", "rr", "hold"]):
        S[f"p_{nm}"] = [x[i] for x in c]
    S.insert(0, "variant_id", "snr_" + S.cfg.str.replace(" ", "")); S.insert(1, "source", "existing")
    S.insert(2, "what_changed", "snr.py D1 support/resistance grid (stored results/snr_scan.csv)")
    write_variants("snr_levels", S)
    best = S.sort_values("fit_t", ascending=False).iloc[0]
    m = {"label": "snr_levels (grid-level only)", "n_configs": int(len(S)), "best_fit_t": float(best.fit_t), "best_cfg": best.cfg,
         "best_val_t": float(best.val_t), "best_test_t": float(best.test_t), "cfgs_test_mean_positive_pct": float((S.test_mean > 0).mean() * 100),
         "notes": ["Grid-level only, numbers copied from results/snr_scan.csv (ATR units, pre swap-fix run of 11-05).",
                   "Ledger RUNS.md #14: best fit t 1.00, test t -1.15. No per-period returns stored -> no Sharpe/DSR/PBO."]}
    write_edge("snr_levels", m, extra={"source": "algo-scan/results/snr_scan.csv", "verdict": "'Do not replace the weekly MR with a Malaysian SNR engine' (SNR_STRATEGY.md)"})
    RR, HO = sorted(S.p_rr.unique()), sorted(S.p_hold.unique())
    Z = np.full((len(HO), len(RR)), np.nan)
    for (rr, ho), g in S.groupby(["p_rr", "p_hold"]):
        Z[HO.index(ho), RR.index(rr)] = g.test_mean.median()
    surface("snr_levels", "rr_x_hold_test_mean", RR, HO, Z, "reward:risk", "max hold (days)", "median test 2021-25 mean (ATR units)",
            title=f"SNR levels: median test mean > 0 on {np.mean(Z>0)*100:.0f}% of rr x hold cells", x_is_cat=True, y_is_cat=True)
    ST, BU = sorted(S.p_strength.unique()), sorted(S.p_buf.unique())
    Z = np.full((len(BU), len(ST)), np.nan)
    for (st, bu), g in S.groupby(["p_strength", "p_buf"]):
        Z[BU.index(bu), ST.index(st)] = g.fit_t.max()
    surface("snr_levels", "strength_x_buffer_best_fit_t", ST, BU, Z, "level strength (touches)", "stop buffer (ATR)", "best fit t",
            title=f"Best fit t only {np.nanmax(Z):.2f} anywhere on the grid (never near a multiple-testing bar)", x_is_cat=True, y_is_cat=True, zero_plane=True)
    (FE / "models3d/snr_levels/NOTE.md").write_text("Grid-level surfaces from stored results/snr_scan.csv. No cost or year surface: the scan stored only split means "
                                                   "in ATR units (pre swap-fix); re-running snr.py was skipped as low value (ledger verdict: best fit t 1.00).\n")
    print("snr done", m)





def atlas_day():
    """Uses the re-run's per-day pooled net pips per key (out/atlas_day.npz, patched atlas.py copy)."""
    HERE = FE / "reruns/atlas_m1"
    z = np.load(HERE / "out/atlas_day.npz"); DAY = z["DAY"].astype(float); keys = list(z["keys"])
    old = pd.read_csv(ALGO / "atlas/atlas_keys.csv").set_index("key")
    new = pd.read_csv(HERE / "out/atlas_keys.csv").set_index("key")
    j = new.join(old, rsuffix="_old", how="inner")
    dif = {c: float(np.nanmax(np.abs(j[c] - j[c + "_old"]))) for c in ["disc_n", "disc_net", "disc_t", "val_net", "test_net", "test_t"]}
    days = pd.date_range("2011-01-01", periods=DAY.shape[1], freq="D")
    mon = days.to_period("M")
    M = pd.DataFrame(DAY.T, index=mon).groupby(level=0).sum().to_numpy() / 10.0     # R = 10 pips, months x keys
    yrs = days.year
    n_trials = len(keys)
    srs = np.array([B.sharpe(M[:, i], 1) for i in range(M.shape[1])]); sv = float(np.nanvar(srs, ddof=1))
    pbo = B.pbo_cscv(M, n_splits=16)
    V = pd.read_csv(FE / "metrics/atlas_m1/variants.csv")
    kix = {k: i for i, k in enumerate(keys)}
    V["sharpe_ann_monthly"] = [B.sharpe(M[:, kix[k]], 12) if k in kix else np.nan for k in V.key]
    V["dsr"] = [B.deflated_sharpe(M[:, kix[k]], n_trials, sv)[0] if k in kix else np.nan for k in V.key]
    V["dsr_n_trials"] = n_trials
    V["sum_R_2011_2025"] = [float(M[:, kix[k]].sum()) if k in kix else np.nan for k in V.key]
    write_variants("atlas_m1", V)
    best = new.sort_values("disc_t", ascending=False).index[0]
    mo = pd.Series(M[:, kix[best]], index=pd.period_range("2011-01", periods=M.shape[0], freq="M"))
    m = B.run_battery(periods=mo, periods_unit="R", risk_pct=0.01, n_trials=n_trials, n_trials_source="atlas.py 4,392 tests (atlas.out)",
                      trial_sharpes=srs, grid_matrix=M, label=f"atlas best discovery key: {best} (period-level, R = 10 pips)")
    extra = {"source": "re-run reruns/atlas_m1/atlas.py (copy + DAY dump), out/atlas.out, out/atlas_keys.csv",
             "repro_vs_stored_atlas_keys_max_abs_diff": dif, "pbo_all_keys": pbo["pbo"], "status": "EXPLORATORY; plan fixed in atlas/PLAN.md",
             "unit": "monthly sum of pooled net pips / 10 (R = 10 pips)", "selected": f"{best} (highest discovery t)"}
    write_edge("atlas_m1", m, extra=extra, header="# atlas_m1: M1 pattern atlas, best discovery pattern (period-level)")
    print("atlas_day", dif, "PBO", pbo["pbo"], "Sharpe", m["sharpe_ann_monthly"], "DSR", m.get("dsr"))
    mvk = [k for k in keys if k.startswith("MOVE 240 4 all ") and k.endswith(" fade")]
    hs = sorted(int(k.split(" ")[4]) for k in mvk)
    YY = sorted(set(yrs))
    Z = np.full((len(YY), len(hs)), np.nan)
    for k in mvk:
        h = int(k.split(" ")[4]); s = pd.Series(DAY[kix[k]], index=yrs).groupby(level=0).sum()
        Z[:, hs.index(h)] = s.reindex(YY).values
    surface("atlas_m1", "year_x_horizon_move240k4fade_netpips", hs, YY, Z, "horizon (min)", "year", "net pips in year (5 pairs pooled)",
            title=f"MOVE 240/4 fade: {np.mean(Z>0)*100:.0f}% of year x horizon cells positive after cost", x_is_cat=True)


if __name__ == "__main__":
    {"timemap": timemap, "passive": passive, "atlas": atlas, "atlas_day": atlas_day, "snr": snr}[sys.argv[1]]()
