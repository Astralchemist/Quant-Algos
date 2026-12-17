"""11-05 original scan families (code/scan.py): grid-level variants from the re-run + battery and 3D for the
02:00 fade survivor family.  Fork B 2026-11-12.  EXPLORATORY (seen data).
Re-run: reruns/scan_1105/run.sh (patched scan.py, no sealed h1f, swap fix in place) -> out/scan_{fam}.csv.
"""
from __future__ import annotations

import ast
import itertools
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path("~/failed-edges/reruns/scan_1105")
sys.path.insert(0, str(HERE))
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
import scan  # noqa: E402  (local patched copy)
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

ALGO = Path("~/Development/algo-scan")
FX5 = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
COSTK = [0, 0.5, 1, 1.5, 2, 3]
RISK = 0.01
N_TRIALS_LEDGER = 60062
MONTHS = pd.period_range("2006-01", "2025-12", freq="M")


def trades(d, cfg, k=1.0, direction=None, fast=False):
    eh, L, th, mx, dr, tp, sl, hold = cfg
    if direction is not None:
        dr = direction
    idx, side = scan.make_candidates("fade", (eh, L, th, mx, dr, tp, sl, hold), d)
    if len(idx) == 0:
        return None
    swl, sws = (d["swap_lv"] * k, d["swap_sv"] * k)
    ei, xi, ret, gross = scan.simulate(idx, side, d["o"], d["h"], d["l"], d["c"], d["spread"] * k, d["commv"] * k,
                                       swl, sws, d["dow"], d["atr"], tp, sl, hold, -1, d["pipv"], d["date"])
    if fast:
        return pd.DataFrame(dict(exit_time=pd.to_datetime(d["t"][xi]), r_net=ret / sl))
    sd = dict(zip(idx.tolist(), side.tolist()))
    sides = np.array([sd[e] for e in ei], np.int64)
    rk = sl * d["atr"][ei]
    pip = d["pipv"]
    csp = ((d["spread"][ei] + d["spread"][xi]) / 2 * k) * pip / rk
    ccm = d["commv"] * k * pip / rk
    nights = np.array([sum(1 + (2 if d["dow"][w] == 2 else 0) for w in range(a, b) if d["date"][w + 1] != d["date"][w]) for a, b in zip(ei, xi)])
    sw = np.where(sides > 0, swl, sws) * nights * pip / rk
    R = ret / sl
    half = (d["spread"][ei] * k + d["commv"] * k) * pip / 2
    entry = d["o"][ei] + sides * half
    mae = np.empty(len(ei)); mfe = np.empty(len(ei))
    for q, (a, b, s, e, r_) in enumerate(zip(ei, xi, sides, entry, rk)):
        hi, lo = d["h"][a:b + 1].max(), d["l"][a:b + 1].min()
        mfe[q] = ((hi - e) if s > 0 else (e - lo)) / r_; mae[q] = ((lo - e) if s > 0 else (e - hi)) / r_
    return pd.DataFrame(dict(pair=d["sym"], entry_time=pd.to_datetime(d["t"][ei]), exit_time=pd.to_datetime(d["t"][xi]), side=sides,
                             r_net=R, r_gross=R + csp + ccm - sw, cost_spread_r=csp, cost_comm_r=ccm, cost_swap_r=-sw,
                             mae_r=mae, mfe_r=mfe))


def book(D, cfg, **kw):
    parts = [trades(D[s], cfg, **kw) for s in FX5]
    parts = [p for p in parts if p is not None]
    return pd.concat(parts, ignore_index=True).sort_values("exit_time").reset_index(drop=True)


def mrow(T):
    mo = T.groupby(T.exit_time.dt.to_period("M")).r_net.sum().reindex(MONTHS, fill_value=0.0).to_numpy()
    return mo


def main():
    t0 = time.time()
    log = open(HERE / "out/run_scan1105.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))
    # ---- 1. reproduction of stored grids (brk, mr, season, brkall) and per-family variants.csv
    for fam in ["fade", "brk", "brkall", "mr", "season"]:
        new = pd.read_csv(HERE / f"out/scan_{fam}.csv")
        new = new[[c for c in new.columns if not c.startswith(("fwd_", "pos_fwd", "neg_fwd"))]]
        msg = f"{fam}: rerun rows {len(new)}"
        old_f = ALGO / f"results/scan_{fam}.csv" if fam != "brkall" else None
        if old_f is not None and old_f.exists():
            old = pd.read_csv(old_f).set_index("cfg"); j = new.set_index("cfg").join(old, rsuffix="_old", how="inner")
            msg += (f"; stored rows {len(old)}, matched {len(j)}; fit_n identical {np.mean(j.fit_n == j.fit_n_old)*100:.1f}%; "
                    f"fit_mean corr {np.corrcoef(j.fit_mean.astype(float), j.fit_mean_old.astype(float))[0,1]:.4f}; "
                    f"median |fit_mean diff| {np.median(np.abs(j.fit_mean - j.fit_mean_old)):.4f} ATR units (swap now charged: bug 3 fix)")
        elif fam == "fade":
            msg += "; stored grid not kept in results/ (only results/fade.log 'done fade 54432') -> rerun count check only"
        P(msg)
        V = new.copy()
        V.insert(0, "variant_id", fam + "_" + V.cfg.str.replace(" ", ""))
        V.insert(1, "source", "existing"); V.insert(2, "what_changed", f"scan.py {fam} grid (re-run, swap fix, 2026 cut)")
        write_variants(f"scan_1105_{fam}", V)
    # ---- 2. 02:00 fade survivor family: monthly matrix of the 02:00 sub-grid, battery, 3D
    F = pd.read_csv(HERE / "out/scan_fade.csv")
    F["c"] = F.cfg.apply(ast.literal_eval)
    sub = F[[c[0] == 2 and c[1] == 3 and c[2] == 0.5 and c[4] == 0 and c[5] == 2.5 and c[7] == 72 for c in F.c]]
    selrow = sub.sort_values("fit_t", ascending=False).iloc[0]
    SEL = selrow.c
    P(f"selected 02:00 fade (REPORT.md survivor description; best fit t within it): {SEL} fit t {selrow.fit_t:.2f} val t {selrow.val_t:.2f} test t {selrow.test_t:.2f}")
    D = {}
    for s in FX5:
        d = scan.load(s); d["sym"] = s; scan.prep_rolls(d); D[s] = d
    T = book(D, SEL)
    grid = [c for c in F.c if c[0] == 2]
    mats, ids, rows = [], [], []
    for c in grid:
        Tv = book(D, c, fast=True)
        mo = mrow(Tv); mats.append(mo); ids.append(str(c))
    M = np.vstack(mats).T
    np.savez_compressed(HERE / "out/fade0200_monthly.npz", M=M, ids=np.array(ids))
    pbo = B.pbo_cscv(M, n_splits=16)
    P(f"02:00 sub-grid {M.shape[1]} cfgs on 5 FX pairs: PBO {pbo['pbo']:.3f}  {time.time()-t0:.0f}s")
    # new variants around the survivor: cost x hour, follow, finer L / threshold
    HRS = [0, 2, 6, 8, 10, 12, 14, 16, 18, 20, 22, 23]
    CH = np.full((len(HRS), len(COSTK)), np.nan); YH = {}
    for i, k in enumerate(COSTK):
        for j, h in enumerate(HRS):
            c = (h,) + tuple(SEL[1:])
            Tv = book(D, c, k=k)
            CH[j, i] = Tv.r_net.mean()
            mo = mrow(Tv); mats.append(mo); ids.append(f"cost{k}_{c}")
            rows.append(dict(variant_id=f"cost{k}_h{h}", source="new", what_changed="cost multiplier x entry hour (survivor params)",
                             n_trades=len(Tv), expectancy_R=Tv.r_net.mean(), gross_expectancy_R=Tv.r_gross.mean(),
                             sharpe_ann_monthly=B.sharpe(mo * RISK, 12), p_cost=k, p_hour=h, _j=len(mats) - 1))
            if k == 1:
                YH[h] = Tv.groupby(Tv.exit_time.dt.year).r_net.sum()
    Tf = book(D, SEL, direction=1)
    mo = mrow(Tf); mats.append(mo); ids.append("follow")
    rows.append(dict(variant_id="follow", source="new", what_changed="follow instead of fade", n_trades=len(Tf),
                     expectancy_R=Tf.r_net.mean(), gross_expectancy_R=Tf.r_gross.mean(), sharpe_ann_monthly=B.sharpe(mo * RISK, 12), _j=len(mats) - 1))
    LX, TH = [1, 2, 3, 4, 6, 12], [0.25, 0.5, 0.75, 1.0, 1.25, 1.5]
    LT = np.full((len(TH), len(LX)), np.nan)
    for i, L in enumerate(LX):
        for j, th in enumerate(TH):
            c = (2, L, th) + tuple(SEL[3:])
            Tv = book(D, c); mo = mrow(Tv); mats.append(mo); ids.append(f"LT_{c}")
            LT[j, i] = B.sharpe(mo * RISK, 12)
            rows.append(dict(variant_id=f"LT_{L}_{th}", source="new", what_changed="finer lookback x move threshold at 02:00",
                             n_trades=len(Tv), expectancy_R=Tv.r_net.mean(), gross_expectancy_R=Tv.r_gross.mean(),
                             sharpe_ann_monthly=LT[j, i], p_L=L, p_th=th, _j=len(mats) - 1))
    M2 = np.vstack(mats).T
    n_trials = N_TRIALS_LEDGER + len(rows) + 0
    srs = np.array([B.sharpe(M2[:, j], 1) for j in range(M2.shape[1])]); sv = float(np.nanvar(srs, ddof=1))
    Vn = pd.DataFrame(rows)
    Vn["dsr"] = [B.deflated_sharpe(M2[:, j] * RISK, n_trials, sv)[0] for j in Vn._j]
    Vn["dsr_n_trials"] = n_trials
    Vn = Vn.drop(columns="_j")
    write_variants("scan_1105_fade0200", Vn)
    extra = {"family": "11-05 scan, time-of-day fade: at 02:00 server fade the prior 3-hour move >= 0.5 ATR, TP 2.5 ATR, max 72 h",
             "selected_cfg (eh, L, th, max, dir, tp, sl, hold)": str(SEL), "pairs": "5 FX (gold excluded as in REPORT.md)",
             "costs": "IC spread table + commission + IC swap (fixed sign), no slippage (SLIP env 0 as the scan)",
             "status": "EXPLORATORY (seen data); 59k/60,062-config scan, REPORT.md; fade gates were never re-scored after the swap fix (CORRECTION bug 3)",
             "dsr_trials": f"{n_trials} = 60,062 scan configs (RUNS.md inconsistency #1) + {len(rows)} new variants",
             "pbo_0200_subgrid": pbo["pbo"], "pbo_n_cfgs": int(M.shape[1]), "R": "ret (ATR units) / stop ATR"}
    m = B.run_battery(T, risk_pct=RISK, start="2006-01-01", end="2025-12-31 23:59", n_trials=n_trials, n_trials_source="see dsr_trials",
                      trial_sharpes=srs, grid_matrix=M, label="02:00 fade survivor")
    G = T.copy(); G["r_net"] = G.r_gross
    for c in ["cost_spread_r", "cost_comm_r", "cost_swap_r"]:
        G[c] = 0.0
    mg = B.run_battery(G, risk_pct=RISK, start="2006-01-01", end="2025-12-31 23:59", label="GROSS")
    write_edge("scan_1105_fade0200", m, T, extra=extra, gross_metrics=mg, header="# scan_1105_fade0200: 02:00 fade survivor (EXPLORATORY)")
    P("battery", m["sharpe_ann_monthly"], m.get("dsr"), m.get("pbo"), m["max_dd_R"])
    fam = "scan_1105_fade0200"
    # stored-grid surface: entry hour x lookback x test mean (ATR units), survivor's other params
    HZ = np.full((6, len(HRS)), np.nan); LS = [3, 6, 12, 24, 48, 96]
    for c, r in zip(F.c, F.itertuples()):
        if c[2] == SEL[2] and c[3] == SEL[3] and c[4] == SEL[4] and c[5] == SEL[5] and c[6] == SEL[6] and c[7] == SEL[7] and c[0] in HRS and c[1] in LS:
            HZ[LS.index(c[1]), HRS.index(c[0])] = r.test_mean / SEL[6]
    surface(fam, "hour_x_lookback_testR", HRS, LS, HZ, "entry hour (server)", "move lookback (h)", "test 2021-25 mean R/trade",
            title=describe_surface(HZ, (LS.index(3), HRS.index(2)), "test mean R"), subtitle="re-run scan_fade.csv, survivor's other params",
            mark=(2, 3), x_is_cat=True, y_is_cat=True)
    surface(fam, "cost_x_hour_meanR", COSTK, HRS, CH, "cost multiplier", "entry hour (server)", "net mean R/trade 2006-25",
            title=f"02:00 cell: {CH[HRS.index(2), COSTK.index(1)]:+.3f} R at 1x, {CH[HRS.index(2), COSTK.index(2)]:+.3f} R at 2x cost",
            mark=(1, 2), x_is_cat=True, y_is_cat=True)
    yrs = list(range(2006, 2026))
    YZ = np.array([[YH[h].get(y, np.nan) for h in HRS] for y in yrs])
    surface(fam, "year_x_hour_netR", HRS, yrs, YZ, "entry hour (server)", "year", "net R in year",
            title=f"02:00: {int(np.sum(YZ[:, HRS.index(2)] > 0))}/{len(yrs)} positive years; neighbours mostly negative", mark=(2, 2025), x_is_cat=True)
    surface(fam, "sharpe_lookback_x_threshold", LX, TH, LT, "move lookback (h)", "threshold (ATR)", "net Sharpe (ann.)",
            title=describe_surface(LT, (TH.index(0.5), LX.index(3)), "net Sharpe"), mark=(3, 0.5), x_is_cat=True, y_is_cat=True)
    P(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
