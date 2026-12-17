"""failed-edges fork A: metric battery + 3D models for the mega-sweep grids (sweep, sweep2, grid).

Usage: SURR=1 python3 grid_analysis.py <family> [--raw-prior PATH]
  family in: mega_zscore | mega_zscore_sweep2 | mega_grid
Reads the STORED raw grids (read-only):
  prior (worst-case) : ~/Development/algo-scan/mega_sweep/<raw>.npz   (or --raw-prior, e.g. our rerun)
  data / gross       : ~/Development/algo-scan/protocol_2026-11-08/{data,gross}/<raw>.npz
Selected config rule (no source pick exists, 0 survivors): best REAL config by discovery (2007-16) Newey-West t
(lag 3, months with trades in the family) at prior cost among configs with >= 100 discovery trades
(= the "best real" statistic printed by protocol_2026-11-08/audit.py).
EXPLORATORY (seen data) for everything except the reproduction of stored numbers.
"""
import os, sys, json, time, math
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

os.environ.setdefault("SURR", "1")
FE = Path("~/failed-edges")
sys.path.insert(0, str(FE / "metrics")); sys.path.insert(0, str(FE / "models3d"))
sys.path.insert(0, str(FE / "reruns/mega_common"))
from battery import run_battery, key_row, pbo_cscv, expected_max_sharpe  # noqa
from report import write_edge, write_variants  # noqa
from lib3d import surface, describe_surface  # noqa

AS = Path("~/Development/algo-scan")
FAM = sys.argv[1]
SPEC = {
    "mega_zscore": dict(raw="sweep_raw.npz", cols=["L", "ez", "xz", "sl", "hold", "be", "tp", "gate", "dir"],
                        n_ledger=61236, A="L", B="ez", C="sl", D="hold", label="z-score fade/follow (sweep.py)"),
    "mega_zscore_sweep2": dict(raw="sweep2_raw.npz", cols=["L", "ez", "xz", "sl", "hold", "be", "tp", "ptp", "trail", "gate", "dir"],
                               n_ledger=93312, A="L", B="ez", C="ptp", D="trail", label="z-score + partial TP/trailing (sweep2.py)"),
    "mega_grid": dict(raw="grid_raw.npz", cols=["rsi_i", "step", "legs", "tpb", "stop", "gate", "hold"],
                      n_ledger=1458, A="step", B="legs", C="tpb", D="stop", label="grid basket (families.py grid, fixed)"),
}[FAM]
NMO = 228
months = pd.period_range("2007-01", periods=NMO, freq="M"); yr = months.year.values; years = np.unique(yr)
RISK = 0.01
args = sys.argv[2:]
RAW_PRIOR = Path(args[args.index("--raw-prior") + 1]) if "--raw-prior" in args else AS / "mega_sweep" / SPEC["raw"]
NEWVAR = FE / "reruns" / FAM / "new_variants.csv"   # written by extend_variants.py (may not exist yet)


def load(p):
    z = np.load(p)
    return z["MO"].astype(float), z["NM"].astype(float), z["cfg"], z["null"].astype(bool)


def nw_t_rows(X, lag=3):
    n = X.shape[1]; mu = X.mean(1, keepdims=True); e = X - mu
    v = (e * e).mean(1)
    for l in range(1, lag + 1):
        v += 2 * (1 - l / (lag + 1)) * (e[:, l:] * e[:, :-l]).mean(1) * (n - l) / n
    return mu[:, 0] / np.sqrt(np.maximum(v, 1e-18) / n)


def align(ref_cfg, ref_null, cfg, null):
    k = {(tuple(c), bool(n)): i for i, (c, n) in enumerate(zip(cfg, null))}
    return np.array([k.get((tuple(c), bool(n)), -1) for c, n in zip(ref_cfg, ref_null)])


t0 = time.time()
MO, NM, CFG, NULL = load(RAW_PRIOR)
modes = {}
for m in ("data", "gross"):
    p = AS / "protocol_2026-11-08" / m / SPEC["raw"]
    a = load(p); idx = align(CFG, NULL, a[2], a[3])
    assert (idx >= 0).all()
    modes[m] = (a[0][idx], a[1][idx])
R = ~NULL
cols = SPEC["cols"]
cf = pd.DataFrame(CFG, columns=cols)
active = NM.sum(0) > 0
disc = (yr <= 2016) & active; chk = (yr >= 2017) & active
n_all = NM.sum(1)


def per_trade(MOx, NMx, m):
    return MOx[:, m].sum(1) / np.maximum(NMx[:, m].sum(1), 1)


Ysum = np.stack([MO[:, yr == y].sum(1) for y in years], 1)
ya = np.array([active[yr == y].any() for y in years])
sd = MO.std(1, ddof=1)
sharpe_m = np.where(sd > 0, MO.mean(1) / np.where(sd > 0, sd, 1), np.nan)      # non-annualised monthly SR
cum = np.cumsum(MO, 1); maxdd = (cum - np.maximum.accumulate(np.maximum(cum, 0), 1)).min(1)
tdisc = nw_t_rows(MO[:, disc])
# frozen survival rule (audit.surv)
VOLM = None
try:
    import audit_volm  # noqa  (not available) -> computed below
except Exception:
    pass


def vol_months():
    import sweep as S
    S.LOOK = [168]
    S.P = S.prep() if S.P is None else S.P
    return S.vol_months()


VOLM = vol_months()
WINS = [(months >= pd.Period(a, "M")) & (months <= pd.Period(b, "M")) for a, b in
        (("2008-09", "2009-03"), ("2015-01", "2015-09"), ("2020-02", "2020-06"), ("2022-01", "2022-12"))]


def surv(MOx, NMx):
    nd = NMx[:, (yr <= 2016)].sum(1); dm = MOx[:, yr <= 2016].sum(1) / np.maximum(nd, 1)
    Y = np.stack([MOx[:, yr == y].sum(1) for y in years], 1)[:, ya]
    ok = (dm > 0) & (nd >= 100) & (MOx[:, VOLM].sum(1) > 0) & ((Y > 0).mean(1) >= 0.6)
    for w in WINS:
        if active[w].any(): ok &= MOx[:, w].sum(1) > 0
    return ok


sv = surv(MO, NM)
null_idx = align(np.c_[CFG], ~NULL, CFG, NULL)      # for each row, its twin (same cfg, other null flag)
g_mean = modes["gross"][0].sum(1) / np.maximum(modes["gross"][1].sum(1), 1)
d_mean = modes["data"][0].sum(1) / np.maximum(modes["data"][1].sum(1), 1)
p_mean = MO.sum(1) / np.maximum(n_all, 1)
mo_ret = MO * RISK
sk = stats.skew(mo_ret, axis=1, bias=False); ku = stats.kurtosis(mo_ret, axis=1, fisher=False, bias=False)
T = NMO
den = np.maximum(1 - sk * sharpe_m + (ku - 1) / 4 * sharpe_m ** 2, 1e-12)
psr = stats.norm.cdf(sharpe_m * math.sqrt(T - 1) / np.sqrt(den))
n_new = len(pd.read_csv(NEWVAR)) if NEWVAR.exists() else 0
n_trials = int(R.sum()) + n_new
sr_var = float(np.nanvar(sharpe_m[R], ddof=1))
sr0 = expected_max_sharpe(n_trials, sr_var)
dsr = stats.norm.cdf((sharpe_m - sr0) * math.sqrt(T - 1) / np.sqrt(den))

V = cf.copy()
V.insert(0, "variant_id", [f"E{i:06d}" for i in range(len(V))])
V["source"] = "existing"
V["null_twin_row"] = NULL
V = V.assign(n_trades=n_all, expectancy_R=p_mean, gross_expectancy_R=g_mean, data_cost_expectancy_R=d_mean,
             sum_R=MO.sum(1), sharpe_ann_monthly=sharpe_m * math.sqrt(12), max_dd_R=maxdd,
             pct_positive_years=(Ysum[:, ya] > 0).mean(1) * 100, disc_mean_R=per_trade(MO, NM, disc),
             chk_mean_R=per_trade(MO, NM, chk), disc_nw_t=tdisc, psr_vs0_monthly=psr, dsr=dsr,
             first_half_mean_R=per_trade(MO, NM, yr <= 2016), second_half_mean_R=per_trade(MO, NM, yr >= 2017),
             breakeven_cost_multiplier=np.where(g_mean - p_mean > 0, g_mean / np.maximum(g_mean - p_mean, 1e-12), np.nan),
             null_twin_delta_mean_R=p_mean - p_mean[null_idx], frozen_rule_survivor=sv)
real_V = V[R].reset_index(drop=True)
write_variants(FAM, real_V)
print(f"[{FAM}] configs real {R.sum()} null {NULL.sum()}; frozen-rule survivors real {sv[R].sum()} null {sv[NULL].sum()}; "
      f"best disc t real {tdisc[R].max():+.2f} null {tdisc[NULL].max():+.2f}", flush=True)

# ---- selected config
elig = R & (NM[:, yr <= 2016].sum(1) >= 100)
sel = int(np.flatnonzero(elig)[np.argmax(tdisc[elig])])
sel_cfg = dict(zip(cols, CFG[sel].tolist()))
print("selected", sel_cfg, "disc t", tdisc[sel], flush=True)

# ---- PBO (CSCV, S=16, all 12,870 combinations, all real configs, prior cost; metric = Sharpe)
pb = pbo_cscv(MO[R], n_splits=16)
pbd = pbo_cscv(modes["data"][0][R], n_splits=16)
print(f"PBO prior {pb['pbo']:.3f} data {pbd['pbo']:.3f} ({pb['n_combos']} combos)  {time.time()-t0:.0f}s", flush=True)

# ---- trades of the selected config (prior, data, gross)
import sweep as S
import detail as Dt


def trades_for(cfgd, mode):
    S.COSTMODE = mode
    if FAM == "mega_grid":
        S.LOOK = [168]
    else:
        S.LOOK = sorted(set([int(cfgd["L"])]))
    P = S.prep()
    rows = []
    if FAM == "mega_grid":
        import families as F
        for p in P.values():
            cs = pd.Series(p["c"]); dl = cs.diff()
            up = dl.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); dn = (-dl.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
            p["rsi"] = (100 - 100 / (1 + up / dn.replace(0, np.nan))).fillna(50).values
    for s, p in P.items():
        tix = Dt.times_for(s)
        z0 = np.zeros(len(p["o"]), np.int64)
        if FAM == "mega_zscore":
            c = cfgd
            out = Dt.detail_sweep(p["o"], p["h"], p["l"], p["c"], p["z"][int(c["L"])], p["atr"], p["cost"], p["swc"], p["day"],
                                  p["dow"], p["gates"][int(c["gate"])], c["ez"], c["xz"], c["sl"], int(c["hold"]), c["be"], c["tp"],
                                  int(c["dir"]), z0, p["start"])
            ent, ex, side, r, g, cr, sw, mae, mfe = out
            e2, r2 = S.sim(p["o"], p["h"], p["l"], p["c"], p["z"][int(c["L"])], p["atr"], p["cost"], p["swc"], p["day"], p["dow"],
                           p["gates"][int(c["gate"])], c["ez"], c["xz"], c["sl"], int(c["hold"]), c["be"], c["tp"], int(c["dir"]), z0, p["start"])
        elif FAM == "mega_zscore_sweep2":
            import sweep2 as S2
            c = cfgd
            ent, ex, side, r, g = Dt.sim_x(p["o"], p["h"], p["l"], p["c"], p["z"][int(c["L"])], p["atr"], p["cost"], p["swc"], p["day"],
                                           p["dow"], p["gates"][int(c["gate"])], z0, z0, c["ez"], c["xz"], c["sl"], int(c["hold"]), c["be"],
                                           c["tp"], c["ptp"], c["trail"], int(c["dir"]), z0, p["start"], 0, 0.0, True, -1, -1, 1.0, len(p["o"]))
            e2, r2 = S2.sim(p["o"], p["h"], p["l"], p["c"], p["z"][int(c["L"])], p["atr"], p["cost"], p["swc"], p["day"], p["dow"],
                            p["gates"][int(c["gate"])], c["ez"], c["xz"], c["sl"], int(c["hold"]), c["be"], c["tp"], c["ptp"], c["trail"],
                            int(c["dir"]), z0, p["start"])
            sw = np.zeros(len(r)); mae = mfe = None
            nights = None
        else:
            import families as F
            c = cfgd; lo, hi = F.G_RSI[int(c["rsi_i"])]
            ent, ex, side, r, g, sw, nl = Dt.detail_grid(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"],
                                                         p["dow"], p["gates"][int(c["gate"])], lo, hi, c["step"], int(c["legs"]), c["tpb"],
                                                         c["stop"], int(c["hold"]), z0, p["start"], 1.0, len(p["o"]), 1)
            e2, r2 = F.grid_sim(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"], p["dow"],
                                p["gates"][int(c["gate"])], lo, hi, c["step"], int(c["legs"]), c["tpb"], c["stop"], int(c["hold"]), z0, p["start"])
            mae = mfe = None
        assert len(e2) == len(ent) and np.allclose(r2, r, atol=1e-9), f"detail sim != original for {s}"
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < NMO)
        df = pd.DataFrame(dict(pair=s, entry_time=tix[ent], exit_time=tix[ex], side=side, r_net=r, r_gross=g))
        if FAM == "mega_zscore_sweep2":
            # swap per trade from nights held (same formula as the simulator)
            day, dow = p["day"], p["dow"]
            nts = np.array([sum((3 if dow[w] == 2 else 1) for w in range(a, b) if day[w + 1] != day[w]) for a, b in zip(ent, ex)])
            risk = c["sl"] * p["atr"][ent]
            sw = nts * p["swc"] / risk
        df["cost_swap_r"] = sw
        rt = df.r_gross - df.r_net - df.cost_swap_r
        if mode == "prior":
            fs, fc, fl, _ = Dt.cost_split(s)
            df["cost_spread_r"] = rt * fs[ent]; df["cost_comm_r"] = rt * fc[ent]; df["cost_slip_r"] = rt * fl[ent]
        else:
            df["cost_spread_r"] = rt; df["cost_comm_r"] = 0.0; df["cost_slip_r"] = 0.0
        if mae is not None:
            df["mae_r"] = mae; df["mfe_r"] = mfe
        rows.append(df[ok])
    T_ = pd.concat(rows, ignore_index=True).sort_values("exit_time").reset_index(drop=True)
    return T_, P


tr_prior, P = trades_for(sel_cfg, "prior")
# reproduction check of the stored monthly vector for the selected config
mo_chk = pd.Series(tr_prior.r_net.values, index=pd.PeriodIndex(tr_prior.exit_time.dt.to_period("M"))).groupby(level=0).sum()
mo_chk = mo_chk.reindex(months, fill_value=0.0).values
repro_diff = float(np.abs(mo_chk - MO[sel]).max())
tr_data, _ = trades_for(sel_cfg, "data")
tr_gross, _ = trades_for(sel_cfg, "gross")
S.COSTMODE = "prior"

null_row = null_idx[sel]
null_periods = pd.Series(MO[null_row], index=months)
common = dict(risk_pct=RISK, start="2007-01-01", end="2025-12-31", n_trials=n_trials,
              n_trials_source=f"{int(R.sum())} real configs in the stored grid ({SPEC['n_ledger']} per mega_sweep/CONCLUSIONS.md) "
                              f"+ {n_new} NEW exploratory variants run by failed-edges (reruns/{FAM}/VARIANTS.md)",
              trial_sharpes=sharpe_m[R], nw_lag=3, boot_block=6, grid_matrix=None, null_periods=null_periods,
              label=f"{FAM} selected config {sel_cfg}")
m_net = run_battery(tr_prior, **common)
m_net["pbo"] = pb["pbo"]; m_net["pbo_n_configs"] = int(R.sum()); m_net["pbo_splits"] = 16; m_net["pbo_n_combos"] = pb["n_combos"]
m_net["pbo_logit_median"] = pb["logit_median"]; m_net["pbo_metric"] = "monthly Sharpe, all real configs, prior cost"
m_net["pbo_data_cost"] = pbd["pbo"]
# DSR at the program-wide trial count (sensitivity)
from battery import deflated_sharpe
mret = pd.Series(tr_prior.r_net.values * RISK, index=pd.PeriodIndex(tr_prior.exit_time.dt.to_period("M"))).groupby(level=0).sum().reindex(months, fill_value=0.0)
m_net["dsr_programwide_492246_trials"] = float(deflated_sharpe(mret.values, 492246 + n_new, sr_var)[0])
m_net["frozen_rule_survivors_real_prior"] = int(sv[R].sum())
m_net["frozen_rule_survivors_null_prior"] = int(sv[NULL].sum())
m_net["repro_selected_monthly_maxabs_diff_R"] = repro_diff
m_g = run_battery(tr_gross.assign(r_net=tr_gross.r_gross), **{**common, "null_periods": pd.Series(modes['gross'][0][null_row], index=months)})
m_d = run_battery(tr_data, **{**common, "null_periods": pd.Series(modes['data'][0][null_row], index=months)})
m_d["pbo"] = pbd["pbo"]

# scrambled-dates percentile from protocol audit.out (survivor counts) where stored
prov = {"family": SPEC["label"], "selection_rule": "best real config by discovery NW t (lag 3) at prior cost, >=100 discovery trades",
        "selected_config": sel_cfg, "stored_prior_raw": str(RAW_PRIOR),
        "stored_data_raw": str(AS / "protocol_2026-11-08/data" / SPEC["raw"]),
        "stored_gross_raw": str(AS / "protocol_2026-11-08/gross" / SPEC["raw"]),
        "status": "EXPLORATORY (seen data); stored grids reproduced separately (RUN.md)",
        "risk": "1% of equity per trade (R) - no stated risk in the source",
        "cost_split_note": "prior mode: round-trip cost split into spread/commission/slippage by the sweep.prep formula at the entry bar"}
write_edge(FAM, m_net, tr_prior, header=f"# {FAM}: metric battery, NET at worst-case prior cost (EXPLORATORY, seen data)",
           extra=prov, gross_metrics=m_g)
write_edge(f"{FAM}/data_cost", m_d, None, header=f"# {FAM}: NET at observed-spread-only (data) cost")

# ---- 3D surfaces
fam3 = FAM
A, B, C, D = SPEC["A"], SPEC["B"], SPEC["C"], SPEC["D"]
others = {k: v for k, v in sel_cfg.items()}


def slice2(a, b, valfun):
    av = sorted(cf[a].unique()); bv = sorted(cf[b].unique())
    mask = R.copy()
    for k, v in others.items():
        if k not in (a, b):
            mask &= np.isclose(cf[k].values, v)
    Z = np.full((len(bv), len(av)), np.nan)
    for i in np.flatnonzero(mask):
        Z[bv.index(cf[b].values[i]), av.index(cf[a].values[i])] = valfun(i)
    return av, bv, Z


sh_ann = sharpe_m * math.sqrt(12)
for (a, b, nm) in ((A, B, "surface_sharpe"), (C, D, "surface_sharpe_2")):
    av, bv, Z = slice2(a, b, lambda i: sh_ann[i])
    ix, iy = av.index(sel_cfg[a]), bv.index(sel_cfg[b])
    desc = describe_surface(Z, (iy, ix), "net Sharpe")
    surface(fam3, nm, av, bv, Z, a, b, "net Sharpe (ann., prior cost)",
            f"{'Plateau' if desc.startswith('Plateau') else 'No plateau'}: {desc.split('; ')[-1]}",
            mark=(sel_cfg[a], sel_cfg[b]), subtitle=f"{SPEC['label']}; other params at the selected config; 2007-2025; EXPLORATORY",
            extra_note=desc)
# time surface: year x A x net R (sum per year), others at selected
av = sorted(cf[A].unique())
mask = R.copy()
for k, v in others.items():
    if k != A:
        mask &= np.isclose(cf[k].values, v)
Zy = np.full((len(years), len(av)), np.nan)
for i in np.flatnonzero(mask):
    Zy[:, av.index(cf[A].values[i])] = Ysum[i]
pos_cells = np.nanmean(Zy > 0)
surface(fam3, "surface_time", av, years.tolist(), Zy, A, "year", "net R per year (prior cost)",
        f"Years x {A}: net R > 0 in {pos_cells*100:.0f}% of year-cells (min {np.nanmin(Zy):.1f}, max {np.nanmax(Zy):.1f} R/yr)",
        mark=(sel_cfg[A], 2016), subtitle=f"{SPEC['label']}; others at the selected config; EXPLORATORY")
json.dump({"selected": sel_cfg, "sel_row": sel, "pbo": pb["pbo"], "pbo_data": pbd["pbo"], "n_trials": n_trials,
           "sr_var": sr_var, "sr0": sr0, "repro_diff": repro_diff, "runtime_s": time.time() - t0},
          open(FE / "reruns" / FAM / "analysis_summary.json", "w"), indent=1, default=str)
print(f"done {FAM} in {time.time()-t0:.0f}s; net sharpe {m_net['sharpe_ann_monthly']}, dsr {m_net.get('dsr')}, pbo {pb['pbo']}", flush=True)
