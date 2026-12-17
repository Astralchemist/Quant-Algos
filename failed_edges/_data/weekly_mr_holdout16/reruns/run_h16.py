"""Weekly MR pre-registered 16-pair holdout (holdout_mp/, V1 no gate, V2 ATR/price>=0.12% & |z|<=3.2), 2007-2025.
Battery on V1 and V2 + variants + 3D.  Fork B 2026-11-12.  The pre-registered verdict (FAIL) is the source's;
everything beyond V1/V2 here is EXPLORATORY: the holdout years are spent since 2026-11-06.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "~/failed-edges/reruns/weekly_mr_base")
import run_wmr as RW  # noqa: E402
import wmr_lib as W  # noqa: E402
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

HERE = Path("~/failed-edges/reruns/weekly_mr_holdout16")
RW.RISK = 0.01            # prereg lists 0.25-1% risk (mp_eval.py RISKS); 1% used for % figures
RW.MSTART, RW.MEND = "2007-01", "2025-12"
START, END = "2007-01-01", "2026-01-01"
SEL = RW.SEL
V2G = dict(atrp_lo=0.0012, zmax=3.2)
LEDGER = {"V1": (15169, -0.046), "V2": (12415, -0.029)}


def main():
    t0 = time.time()
    log = open(HERE / "out/run_h16.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))
    D = {s: W.load_pair(s) for s in W.PAIRS16}
    rows, mats, ids = [], [], []

    def add(vid, src, desc, T_, **params):
        row, mo = RW.light_row(T_, RW.MSTART, RW.MEND)
        row.update(variant_id=vid, source=src, what_changed=desc, **{f"p_{k}": v for k, v in params.items()})
        rows.append(row); mats.append(mo.to_numpy()); ids.append(vid)
        return row

    TT = {}
    for v, g in (("V1", {}), ("V2", V2G)):
        T = RW.run_book(D, W.PAIRS16, START, END, **SEL, **g)
        TT[v] = T
        P(f"REPRO {v}: n={len(T)} mean R={T.r_net.mean():+.4f}  ledger mp_holdout.out n={LEDGER[v][0]} mean {LEDGER[v][1]:+.3f}")
        add(v, "existing", f"pre-registered {v} base costs", T, gate=v)
        Ts = RW.run_book(D, W.PAIRS16, START, END, **SEL, **g, cost_mult=2, slip=0.5, swap_mult=2)
        P(f"  {v} stress n={len(Ts)} mean {Ts.r_net.mean():+.4f}")
        add(f"{v}_stress", "existing", f"{v} stress (spread/comm x2, slip 0.5, swap costs x2)", Ts, gate=v, cost="stress")
        Td = RW.run_book(D, W.PAIRS16, START, END, **SEL, **g, spread_key="duka_spread")
        P(f"  {v} Dukascopy raw spread n={len(Td)} mean {Td.r_net.mean():+.4f}")
        add(f"{v}_dukaspread", "existing", f"{v} with Dukascopy raw spread (descriptive in mp_eval.py)", Td, gate=v, cost="duka")
        for k in RW.COSTK:
            add(f"{v}_cost_x{k}", "new", f"{v}, all costs x{k}", RW.run_book(D, W.PAIRS16, START, END, **SEL, **g, **RW.cost_kw(k)), gate=v, cost=k)
        for s in W.PAIRS16:
            add(f"{v}_pair_{s}", "existing", f"{v} per pair (mp_eval per-pair table)", RW.run_book(D, [s], START, END, **SEL, **g), gate=v, pair=s)
    # 19 pairs pooled 2011-2025 (exploratory book in mp_eval.py)
    D3 = {s: W.load_pair(s) for s in W.PAIRS3}
    DA = {**D, **D3}
    T19 = RW.run_book(DA, W.PAIRS16 + W.PAIRS3, "2011-01-01", END, **SEL)
    P(f"REPRO 19-pair exploratory V1 2011-2025: n={len(T19)} mean {T19.r_net.mean():+.4f} (mp_holdout.out: 14366, -0.027)")
    add("V1_19pairs_2011", "existing", "19 pairs pooled 2011-2025 (EXPLORATORY book in mp_eval.py)", T19, gate="V1", pairs=19)
    # new grids
    S1 = np.full((len(RW.ZGRID), len(RW.LGRID)), np.nan); YR = {}
    for iL, L in enumerate(RW.LGRID):
        for s in D:
            W.add_L(D[s], L)
        for iz, z in enumerate(RW.ZGRID):
            Tv = RW.run_book(D, W.PAIRS16, START, END, **{**SEL, "L": L, "zth": z})
            S1[iz, iL] = add(f"gridLZ_{L}_{z}", "new", "lookback x entry-z (V1)", Tv, L=L, zth=z)["sharpe_ann_monthly"]
            if z == 2.5:
                YR[L] = Tv.groupby(Tv.exit_time.dt.year).r_net.sum()
    CS = np.full((len(RW.ZGRID), len(RW.COSTK)), np.nan)
    for iz, z in enumerate(RW.ZGRID):
        for ik, k in enumerate(RW.COSTK):
            CS[iz, ik] = add(f"gridCZ_{k}_{z}", "new", "cost x entry-z (V1)",
                             RW.run_book(D, W.PAIRS16, START, END, **{**SEL, "zth": z}, **RW.cost_kw(k)), zth=z, cost=k)["expectancy_R"]
    add("follow", "new", "follow direction (V1)", RW.run_book(D, W.PAIRS16, START, END, **SEL, direction=-1), direction=-1)
    for lo, hi in [(0, 0.0008), (0.0008, 0.0012), (0.0012, 0.0016), (0.0016, 1.0)]:
        add(f"atrp_{lo}_{hi}", "new", "ATR/price bucket", RW.run_book(D, W.PAIRS16, START, END, **SEL, atrp_lo=lo, atrp_hi=hi), atrp_lo=lo, atrp_hi=hi)
    for nm, sess in [("asia_0_8", (0, 8)), ("london_8_16", (8, 16)), ("ny_14_22", (14, 22))]:
        add(f"session_{nm}", "new", "session filter", RW.run_book(D, W.PAIRS16, START, END, **SEL, session=sess), session=nm)
    for em, ea in [(1, 0.5), (2, 0.5)]:
        add(f"entry_{em}_{ea}", "new", "limit/stop entry 0.5 ATR, 6 bars", RW.run_book(D, W.PAIRS16, START, END, **SEL, entry_mode=em, ent_atr=ea, ent_wait=6), entry_mode=em)
    for nm, kw in [("tp1R", dict(tp_r=1.0)), ("trail1.5", dict(trail_r=1.5)), ("be1", dict(be_r=1.0)), ("part1", dict(part_r=1.0)), ("hold72", dict(hold=72))]:
        add(f"exit_{nm}", "new", "exit variant", RW.run_book(D, W.PAIRS16, START, END, **{**SEL, **kw}), exit=nm)
    med = float(np.median(TT["V1"].atrp_entry))
    add("voltarget", "new", "vol-targeted size (V1)", RW.vol_target(TT["V1"], med), sizing="voltarget")
    # LHS
    space = dict(L=RW.LGRID, zth=RW.ZGRID, exit_z=[0.0, 0.1, 0.5], sl=[2.0, 3.5, 5.0], hold=[24, 36, 72], direction=[1, -1],
                 tp_r=[0, 1, 2], trail_r=[0, 1.5], atr=[(0, 1), (0.0012, 1)], cost=RW.COSTK)
    full = int(np.prod([len(v) for v in space.values()])); NS = 400
    rng = np.random.default_rng(16)
    cols = {k: (rng.permutation(NS) * len(v) // NS) for k, v in space.items()}
    for i in range(NS):
        p = {k: space[k][cols[k][i]] for k in space}
        for s in D:
            W.add_L(D[s], p["L"])
        Tv = RW.run_book(D, W.PAIRS16, START, END, L=p["L"], zth=p["zth"], exit_z=p["exit_z"], sl=p["sl"], hold=p["hold"],
                         direction=p["direction"], tp_r=p["tp_r"], trail_r=p["trail_r"], atrp_lo=p["atr"][0], atrp_hi=p["atr"][1],
                         **RW.cost_kw(p["cost"]))
        if len(Tv) >= 30:
            add(f"lhs_{i}", "new", "LHS sample of extended space", Tv, **{k: str(v) for k, v in p.items()})
    P(f"LHS {NS} of {full:,}; {time.time()-t0:.0f}s")
    V = pd.DataFrame(rows); M = np.vstack(mats).T
    np.savez_compressed(HERE / "out/variant_monthly.npz", M=M, ids=np.array(ids))
    n_trials = len(V) + 2 + sum(RW.LEDGER_TRIALS.values())   # prereg V1/V2 + family history (weekly MR was picked from the 11-05 scan)
    srs = V.sr_monthly_nonann.dropna().to_numpy(); sv = float(np.var(srs, ddof=1))
    V["dsr"] = [B.deflated_sharpe(M[:, j] * RW.RISK, n_trials, sv)[0] for j in range(M.shape[1])]
    V["dsr_n_trials"] = n_trials
    write_variants("weekly_mr_holdout16", V)
    pbo = B.pbo_cscv(M, n_splits=16)
    P(f"PBO all {M.shape[1]} variants: {pbo['pbo']:.3f}")
    for v in ("V1", "V2"):
        T = TT[v]
        null = RW.run_book(D, W.PAIRS16, START, END, **SEL, **(V2G if v == "V2" else {}), random_dir_seed=777)
        extra = {"family": "weekly ATR-z MR, 16 fresh pairs (holdout_mp), H1 2007-2025, pre-registered holdout",
                 "variant": v, "rule": "z(168) |z|>=2.5 fade, exit z 0.1, stop 3.5 ATR, 36 bars" + ("; gate ATR/price>=0.12% and |z|<=3.2" if v == "V2" else ""),
                 "costs": "IC-style spread table (mp_eval.py SPREAD) + $7/lot + 0.15 pip slip/side + swap (3 IC pairs, else -1 pip/night)",
                 "ledger": f"holdout_mp/mp_holdout.out: n {LEDGER[v][0]}, mean R {LEDGER[v][1]}",
                 "status": "pre-registered test FAILED (source); this battery: post-hoc description",
                 "dsr_trials": f"{n_trials} = {len(V)} variants here + V1/V2 + {sum(RW.LEDGER_TRIALS.values())} family-history trials (run_wmr.LEDGER_TRIALS)",
                 "pbo_all_variants": pbo["pbo"]}
        m = B.run_battery(T, risk_pct=RW.RISK, start=START, end="2025-12-31 23:59", n_trials=n_trials,
                          n_trials_source="see dsr_trials", trial_sharpes=srs, grid_matrix=M, null_trades=null,
                          label=f"weekly_mr_holdout16 {v}")
        G = T.copy(); G["r_net"] = G.r_gross
        for c in ["cost_spread_r", "cost_comm_r", "cost_slip_r", "cost_swap_r"]:
            G[c] = 0.0
        mg = B.run_battery(G, risk_pct=RW.RISK, start=START, end="2025-12-31 23:59", label="GROSS")
        name = "weekly_mr_holdout16" if v == "V1" else "weekly_mr_holdout16/V2"
        write_edge(name, m, T.drop(columns=["ei", "xi"]), extra=extra, gross_metrics=mg, header=f"# weekly_mr_holdout16 {v}")
        P(v, "Sharpe", m["sharpe_ann_monthly"], "DSR", m.get("dsr"), "maxDD%", m["max_dd_pct"])
    fam = "weekly_mr_holdout16"
    iy, ix = RW.ZGRID.index(2.5), RW.LGRID.index(168)
    surface(fam, "sharpe_lookback_x_entryz", RW.LGRID, RW.ZGRID, S1, "z lookback (h)", "entry |z|", "net Sharpe (ann.)",
            title=f"Fresh pairs: Sharpe > 0 on {np.mean(S1[np.isfinite(S1)]>0)*100:.0f}% of cells; selected cell {S1[iy, ix]:+.2f}",
            subtitle="16 holdout pairs 2007-2025, base costs, V1 (no gate)", mark=(168, 2.5), x_is_cat=True)
    surface(fam, "cost_x_entryz_meanR", RW.COSTK, RW.ZGRID, CS, "cost multiplier", "entry |z|", "net mean R/trade",
            title=f"Gross edge at the selected z is {CS[iy,0]:+.3f} R: costs only deepen the loss" if CS[iy, 0] <= 0.02 else "Thin gross edge removed by cost",
            mark=(1, 2.5), x_is_cat=True)
    yrs = sorted(set().union(*[set(v.index) for v in YR.values()]))
    YZ = np.array([[YR[L].get(y, np.nan) for L in RW.LGRID] for y in yrs])
    surface(fam, "year_x_lookback_netR", RW.LGRID, yrs, YZ, "z lookback (h)", "year", "net R in year",
            title=f"{int(np.sum(YZ[:, ix] > 0))}/{len(yrs)} positive years at L=168; most year x lookback cells negative",
            mark=(168, 2025), x_is_cat=True)
    P(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
