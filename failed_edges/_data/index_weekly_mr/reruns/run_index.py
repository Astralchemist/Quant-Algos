"""Index daily z mean reversion (NAS100, US30, SPX; code/index_mr.py): battery, variants, 3D.  Fork B 2026-11-12.

Copy of index_mr.py logic (180-config grid, scan.simulate_z, 3 index points round trip) with a trade dump.
Window 2006-2025 (fit 2006-15, val 2016-20, test 2021-25 as the source); 2026 rows of idx_*.csv not used.
EXPLORATORY (seen data) for every variant beyond the 180 source configs.
"""
from __future__ import annotations

import itertools
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path("~/failed-edges/reruns/index_weekly_mr")
sys.path.insert(0, "~/failed-edges/reruns/weekly_mr_base")   # patched scan copy
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
import scan  # noqa: E402
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

ALGO = Path("~/Development/algo-scan")
SYMS = ["NAS100", "US30", "SPX"]
COSTK = [0, 0.5, 1, 1.5, 2, 3]
RISK = 0.01


def prep(name):
    df = pd.read_csv(ALGO / f"data/idx_{name}.csv", parse_dates=["date"])
    df = df[df.date < "2026-01-01"].reset_index(drop=True)
    t = df.date.values.astype("datetime64[D]").astype("datetime64[m]")
    d = dict(sym=name, t=t, o=df.open.values, h=df.high.values, l=df.low.values, c=df.close.values, n=len(df),
             date=t.astype("datetime64[D]").astype(np.int64), dow=(t.astype("datetime64[D]").astype(np.int64) + 3) % 7)
    pc = np.r_[np.nan, d["c"][:-1]]
    tr = np.maximum(d["h"] - d["l"], np.maximum(np.abs(d["h"] - pc), np.abs(d["l"] - pc)))
    d["atr"] = np.maximum(pd.Series(tr).rolling(14).mean().shift(1).bfill().values, 1e-9)
    d["z"] = {}
    return d


def zL(d, L):
    if L not in d["z"]:
        c = pd.Series(d["c"])
        mu = c.rolling(L).mean().shift(1).values; sd = np.maximum(c.rolling(L).std().shift(1).values, 1e-12)
        d["z"][L] = (d["c"] - mu) / sd
    return d["z"][L]


def run(d, L, zth, stop, hold, k=1.0, direction=1, exit_z=0.1):
    z = zL(d, L)
    idx = np.flatnonzero((np.arange(d["n"]) >= max(L, 50)) & (np.abs(z) >= zth))
    side = (-np.sign(z[idx])).astype(np.int64) * direction
    # NB: as in index_mr.py the signal uses z at bar idx (its own close) and enters at that bar's open
    spread = np.full(d["n"], 2.0 * k)
    zarg = z if direction == 1 else -z     # follow: exit when z crosses back through -exit_z (mirror of the fade exit)
    ei, xi, r, g = scan.simulate_z(idx, side, zarg, d["o"], d["h"], d["l"], d["c"], spread, 1.0 * k, 0.0, 0.0,
                                   d["dow"], d["atr"], exit_z, stop, hold, 1.0, d["date"])
    R = r / stop
    cost = (3.0 * k) / (d["atr"][ei] * stop)
    sd_ = dict(zip(idx.tolist(), side.tolist()))
    sides = np.array([sd_[e] for e in ei], np.int64)
    half = 1.5 * k
    entry = d["o"][ei] + sides * half
    mae = np.empty(len(ei)); mfe = np.empty(len(ei))
    for q, (a, b, s, e) in enumerate(zip(ei, xi, sides, entry)):
        rk = stop * d["atr"][a]
        hi, lo = d["h"][a:b + 1].max(), d["l"][a:b + 1].min()
        mfe[q] = ((hi - e) if s > 0 else (e - lo)) / rk
        mae[q] = ((lo - e) if s > 0 else (e - hi)) / rk
    return pd.DataFrame(dict(pair=d["sym"], entry_time=pd.to_datetime(d["t"][ei]), exit_time=pd.to_datetime(d["t"][xi]) + pd.Timedelta(hours=16),
                             side=sides, r_net=R, r_gross=R + cost, cost_spread_r=cost * 2 / 3, cost_comm_r=cost / 3,
                             mae_r=mae, mfe_r=mfe, ret_atr=r))


def book(D, **kw):
    return pd.concat([run(D[s], **kw) for s in SYMS], ignore_index=True).sort_values("exit_time").reset_index(drop=True)


def split_t(T, y0, y1):
    """scan.pstats day-clustered t on ATR-unit returns, as in index_mr.py."""
    x = T[(T.entry_time.dt.year >= y0) & (T.entry_time.dt.year <= y1)].sort_values("entry_time")
    if len(x) < 10:
        return np.nan
    st = scan.pstats(x.ret_atr.to_numpy(), x.entry_time.values.astype("datetime64[D]").astype(np.int64),
                     x.entry_time.dt.year.to_numpy(), y0, y1)
    return st["t"] if st else np.nan


def main():
    t0 = time.time()
    log = open(HERE / "out/run_index.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))
    D = {s: prep(s) for s in SYMS}
    months = pd.period_range("2006-01", "2025-12", freq="M")
    rows, mats, ids = [], [], []
    stored = pd.read_csv(ALGO / "results/index_scan.csv")

    def add(vid, src, desc, T, **p):
        mo = T.groupby(T.exit_time.dt.to_period("M")).r_net.sum().reindex(months, fill_value=0.0).to_numpy()
        r = T.r_net.to_numpy(); m = mo * RISK
        row = dict(variant_id=vid, source=src, what_changed=desc, n_trades=len(r), expectancy_R=B.expectancy(r),
                   gross_expectancy_R=B.expectancy(T.r_gross), win_rate_pct=B.win_rate(r) * 100, profit_factor=B.profit_factor(r),
                   sum_R=float(r.sum()), sharpe_ann_monthly=B.sharpe(m, 12), max_dd_R=B.max_drawdown(np.cumsum(r)) if len(r) else np.nan,
                   nw_t_monthly=B.newey_west_t(mo, 3)[0], psr_vs0_monthly=B.probabilistic_sharpe(m),
                   pct_positive_years=B.pct_positive(mo.reshape(20, 12).sum(1)) * 100,
                   breakeven_cost_multiplier=B.breakeven_cost_multiplier(T.r_gross.mean(), (T.r_gross - T.r_net).mean()) if len(r) else np.nan,
                   **{f"p_{k}": v for k, v in p.items()})
        rows.append(row); mats.append(mo); ids.append(vid)
        return row, T

    rep = []
    for L, zth, stop, hold in itertools.product([10, 15, 20, 30, 40], [1.5, 2.0, 2.5, 3.0], [2.0, 2.5, 3.5], [10, 20, 30]):
        T = book(D, L=L, zth=zth, stop=stop, hold=hold)
        _, _ = add(f"src_{L}_{zth}_{stop}_{hold}", "existing", "index_mr.py grid", T, L=L, zth=zth, stop=stop, hold=hold)
        fit = split_t(T, 2006, 2015); s = stored[(stored.L == L) & (stored.z == zth) & (stored.stop == stop) & (stored.hold == hold)]
        if len(s):
            rep.append((fit, float(s.fit.iloc[0]), split_t(T, 2016, 2020), float(s.val.iloc[0]), split_t(T, 2021, 2025), float(s.test.iloc[0])))
    rep = np.array(rep)
    P(f"REPRO vs results/index_scan.csv ({len(rep)} cfgs): max|fit t diff| {np.nanmax(np.abs(rep[:,0]-rep[:,1])):.2e} "
      f"val {np.nanmax(np.abs(rep[:,2]-rep[:,3])):.2e} test {np.nanmax(np.abs(rep[:,4]-rep[:,5])):.2e}; best fit t mine {np.nanmax(rep[:,0]):.2f} stored {np.nanmax(rep[:,1]):.2f}")
    n_src = len(rows)
    V0 = pd.DataFrame(rows)
    # selected = best fit t (the source's reported "best fit -1.44")
    best = stored.sort_values("fit", ascending=False).iloc[0]
    SEL = dict(L=int(best.L), zth=float(best.z), stop=float(best.stop), hold=int(best.hold))
    P("selected (best stored fit t)", SEL, best.fit)
    # new variants
    LX = [5, 10, 15, 20, 30, 40, 60]; ZX = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    S1 = np.full((len(ZX), len(LX)), np.nan); YR = {}
    for i, L in enumerate(LX):
        for j, z in enumerate(ZX):
            r, T = add(f"gridLZ_{L}_{z}", "new", "wider lookback x entry-z grid at selected stop/hold", book(D, **{**SEL, "L": L, "zth": z}), L=L, zth=z)
            S1[j, i] = r["sharpe_ann_monthly"]
            if z == SEL["zth"]:
                YR[L] = T.groupby(T.exit_time.dt.year).r_net.sum()
    CZ = np.full((len(ZX), len(COSTK)), np.nan)
    for i, k in enumerate(COSTK):
        for j, z in enumerate(ZX):
            r, _ = add(f"gridCZ_{k}_{z}", "new", "cost multiplier x entry-z", book(D, **{**SEL, "zth": z}, k=k), zth=z, cost=k)
            CZ[j, i] = r["expectancy_R"]
    for L in LX:
        for z in ZX:
            add(f"follow_{L}_{z}", "new", "follow (trend) direction", book(D, **{**SEL, "L": L, "zth": z}, direction=-1), L=L, zth=z, direction=-1)
    for ez in [-0.5, 0.0, 0.5, 1.0]:
        add(f"exitz_{ez}", "new", f"exit z {ez}", book(D, **SEL, exit_z=ez), exit_z=ez)
    for s in SYMS:
        T = run(D[s], **SEL)
        add(f"index_{s}", "new", f"single index {s}", T, index=s)
    V = pd.DataFrame(rows)
    M = np.vstack(mats).T
    n_trials = len(V) + 60062     # all index configs here + the 11-05 scan configs that led to this family (RUNS.md #1)
    srs = np.array([B.sharpe(M[:, j], 1) for j in range(M.shape[1])]); sv = float(np.nanvar(srs, ddof=1))
    V["dsr"] = [B.deflated_sharpe(M[:, j] * RISK, n_trials, sv)[0] for j in range(M.shape[1])]
    V["dsr_n_trials"] = n_trials
    write_variants("index_weekly_mr", V)
    T = book(D, **SEL)
    null_T = []
    rng = np.random.default_rng(777)
    pbo = B.pbo_cscv(M[:, :n_src], n_splits=16)
    extra = {"family": "index daily z mean reversion, NAS100/US30/SPX daily bars (Yahoo cache data/idx_*.csv), 2006-2025",
             "selected": SEL, "selection": "best fit-period t in results/index_scan.csv (ledger: 'best fit -1.44', AGENT_NOTES.md)",
             "costs": "3 index points round trip (2 spread + 1 commission), as index_mr.py", "status": "EXPLORATORY (seen data)",
             "dsr_trials": f"{n_trials} = {len(V)} index variants + 60,062 scan configs (RUNS.md inconsistency #1)",
             "pbo_source_grid_180": pbo["pbo"], "risk": "1% per trade assumed (source gives ATR units)",
             "note": "index_mr.py signals on the bar's own close and enters at that bar's open (look-ahead in the source); kept as is for reproduction"}
    m = B.run_battery(T.drop(columns=["ret_atr"]), risk_pct=RISK, start="2006-01-01", end="2025-12-31 23:59", n_trials=n_trials,
                      n_trials_source="index variants + 11-05 scan configs", trial_sharpes=srs, grid_matrix=M[:, :n_src], label="index MR selected")
    G = T.drop(columns=["ret_atr"]).copy(); G["r_net"] = G.r_gross; G["cost_spread_r"] = 0; G["cost_comm_r"] = 0
    mg = B.run_battery(G, risk_pct=RISK, start="2006-01-01", end="2025-12-31 23:59", label="GROSS")
    write_edge("index_weekly_mr", m, T.drop(columns=["ret_atr"]), extra=extra, gross_metrics=mg, header="# index_weekly_mr (EXPLORATORY)")
    P("battery", m["sharpe_ann_monthly"], m.get("dsr"), m.get("pbo"), m["max_dd_R"])
    fam = "index_weekly_mr"
    surface(fam, "sharpe_lookback_x_entryz", LX, ZX, S1, "z lookback (days)", "entry |z|", "net Sharpe (ann.)",
            title=f"Mean reversion loses on indices: Sharpe > 0 on {np.mean(S1>0)*100:.0f}% of cells", mark=(SEL["L"], SEL["zth"]), x_is_cat=True, y_is_cat=True)
    surface(fam, "cost_x_entryz_meanR", COSTK, ZX, CZ, "cost multiplier", "entry |z|", "net mean R/trade",
            title=f"Negative even at zero cost: gross mean R at selected z {CZ[ZX.index(SEL['zth']),0]:+.3f}" if CZ[ZX.index(SEL['zth']), 0] < 0 else "Cost erodes a small gross edge",
            mark=(1, SEL["zth"]), x_is_cat=True, y_is_cat=True)
    yrs = list(range(2006, 2026))
    YZ = np.array([[YR[L].get(y, np.nan) for L in LX] for y in yrs])
    surface(fam, "year_x_lookback_netR", LX, yrs, YZ, "z lookback (days)", "year", "net R in year",
            title=f"{np.mean(YZ<0)*100:.0f}% of year x lookback cells negative: indices trend", mark=(SEL["L"], 2025), x_is_cat=True)
    P(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
