"""failed-edges fork A: protocol open-search round-1 candidate (AUDCAD grid basket), 2007-2025 ONLY.

The 2026 holdout (HOLDOUT_RESULT.txt inputs, data/h1f_AUDCAD.npz) is NOT loaded: prep data end 2025-12 (asserted).
Reproduces CANDIDATE.json (n 267, t 8.62, meanR +0.0211) under COSTMODE=data, then battery net (data cost) and gross,
random-direction twin, cost multipliers (NEW), neighbourhood perturbation of each parameter +-10/25% (NEW).
Round-2 (1,000,000 configs): only per-config summaries were stored (search_r2/batch_*.pkl: n, t, t_twin, meanR, h1, h2);
no monthly series exist, so the battery cannot run; we summarise the distribution and keep the top rows.
"""
import os, sys, json, math, time
from pathlib import Path
import numpy as np, pandas as pd
os.environ["SURR"] = "1"; os.environ["COSTMODE"] = "data"
FE = Path("~/failed-edges")
sys.path.insert(0, str(FE / "metrics")); sys.path.insert(0, str(FE / "models3d")); sys.path.insert(0, str(FE / "reruns/mega_common"))
from battery import run_battery  # noqa
from report import write_edge, write_variants  # noqa
from lib3d import surface  # noqa
import sweep as S  # noqa
import families as F  # noqa
import detail as Dt  # noqa

def cost_title(Z, CM, what="net"):
    """Data-driven title for a cost-multiplier surface (rows = cost multipliers)."""
    Z = np.asarray(Z, float); pos = np.nanmean(Z > 0) * 100
    allneg = [k for k, row in zip(CM, Z) if np.all(row[np.isfinite(row)] <= 0)]
    k0 = min(allneg) if allneg else None
    return (f"{what} > 0 on {pos:.0f}% of cells; every cell <= 0 from {k0}x cost up" if k0 is not None
            else f"{what} > 0 on {pos:.0f}% of cells; some cell stays positive at every cost level")


def share_title(Z, what):
    Z = np.asarray(Z, float)
    return f"{what} > 0 in {np.nanmean(Z > 0)*100:.0f}% of cells (min {np.nanmin(Z):.3g}, max {np.nanmax(Z):.3g})"


t0 = time.time()
PR = Path("~/Development/algo-scan/protocol_2026-11-08")
cand = json.load(open(PR / "search/CANDIDATE.json"))
S.COSTMODE = "data"; S.LOOK = [168]
P = S.prep()
for s, p in P.items():
    assert (p["mon"] < S.NMO).all(), "bars after 2025 loaded - holdout breach"
    cs = pd.Series(p["c"]); dl = cs.diff()
    up = dl.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); dn = (-dl.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    p["rsi"] = (100 - 100 / (1 + up / dn.replace(0, np.nan))).fillna(50).values
PAIRS = sorted(P); assert PAIRS[cand["pair"]] == "AUDCAD"
p = P["AUDCAD"]; tix = Dt.times_for("AUDCAD")
rr = np.random.default_rng(20261108 + 1)
ZERO = {s: np.zeros(len(q["o"]), np.int64) for s, q in P.items()}
RS = {s: rr.choice(np.array([-1, 1], np.int64), len(q["o"])) for s, q in P.items()}   # same twin draws as search.py
lo, step, legs, tpb, stopm, g, hold = cand["cfg"]


def run(lo, step, legs, tpb, stopm, g, hold, cm=1.0, null=False):
    rs = RS["AUDCAD"] if null else ZERO["AUDCAD"]
    out = Dt.detail_grid(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"], p["dow"],
                         p["gates"][int(g)], lo, 100 - lo, step, int(legs), tpb, stopm, int(hold), rs, p["start"], cm, len(p["o"]), 1)
    ent, ex, side, r, gr, sw, nl = out
    mm = p["mon"][ent]; ok = (mm >= 0) & (mm < S.NMO)
    return pd.DataFrame(dict(pair="AUDCAD", entry_time=tix[ent[ok]], exit_time=tix[ex[ok]], side=side[ok], legs_filled=nl[ok],
                             r_net=r[ok], r_gross=gr[ok], cost_swap_r=sw[ok], mon=mm[ok]))


def nw_t(x, lag=3):
    n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(max(v, 1e-18) / n)


T = run(lo, step, legs, tpb, stopm, g, hold)
e2, r2 = F.grid_sim(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"], p["dow"], p["gates"][int(g)],
                    lo, 100 - lo, step, int(legs), tpb, stopm, int(hold), ZERO["AUDCAD"], p["start"])
mo = np.bincount(T.mon, T.r_net, S.NMO)
rep = dict(n=len(T), n_stored=cand["n"], t=float(nw_t(mo)), t_stored=cand["t"], meanR=float(T.r_net.mean()), meanR_stored=cand["meanR"],
           identical_to_grid_sim=bool(np.allclose(r2[(p["mon"][e2] >= 0) & (p["mon"][e2] < S.NMO)], T.r_net.values)))
print("repro", rep, flush=True)
T["cost_spread_r"] = T.r_gross - T.r_net - T.cost_swap_r       # data mode: observed spread only (no comm/slip priors)
TN = run(lo, step, legs, tpb, stopm, g, hold, null=True)
m = run_battery(T.drop(columns="mon"), risk_pct=0.01, start="2007-01-01", end="2025-12-31", n_trials=20000,
                n_trials_source="20,000 real configs searched in round 1 (protocol_2026-11-08/search.log, CANDIDATE.json N_tested); "
                                "round 2 added 1,000,000 (NO_CANDIDATE.json)", null_trades=TN, label="search r1 candidate AUDCAD grid basket (data cost)")
m["repro_vs_CANDIDATE_json"] = rep
m["notes"].append("swap: data mode charges NO swap (swc=0) although legs are held for days - PROTOCOL_REPORT caveat")
mg = run_battery(T.drop(columns="mon").assign(r_net=T.r_gross), risk_pct=0.01, start="2007-01-01", end="2025-12-31", label="gross")
# variants: cost multipliers x stop (cost surface), parameter perturbations
rows = []
CM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]; STOPS = [4.0, 6.0, 8.0, 10.0, 12.6, 15.0, 20.0]
Zc = np.full((len(CM), len(STOPS)), np.nan)
for i, cm in enumerate(CM):
    for j, st in enumerate(STOPS):
        x = run(lo, step, legs, tpb, st if st != 12.6 else stopm, g, hold, cm=cm)
        Zc[i, j] = x.r_net.mean()
        rows.append(dict(variant_id=f"C{i}{j}", source="new", what=f"cost x{cm} (x observed spread), stop {st} ATR", n_trades=len(x),
                         expectancy_R=x.r_net.mean(), t_nw=nw_t(np.bincount(x.mon, x.r_net, S.NMO))))
surface("mega_grid_search_r1", "surface_cost", STOPS, CM, Zc, "basket stop (ATR)", "cost multiplier (x observed spread)", "net mean R/trade",
        "AUDCAD candidate: " + cost_title(Zc, CM, "mean R"), mark=(12.6, 1.0),
        subtitle="AUDCAD candidate, other params frozen; 2007-2025 only (2026 holdout never loaded); EXPLORATORY")
names = ["lo", "step", "legs", "tpb", "stop", "gate", "hold"]
base = dict(zip(names, cand["cfg"]))
vi = 0
for k in ("lo", "step", "tpb", "stop", "hold"):
    for f in (0.75, 0.9, 1.1, 1.25):
        c = dict(base); c[k] = base[k] * f
        if k == "hold": c[k] = round(c[k])
        x = run(c["lo"], c["step"], c["legs"], c["tpb"], c["stop"], c["gate"], c["hold"])
        rows.append(dict(variant_id=f"O{vi:02d}", source="new", what=f"{k} x{f}", n_trades=len(x), expectancy_R=x.r_net.mean(),
                         t_nw=nw_t(np.bincount(x.mon, x.r_net, S.NMO)))); vi += 1
for lg in (1, 2, 4, 5):
    c = dict(base); x = run(c["lo"], c["step"], lg, c["tpb"], c["stop"], c["gate"], c["hold"])
    rows.append(dict(variant_id=f"O{vi:02d}", source="new", what=f"legs={lg}", n_trades=len(x), expectancy_R=x.r_net.mean(),
                     t_nw=nw_t(np.bincount(x.mon, x.r_net, S.NMO)))); vi += 1
# same rule on the other 18 pairs (per-pair) - NEW
for s in PAIRS:
    if s == "AUDCAD": continue
    q = P[s]; z0 = ZERO[s]
    e_, r_ = F.grid_sim(q["o"], q["h"], q["l"], q["c"], q["atr"], q["rsi"], q["cost"], q["swc"], q["day"], q["dow"], q["gates"][int(g)],
                        lo, 100 - lo, step, int(legs), tpb, stopm, int(hold), z0, q["start"])
    mm = q["mon"][e_]; ok = (mm >= 0) & (mm < S.NMO)
    rows.append(dict(variant_id=f"P_{s}", source="new", what=f"candidate rule on {s}", n_trades=int(ok.sum()), expectancy_R=float(r_[ok].mean()),
                     t_nw=nw_t(np.bincount(mm[ok], r_[ok], S.NMO))))
rows.insert(0, dict(variant_id="E_candidate", source="existing", what="CANDIDATE.json config, AUDCAD, data cost", n_trades=len(T),
                    expectancy_R=T.r_net.mean(), t_nw=rep["t"]))
VV = pd.DataFrame(rows)
write_variants("mega_grid_search_r1", VV)
m["dsr_trials_note"] = f"n_trials 20,000 (round 1). {len(VV)-1} NEW variants run here are reported in variants.csv; with them n = {20000 + len(VV) - 1}"
write_edge("mega_grid_search_r1", m, T.drop(columns="mon"), header="# mega_grid_search_r1: AUDCAD grid candidate, NET at data cost, 2007-2025 (EXPLORATORY; holdout untouched)",
           extra={"candidate": cand["cfg"], "source": "protocol_2026-11-08/search/CANDIDATE.json", "repro": rep}, gross_metrics=mg)
# year x stop x net R/yr surface
yrs = list(range(2007, 2026)); Zy = np.full((len(yrs), len(STOPS)), np.nan)
for j, st in enumerate(STOPS):
    x = run(lo, step, legs, tpb, st if st != 12.6 else stopm, g, hold)
    yy = x.entry_time.dt.year.values
    for i, y in enumerate(yrs):
        Zy[i, j] = x.r_net[yy == y].sum()
surface("mega_grid_search_r1", "surface_time", STOPS, yrs, Zy, "basket stop (ATR)", "year", "net R per year",
        "AUDCAD candidate by year: " + share_title(Zy, "net R"), mark=(12.6, 2016),
        subtitle="AUDCAD candidate at data cost (AUDCAD data start 2011); EXPLORATORY")
# lo x step Sharpe-like surface (t) - neighbourhood
LOS = [14, 17, 20.056, 23, 26]; STEPS = [1.5, 2.0, 2.434, 2.9, 3.4]
Zs = np.full((len(STEPS), len(LOS)), np.nan)
for i, stp in enumerate(STEPS):
    for j, l_ in enumerate(LOS):
        x = run(l_, stp, legs, tpb, stopm, g, hold)
        mo_ = np.bincount(x.mon, x.r_net, S.NMO); Zs[i, j] = mo_.mean() / mo_.std(ddof=1) * math.sqrt(12) if mo_.std() > 0 else np.nan
surface("mega_grid_search_r1", "surface_sharpe", LOS, STEPS, Zs, "RSI trigger lo (hi = 100 - lo)", "leg step (ATR)", "net Sharpe (ann.)",
        "Candidate neighbourhood: " + share_title(Zs, "net Sharpe"),
        mark=(20.056, 2.434), subtitle="AUDCAD, data cost, 2011-2025; EXPLORATORY")

# ---- round 2 summary (period-level series not stored)
R2 = pd.concat([pd.read_pickle(f) for f in sorted((PR / "search_r2").glob("batch_*.pkl"))], ignore_index=True)
summ = dict(n_configs=len(R2), t_max=float(R2.t.max()), t_diff_max=float(R2.t_diff.max()), t_diff_median=float(R2.t_diff.median()),
            share_meanR_pos=float((R2.meanR > 0).mean()), share_both_halves_pos=float(((R2.h1 > 0) & (R2.h2 > 0)).mean()),
            n_t_gt_5_33=int((R2.t > 5.33).sum()), n_tdiff_gt_5_33=int((R2.t_diff > 5.33).sum()), bar="5.33 (NO_CANDIDATE.json)")
top = R2.sort_values("t_diff", ascending=False).head(2000).copy()
top["cfg"] = top.cfg.astype(str)
d2 = FE / "metrics/mega_grid_search_r2"; d2.mkdir(parents=True, exist_ok=True)
top.to_csv(d2 / "variants_top2000_by_t_diff.csv", index=False)
(d2 / "metrics.json").write_text(json.dumps(dict(level="config summaries only (no monthly/trade series stored)", **summ), indent=1))
(d2 / "metrics.md").write_text("# mega_grid_search_r2: open search round 2 (1,000,000 configs) - summary only\n\n"
                               "Battery not computable: `search_r2/batch_*.pkl` hold per-config n, t, t_twin, t_diff, meanR, h1, h2 only.\n\n"
                               "| Metric | Value |\n|---|---|\n" + "\n".join(f"| {k} | {v} |" for k, v in summ.items()) + "\n")
json.dump(dict(repro=rep, r2=summ, runtime_s=time.time() - t0), open(FE / "reruns/mega_grid_search_r1/analysis_summary.json", "w"), indent=1, default=float)
print("done", time.time() - t0, summ, flush=True)
