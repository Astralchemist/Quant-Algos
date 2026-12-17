"""Weekly ATR-z MR (3 pairs GBPCAD/EURCAD/AUDCAD): battery, variants, 3D models.  Fork B, 2026-11-12.

EXPLORATORY (seen data): every year 2011-2025 of these pairs has been seen. 2026 bars (data/h1f_*) are
SEALED and never loaded, so the window is 2011-01-01 .. 2025-12-31 (ledger used 2011-2026-10).
usage: python run_wmr.py [base|holdout16]
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path("~/failed-edges/reruns/weekly_mr_base")
sys.path.insert(0, str(HERE))
sys.path.insert(0, "~/failed-edges/metrics")
sys.path.insert(0, "~/failed-edges/models3d")
import wmr_lib as W  # noqa: E402
import scan  # noqa: E402
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

RISK = 0.002          # stated risk in final_eval.py / SMALL_ACCOUNT "Balanced 0.2%"
COSTK = [0, 0.5, 1, 1.5, 2, 3]
LGRID = [24, 48, 72, 96, 120, 144, 168, 192, 240, 336, 504, 720]
ZGRID = [1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5]
SEL = dict(L=168, zth=2.5, exit_z=0.1, sl=3.5, hold=36)
LEDGER_TRIALS = {"11-05 scan configs (REPORT.md count table sum, RUNS.md inconsistency #1)": 60062,
                 "exit study variants (RUNS.md #16)": 450,
                 "environment conditions (~170, RUNS.md #17 / ENVIRONMENT.md)": 170,
                 "final_eval scenarios (results/final_eval_fixed.txt)": 12,
                 "gate_compare gates x costs (AGENT_NOTES_CLAUDE.md s.7)": 8}


def cost_kw(k):
    """Cost multiplier k: spread, commission, slippage (0.15 pip/side) and swap (signed) all x k."""
    return dict(cost_mult=k, slip=0.15 * k, swap_scale=k)


def run_book(D, pairs, start, end, **kw):
    kw = dict(kw)
    ss = kw.pop("swap_scale", None)
    if ss is not None and ss != 1:
        # signed swap scaling (credit and debit both x k): temporarily scale the pair swaps
        saved = {s: (D[s]["swap_lv"], D[s]["swap_sv"]) for s in pairs}
        for s in pairs:
            D[s]["swap_lv"] *= ss; D[s]["swap_sv"] *= ss
        try:
            T = W.book(D, pairs, start=start, end=end, **kw)
        finally:
            for s in pairs:
                D[s]["swap_lv"], D[s]["swap_sv"] = saved[s]
        return T
    return W.book(D, pairs, start=start, end=end, **kw)


def vol_target(T, med):
    """Vol-targeted sizing: weight = clip(median ATR/price / ATR/price at entry, 0.5, 2)."""
    w = np.clip(med / T["atrp_entry"].to_numpy(), 0.5, 2.0)
    T = T.copy()
    for c in ["r_net", "r_gross", "cost_spread_r", "cost_comm_r", "cost_slip_r", "cost_swap_r", "mae_r", "mfe_r"]:
        T[c] = T[c] * w
    return T


def light_row(T, mstart, mend):
    """Key battery columns for one variant (full battery minus slow parts), plus the monthly R vector."""
    mo = W.monthly_R(T, mstart, mend, "r_net")
    r = T.r_net.to_numpy()
    g = T.r_gross.to_numpy()
    m = mo.to_numpy() * RISK
    cum = np.cumsum(r)
    yr = mo.groupby(mo.index.year).sum()
    t, lag = B.newey_west_t(mo.to_numpy(), 3)
    half = len(r) // 2
    row = dict(n_trades=len(r), expectancy_R=B.expectancy(r), gross_expectancy_R=B.expectancy(g),
               win_rate_pct=B.win_rate(r) * 100, profit_factor=B.profit_factor(r), sum_R=float(r.sum()),
               sharpe_ann_monthly=B.sharpe(m, 12), sortino_ann_monthly=B.sortino(m, 12),
               max_dd_R=B.max_drawdown(cum) if len(r) else np.nan, nw_t_monthly=t,
               psr_vs0_monthly=B.probabilistic_sharpe(m), pct_positive_years=B.pct_positive(yr.to_numpy()) * 100,
               first_half_mean_R=B.expectancy(r[:half]), second_half_mean_R=B.expectancy(r[half:]),
               breakeven_cost_multiplier=B.breakeven_cost_multiplier(g.mean(), (g - r).mean()) if len(r) else np.nan,
               sr_monthly_nonann=B.sharpe(m, 1))
    return row, mo


def main_base():
    t0 = time.time()
    START, END = "2011-01-01", "2026-01-01"
    global MSTART, MEND
    MSTART, MEND = "2011-01", "2025-12"
    D = {s: W.load_pair(s, rolls_L=(168,)) for s in W.PAIRS3}
    log = open(HERE / "out" / "run_wmr_base.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))

    # --- 1. validate the generic simulator against scan.simulate_z on the selected rule
    for s in W.PAIRS3:
        d = D[s]
        scan.prep_rolls(d)
        idx, side = scan.make_candidates("mrz", (168, 2.5, 0.1, 3.5, 36), d)
        z = np.asarray(d["zc"][168])
        ei, xi, ret, _ = scan.simulate_z(idx, side, z, d["o"], d["h"], d["l"], d["c"], d["spread"],
                                         d["commv"] + 0.3, d["swap_lv"], d["swap_sv"], d["dow"], d["atr"],
                                         0.1, 3.5, 36, d["pipv"], d["date"])
        T = W.run(d, start="2000-01-01", end="2100-01-01")
        same = len(T) == len(ei) and np.array_equal(T.ei.to_numpy(), ei)
        P(f"validate {s}: orig n={len(ei)} mean R={np.mean(ret/3.5):+.5f}  gsim n={len(T)} mean R={T.r_net.mean():+.5f} "
          f"same entries={same} max|dR|={np.max(np.abs(T.r_net.to_numpy()-ret/3.5)) if same else float('nan'):.2e}")

    # --- 2. selected config, base costs
    T = run_book(D, W.PAIRS3, START, END, **SEL)
    T.drop(columns=["ei", "xi"]).to_csv(HERE / "out" / "selected_trades.csv", index=False)
    P(f"selected 2011-2025: n={len(T)} mean R={T.r_net.mean():+.4f} (ledger pre-2026 subset of results/true_r_trades.csv: n=2297, +0.0620; "
      f"ledger headline 2011-2026-10: n=2419 +0.067)")
    null = run_book(D, W.PAIRS3, START, END, random_dir_seed=777, **SEL)
    # timing null: 200 circular shifts of the signal bars
    rng = np.random.default_rng(2026)
    shifts = rng.integers(500, 80000, 200)
    null_means = []
    for sh in shifts:
        Tn = run_book(D, W.PAIRS3, START, END, shift_bars=int(sh), **SEL)
        null_means.append(Tn.r_net.mean())
    null_means = np.array(null_means)
    np.save(HERE / "out" / "timing_null_means.npy", null_means)
    P(f"timing null (200 circular shifts): median {np.median(null_means):+.4f} p95 {np.quantile(null_means, .95):+.4f}")

    # --- 3. variants
    rows, mats, ids = [], [], []

    def add(vid, src, desc, T_, **params):
        row, mo = light_row(T_, MSTART, MEND)
        row.update(variant_id=vid, source=src, what_changed=desc, **{f"p_{k}": v for k, v in params.items()})
        rows.append(row); mats.append(mo.to_numpy()); ids.append(vid)
        return row

    # existing: scan.py mrz (240) and mrz2 (1080) grids, corrected R / swap, base costs
    for fam in ("mrz", "mrz2"):
        for cfg in scan.cfg_list(fam):
            L, zth, ez, stop, hold = cfg
            for s in W.PAIRS3:
                W.add_L(D[s], L)
            Tv = run_book(D, W.PAIRS3, START, END, L=L, zth=zth, exit_z=ez, sl=stop, hold=hold)
            add(f"{fam}_{L}_{zth}_{ez}_{stop}_{hold}", "existing", f"scan.py {fam} grid cfg {cfg}", Tv,
                L=L, zth=zth, exit_z=ez, sl=stop, hold=hold)
    P("mrz+mrz2 done", len(rows), f"{time.time()-t0:.0f}s")
    n_grid = len(rows)
    # existing: cost multipliers / ledger stress
    for k in COSTK:
        add(f"cost_x{k}", "existing" if k in (1, 2, 3) else "new", f"all costs x{k} (signed swap x{k})",
            run_book(D, W.PAIRS3, START, END, **SEL, **cost_kw(k)), cost=k)
    add("stress_ledger", "existing", "ledger stress: spread/comm x2, slip 0.5, swap costs x2 credits removed",
        run_book(D, W.PAIRS3, START, END, **SEL, cost_mult=2, slip=0.5, swap_mult=2), cost="stress")
    # existing: gate_compare gates x (base, stress)
    def gate_kw(name):
        return {"none": {}, "atrp>=0.12%": dict(atrp_lo=0.0012)}[name]
    for gname in ["none", "atrp>=0.12%"]:
        for lab, ck in [("base", {}), ("stress", dict(cost_mult=2, slip=0.5, swap_mult=2))]:
            add(f"gate_{gname}_{lab}", "existing", f"gate_compare.py gate {gname}, {lab} costs",
                run_book(D, W.PAIRS3, START, END, **SEL, **gate_kw(gname), **ck), gate=gname, cost=lab)
    # existing: 450 exit variants (exit_study.py grid; re-implemented in gsim with the fixed swap sign)
    for exit_z in [0.1, 0.25, 0.5]:
        for hold in [18, 24, 36, 48, 72]:
            for part, be, trail, tp in itertools.product([0.0, 1.0], [0.0, 1.0], [0.0, 1.5, 2.5], [0.0, 2.0, 3.0]):
                add(f"exit_{exit_z}_{hold}_{part}_{be}_{trail}_{tp}", "existing", "exit_study.py grid",
                    run_book(D, W.PAIRS3, START, END, **{**SEL, "exit_z": exit_z, "hold": hold},
                             part_r=part, be_r=be, trail_r=trail, tp_r=tp),
                    exit_z=exit_z, hold=hold, part_r=part, be_r=be, trail_r=trail, tp_r=tp)
    P("existing variants done", len(rows), f"{time.time()-t0:.0f}s")
    n_existing = len(rows)

    # new: structured grids for 3D
    S1 = np.full((len(ZGRID), len(LGRID)), np.nan)        # Sharpe, L x zth
    YR = {}                                              # year x L at zth 2.5
    for iL, L in enumerate(LGRID):
        for s in W.PAIRS3:
            W.add_L(D[s], L)
        for iz, z in enumerate(ZGRID):
            Tv = run_book(D, W.PAIRS3, START, END, **{**SEL, "L": L, "zth": z})
            r = add(f"gridLZ_{L}_{z}", "new", "lookback x entry-z grid at selected exits", Tv, L=L, zth=z)
            S1[iz, iL] = r["sharpe_ann_monthly"]
            if z == 2.5:
                YR[L] = Tv.groupby(Tv.exit_time.dt.year).r_net.sum()
    CS = np.full((len(ZGRID), len(COSTK)), np.nan)         # cost x zth mean R
    for iz, z in enumerate(ZGRID):
        for ik, k in enumerate(COSTK):
            Tv = run_book(D, W.PAIRS3, START, END, **{**SEL, "zth": z}, **cost_kw(k))
            r = add(f"gridCZ_{k}_{z}", "new", "cost multiplier x entry-z", Tv, zth=z, cost=k)
            CS[iz, ik] = r["expectancy_R"]
    SLG, HG = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0], [12, 24, 36, 48, 72, 120, 168]
    SH = np.full((len(HG), len(SLG)), np.nan)
    for i, sl in enumerate(SLG):
        for j, hd in enumerate(HG):
            r = add(f"gridSH_{sl}_{hd}", "new", "stop ATR x max hold grid",
                    run_book(D, W.PAIRS3, START, END, **{**SEL, "sl": sl, "hold": hd}), sl=sl, hold=hd)
            SH[j, i] = r["sharpe_ann_monthly"]
    # new: direction, entry modes, sessions, ATR/price buckets, sizing
    add("follow", "new", "follow (momentum) direction, same z exit", run_book(D, W.PAIRS3, START, END, **SEL, direction=-1), direction=-1)
    for em, ea in [(1, 0.25), (1, 0.5), (1, 1.0), (2, 0.25), (2, 0.5), (2, 1.0)]:
        add(f"entry_{em}_{ea}", "new", ("limit" if em == 1 else "stop") + f" entry at signal close {'-' if em==1 else '+'}{ea} ATR, 6 bars",
            run_book(D, W.PAIRS3, START, END, **SEL, entry_mode=em, ent_atr=ea, ent_wait=6), entry_mode=em, ent_atr=ea)
    for nm, sess in [("asia_0_8", (0, 8)), ("london_8_16", (8, 16)), ("ny_14_22", (14, 22)), ("late_20_2", (20, 2))]:
        add(f"session_{nm}", "new", f"entries only server hours {sess}", run_book(D, W.PAIRS3, START, END, **SEL, session=sess), session=nm)
    for lo, hi in [(0, 0.0008), (0.0008, 0.0012), (0.0012, 0.0016), (0.0016, 1.0)]:
        add(f"atrp_{lo}_{hi}", "new", f"ATR/price bucket [{lo},{hi})", run_book(D, W.PAIRS3, START, END, **SEL, atrp_lo=lo, atrp_hi=hi), atrp_lo=lo, atrp_hi=hi)
    med = float(np.median(T.atrp_entry))
    add("voltarget", "new", "vol-targeted size: clip(median ATR%/ATR% at entry, 0.5, 2)", vol_target(T, med), sizing="voltarget")
    for s in W.PAIRS3:
        add(f"pair_{s}", "new", f"single pair {s}", run_book(D, [s], START, END, **SEL), pair=s)
    # new: Latin-hypercube sample of the extended space
    space = dict(L=LGRID, zth=ZGRID, exit_z=[-0.5, 0.0, 0.1, 0.25, 0.5, 1.0], sl=SLG, hold=HG, direction=[1, -1],
                 entry=[(0, 0.0), (1, 0.25), (1, 0.5), (2, 0.25), (2, 0.5)], tp_r=[0, 0.5, 1, 2, 3], trail_r=[0, 1, 1.5, 2.5],
                 be_r=[0, 0.5, 1], part_r=[0, 1], session=[None, (0, 8), (8, 16), (14, 22)],
                 atr=[(0, 1), (0, 0.0008), (0.0008, 0.0012), (0.0012, 1)], cost=COSTK)
    full = int(np.prod([len(v) for v in space.values()]))
    NS = 1500
    rng = np.random.default_rng(7)
    cols = {k: (rng.permutation(NS) * len(v) // NS) for k, v in space.items()}     # LHS on level indices
    for i in range(NS):
        p = {k: space[k][cols[k][i]] for k in space}
        for s in W.PAIRS3:
            W.add_L(D[s], p["L"])
        kw = dict(L=p["L"], zth=p["zth"], exit_z=p["exit_z"], sl=p["sl"], hold=p["hold"], direction=p["direction"],
                  entry_mode=p["entry"][0], ent_atr=p["entry"][1], ent_wait=6, tp_r=p["tp_r"], trail_r=p["trail_r"],
                  be_r=p["be_r"], part_r=p["part_r"], session=p["session"], atrp_lo=p["atr"][0], atrp_hi=p["atr"][1])
        Tv = run_book(D, W.PAIRS3, START, END, **kw, **cost_kw(p["cost"]))
        if len(Tv) < 30:
            continue
        add(f"lhs_{i}", "new", "LHS sample of extended space", Tv, **{k: str(v) for k, v in p.items()})
        if i % 250 == 0:
            P("lhs", i, f"{time.time()-t0:.0f}s")
    P(f"LHS: {NS} sampled of full space {full:,}")

    # --- 4. DSR trials, PBO
    V = pd.DataFrame(rows)
    n_new = int((V.source == "new").sum()); n_ex = int((V.source == "existing").sum())
    n_trials = sum(LEDGER_TRIALS.values()) + len(V)
    srs = V.sr_monthly_nonann.dropna().to_numpy()
    M = np.vstack(mats).T          # months x variants
    np.savez_compressed(HERE / "out" / "variant_monthly.npz", M=M, ids=np.array(ids))
    pbo_grid = B.pbo_cscv(M[:, :n_grid], n_splits=16)
    pbo_all = B.pbo_cscv(M, n_splits=16)
    P(f"PBO existing mrz/mrz2 grid ({n_grid} cfgs): {pbo_grid['pbo']:.3f}; all {M.shape[1]} variants: {pbo_all['pbo']:.3f}")
    # per-variant DSR with the common trial count
    sv = float(np.var(srs, ddof=1))
    dsr = []
    for j in range(M.shape[1]):
        dsr.append(B.deflated_sharpe(M[:, j] * RISK, n_trials, sv)[0])
    V["dsr"] = dsr
    V["dsr_n_trials"] = n_trials
    write_variants("weekly_mr_base", V)

    # --- 5. full battery on the selected config
    mo_null = W.monthly_R(null, "2011-01", "2025-12")
    extra = {"family": "weekly ATR-z mean reversion, GBPCAD/EURCAD/AUDCAD, H1, 2011-01..2025-12 (2026 sealed, cut)",
             "rule": "z(168) of close; enter next open when |z|>=2.5 (fade); exit z crosses 0.1, stop 3.5 ATR, max 36 bars",
             "costs": "IC spread table by minute + $7/lot commission + 0.15 pip/side slip + IC swap (MT5 sign)",
             "status": "EXPLORATORY (seen data)",
             "trades_file": "metrics/weekly_mr_base/trades.csv (from reruns/weekly_mr_base/run_wmr.py)",
             "ledger_check": "n=2297 mean +0.0620 R expected (results/true_r_trades.csv entries < 2026)",
             "dsr_trials_breakdown": {**LEDGER_TRIALS, "variants run here (existing re-implemented + new)": len(V)},
             "pbo_existing_grid": pbo_grid["pbo"], "pbo_existing_grid_n": n_grid,
             "timing_null_median_mean_R": float(np.median(null_means)), "timing_null_p95_mean_R": float(np.quantile(null_means, .95)),
             "variants_existing": n_ex, "variants_new": n_new, "lhs_sample": f"{NS} of {full:,}"}
    m = B.run_battery(T, risk_pct=RISK, start=START, end="2025-12-31 23:59", n_trials=n_trials,
                      n_trials_source="ledgers (see provenance) + every variant run in reruns/weekly_mr_base",
                      trial_sharpes=srs, grid_matrix=M, null_trades=null,
                      scrambled_stat=null_means, scrambled_value=T.r_net.mean(),
                      scrambled_name="mean R/trade vs 200 circular timing shifts of the signal",
                      cost_unit_pips=None, label="weekly_mr_base selected (168/2.5/0.1/3.5/36), NET")
    G = T.copy(); G["r_net"] = G["r_gross"]
    for c in ["cost_spread_r", "cost_comm_r", "cost_slip_r", "cost_swap_r"]:
        G[c] = 0.0
    mg = B.run_battery(G, risk_pct=RISK, start=START, end="2025-12-31 23:59", label="GROSS (zero cost, same trades)")
    write_edge("weekly_mr_base", m, T.drop(columns=["ei", "xi"]), extra=extra, gross_metrics=mg,
               header="# weekly_mr_base: weekly ATR-z MR, 3 CAD/AUD pairs (EXPLORATORY, seen data)")
    P("battery net Sharpe", m["sharpe_ann_monthly"], "DSR", m.get("dsr"), "PBO(all)", m.get("pbo"), "maxDD%", m["max_dd_pct"])

    # --- 6. 3D models
    fam = "weekly_mr_base"
    iy, ix = ZGRID.index(2.5), LGRID.index(168)
    surface(fam, "sharpe_lookback_x_entryz", LGRID, ZGRID, S1, "z lookback (h)", "entry |z|", "net Sharpe (ann.)",
            title=describe_surface(S1, (iy, ix), "net Sharpe").split(";")[0] + f": Sharpe > 0 on {np.mean(S1[np.isfinite(S1)]>0)*100:.0f}% of cells, but max {np.nanmax(S1):.2f}",
            subtitle="Weekly MR 3 pairs 2011-2025, base costs, exit z 0.1 / stop 3.5 ATR / 36 h; EXPLORATORY", mark=(168, 2.5), x_is_cat=True)
    surface(fam, "cost_x_entryz_meanR", COSTK, ZGRID, CS, "cost multiplier (x base)", "entry |z|", "net mean R/trade",
            title=f"Edge dies near {np.interp(0, -CS[iy, :], COSTK):.1f}x base cost at the selected z",
            subtitle="zero plane drawn; all costs (spread, commission, slippage, swap) scaled together", mark=(1, 2.5), x_is_cat=True)
    yrs = sorted(set().union(*[set(v.index) for v in YR.values()]))
    YZ = np.array([[YR[L].get(y, np.nan) for L in LGRID] for y in yrs])
    surface(fam, "year_x_lookback_netR", LGRID, yrs, YZ, "z lookback (h)", "year", "net R in year",
            title=f"Losing years at every lookback: {int(np.sum(YZ[:, ix] < 0))}/{len(yrs)} negative years at L=168",
            subtitle="entry |z| 2.5, base costs", mark=(168, 2025), x_is_cat=True, y_is_cat=False)
    j36, i35 = HG.index(36), SLG.index(3.5)
    surface(fam, "sharpe_stop_x_hold", SLG, HG, SH, "stop (ATR)", "max hold (h)", "net Sharpe (ann.)",
            title=describe_surface(SH, (j36, i35), "net Sharpe"), subtitle="L 168, |z| 2.5", mark=(3.5, 36))
    P(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main_base()
