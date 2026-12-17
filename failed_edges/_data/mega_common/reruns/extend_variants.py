"""failed-edges fork A: NEW (EXPLORATORY, seen data) variants for the mega-sweep families + cost surface.

Usage: SURR=1 python3 extend_variants.py <family> [n_lhs]
Writes reruns/<family>/new_variants.csv (+ new_variants_MO.npz, gitignored) and the cost-multiplier 3D surface.
Variant groups (ids):
  C*  cost multiplier {0,0.5,1,1.5,2,3} x main parameter, other params at the selected config (cost surface)
  O*  one-factor-at-a-time around the selected config: finer main grid, finer 2nd grid, direction flip,
      entry mode (limit / stop at 0.1/0.25/0.5 ATR), z-exit off, session (4 x 6h server-time buckets),
      ATR/price regime quintile (vs the pair's own trailing 1y), [grid: flip, finer step/legs/tpb/stop/hold]
  P*  per-pair split of the selected config (19 pairs, pooled = the selected row)
  W*  vol-targeted sizing of the selected config (weight = trailing-1y median ATR% / ATR% at entry, clip 0.25..2)
  L*  Latin-hypercube sample of the extended space (each with its own random-direction twin)
Every row: monthly R 2007-01..2025-12, n trades, gross R, twin mean R.
"""
import os, sys, time, math, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from scipy.stats import qmc

os.environ.setdefault("SURR", "1")
FE = Path("~/failed-edges")
sys.path.insert(0, str(FE / "metrics")); sys.path.insert(0, str(FE / "models3d")); sys.path.insert(0, str(FE / "reruns/mega_common"))
from lib3d import surface  # noqa
import sweep as S  # noqa
import detail as Dt  # noqa

AS = Path("~/Development/algo-scan")
FAM = sys.argv[1]
NLHS = min(int(sys.argv[2]) if len(sys.argv) > 2 else 3000, int(os.environ.get("FE_NLHS_CAP", 3000)))  # capped 2026-11-12: 1-slot regime
NMO = 228; M0 = np.datetime64("2007-01", "M")
months = pd.period_range("2007-01", periods=NMO, freq="M"); yr = months.year.values
RAW = {"mega_zscore": "sweep_raw.npz", "mega_zscore_sweep2": "sweep2_raw.npz", "mega_grid": "grid_raw.npz"}[FAM]
COLS = {"mega_zscore": ["L", "ez", "xz", "sl", "hold", "be", "tp", "gate", "dir"],
        "mega_zscore_sweep2": ["L", "ez", "xz", "sl", "hold", "be", "tp", "ptp", "trail", "gate", "dir"],
        "mega_grid": ["rsi_i", "step", "legs", "tpb", "stop", "gate", "hold"]}[FAM]
LOOKX = [12, 24, 36, 48, 72, 96, 120, 168, 240, 336, 504, 720, 1000]
t0 = time.time()


def nw_t(x, lag=3):
    n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(max(v, 1e-18) / n)


# ---- selected config: same rule as grid_analysis.py
z = np.load(AS / "mega_sweep" / RAW)
MO0, NM0, CFG0, NUL0 = z["MO"].astype(float), z["NM"].astype(float), z["cfg"], z["null"].astype(bool)
act = NM0.sum(0) > 0; disc = (yr <= 2016) & act
X = MO0[:, disc]; n = X.shape[1]; mu = X.mean(1, keepdims=True); e = X - mu; v = (e * e).mean(1)
for l in range(1, 4):
    v += 2 * (1 - l / 4) * (e[:, l:] * e[:, :-l]).mean(1) * (n - l) / n
td = mu[:, 0] / np.sqrt(np.maximum(v, 1e-18) / n)
elig = ~NUL0 & (NM0[:, yr <= 2016].sum(1) >= 100)
sel = int(np.flatnonzero(elig)[np.argmax(td[elig])])
SEL = dict(zip(COLS, CFG0[sel].tolist()))
print("selected", SEL, flush=True)
del MO0, NM0, X, e

# ---- prep (prior cost) + extra arrays
S.COSTMODE = "prior"
S.LOOK = LOOKX if FAM != "mega_grid" else [168]
P = S.prep()
rng0 = np.random.default_rng(20261112)
for s, p in P.items():
    tix = Dt.times_for(s)
    p["hourb"] = (tix.hour.values // 6).astype(np.int64)                  # 0:00-05, 1:06-11, 2:12-17, 3:18-23 (server)
    ap = pd.Series(p["atr"] / p["c"])
    rk = ap.rolling(24 * 260, min_periods=24 * 60).rank(pct=True)
    p["regb"] = np.nan_to_num(np.floor(rk.values * 5 - 1e-9), nan=-1).astype(np.int64)  # 0..4 quintile, -1 unknown
    med = ap.rolling(24 * 260, min_periods=24 * 60).median().shift(1)
    p["vw"] = np.clip((med / ap).fillna(1.0).values, 0.25, 2.0)
    p["rs"] = rng0.choice(np.array([-1, 1], np.int64), len(p["o"]))
    p["z0"] = np.zeros(len(p["o"]), np.int64)
    if FAM == "mega_grid":
        cs = pd.Series(p["c"]); dl = cs.diff()
        up = dl.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); dn = (-dl.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
        p["rsi"] = (100 - 100 / (1 + up / dn.replace(0, np.nan))).fillna(50).values
PAIRS = sorted(P)
print(f"prepped {len(P)} pairs {time.time()-t0:.0f}s", flush=True)


def run(c, null=False, pairs=None, weight=False):
    """c: dict of engine params. Returns monthly R (228), n, gross sum."""
    mo = np.zeros(NMO); nm = 0; gs = 0.0
    for s in (pairs or PAIRS):
        p = P[s]; rs = p["rs"] if null else p["z0"]
        if FAM == "mega_grid":
            ent, ex, side, r, g, sw, nl = Dt.detail_grid(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"],
                                                         p["dow"], p["gates"][int(c["gate"])], c["lo"], 100 - c["lo"], c["step"], int(c["legs"]),
                                                         c["tpb"], c["stop"], int(c["hold"]), rs, p["start"], c.get("cmult", 1.0), len(p["o"]),
                                                         int(c.get("flip", 1)))
        else:
            L = int(c["L"])
            if L not in p["z"]:
                cc = pd.Series(p["c"]); mu_ = cc.rolling(L).mean(); sd_ = cc.rolling(L).std()
                p["z"][L] = ((cc - mu_) / sd_.where(sd_ > 0)).fillna(0).values
            ent, ex, side, r, g = Dt.sim_x(p["o"], p["h"], p["l"], p["c"], p["z"][L], p["atr"], p["cost"], p["swc"], p["day"], p["dow"],
                                           p["gates"][int(c["gate"])], p["hourb"], p["regb"], c["ez"], c["xz"], c["sl"], int(c["hold"]),
                                           c["be"], c["tp"], c.get("ptp", 0.0), c.get("trail", 0.0), int(c["dir"]), rs, p["start"],
                                           int(c.get("emode", 0)), c.get("lim", 0.0), bool(c.get("zexit", 1)), int(c.get("sess", -1)),
                                           int(c.get("reg", -1)), c.get("cmult", 1.0), len(p["o"]))
        if weight:
            w = p["vw"][ent]; r = r * w; g = g * w
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < NMO)
        mo += np.bincount(mm[ok], r[ok], NMO); nm += int(ok.sum()); gs += float(g[ok].sum())
    return mo, nm, gs


def base_engine():
    if FAM == "mega_grid":
        import families as F
        c = dict(SEL); c["lo"] = F.G_RSI[int(SEL["rsi_i"])][0]
        return c
    c = dict(SEL)
    c.setdefault("ptp", 0.0); c.setdefault("trail", 0.0)
    return c


B = base_engine()
rows = []; MOs = []


def add(vid, what, c, null_twin=True, **kw):
    mo, nm, gs = run(c, **kw)
    mon, _, _ = run(c, null=True, **{k: v for k, v in kw.items()}) if null_twin else (None, 0, 0)
    sdv = mo.std(ddof=1)
    act_ = (yr <= 2016)
    row = dict(variant_id=vid, source="new", what=what, **{k: c.get(k) for k in sorted(c)},
               n_trades=nm, sum_R=mo.sum(), expectancy_R=mo.sum() / max(nm, 1), gross_expectancy_R=gs / max(nm, 1),
               sharpe_ann_monthly=(mo.mean() / sdv * math.sqrt(12)) if sdv > 0 else np.nan,
               max_dd_R=float((np.cumsum(mo) - np.maximum.accumulate(np.maximum(np.cumsum(mo), 0))).min()),
               pct_positive_years=float((pd.Series(mo).groupby(yr).sum() > 0).mean() * 100),
               disc_nw_t=nw_t(mo[act_]), first_half_sum_R=mo[yr <= 2016].sum(), second_half_sum_R=mo[yr >= 2017].sum(),
               null_twin_sum_R=(mon.sum() if mon is not None else np.nan))
    rows.append(row); MOs.append(mo)
    return row


# --- C: cost multiplier x main parameter (surface)
MAIN = "step" if FAM == "mega_grid" else "L"
main_vals = ([0.5, 1.0, 1.5] + [0.25, 0.75, 2.0, 3.0]) if FAM == "mega_grid" else [24, 48, 96, 168, 336, 504, 720]
main_vals = sorted(set(main_vals))
CM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
Zc = np.full((len(CM), len(main_vals)), np.nan)
for i, cm in enumerate(CM):
    for j, mv in enumerate(main_vals):
        c = dict(B); c[MAIN] = mv; c["cmult"] = cm
        r = add(f"C{i}{j:02d}", f"cost x{cm}, {MAIN}={mv}", c, null_twin=False)
        Zc[i, j] = r["expectancy_R"]
print(f"cost grid done {time.time()-t0:.0f}s", flush=True)
be_cells = np.mean(Zc > 0)
surface(FAM, "surface_cost", main_vals, CM, Zc, MAIN, "cost multiplier (x worst-case prior)", "net mean R/trade",
        f"Cost x {MAIN}: mean R > 0 on {be_cells*100:.0f}% of cells" + (" - only at zero cost" if (Zc[1:] <= 0).all() else ""),
        mark=(SEL[MAIN] if SEL[MAIN] in main_vals else main_vals[0], 1.0), zero_plane=True,
        subtitle="other params at the selected config; 1x = frozen worst-case cost (2x spread, 2x comm, 0.5 pip slip/side, 2x swap); EXPLORATORY")

# --- O: one-factor-at-a-time
oi = 0
def ofat(what, **chg):
    global oi
    c = dict(B); c.update(chg); add(f"O{oi:03d}", what, c); oi += 1

if FAM == "mega_grid":
    for v in [10, 15, 20, 25, 30, 35, 40]: ofat(f"rsi lo={v}", lo=float(v))
    for v in [0.2, 0.35, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]: ofat(f"step={v}", step=v)
    for v in [1, 2, 3, 4, 5, 6, 8, 10, 12]: ofat(f"legs={v}", legs=float(v))
    for v in [0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0]: ofat(f"tpb={v}", tpb=v)
    for v in [2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 16.0, 20.0]: ofat(f"stop={v}", stop=v)
    for v in [12, 24, 48, 72, 120, 168, 240, 360, 480, 600]: ofat(f"hold={v}", hold=float(v))
    for g in [0, 1, 2]: ofat(f"gate={g}", gate=float(g))
    ofat("direction flipped (follow the RSI extreme)", flip=-1)
else:
    for L in LOOKX: ofat(f"L={L}", L=float(L))
    for ez in np.arange(0.75, 4.01, 0.25): ofat(f"ez={ez:.2f}", ez=float(ez))
    for xz in [0.0, 0.25, 0.5, 0.75, 1.0, 1.5]: ofat(f"xz={xz}", xz=xz)
    for sl in [1.0, 1.5, 2.0, 2.5, 3.5, 5.0, 6.5, 8.0]: ofat(f"sl={sl}", sl=sl)
    for hd in [6, 12, 24, 36, 48, 72, 120, 168, 240, 336, 500]: ofat(f"hold={hd}", hold=float(hd))
    for be in [0.0, 0.25, 0.5, 0.75, 1.0, 1.5]: ofat(f"be={be}", be=be)
    for tp in [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0]: ofat(f"tp={tp}", tp=tp)
    for ptp in [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]: ofat(f"partial TP at {ptp}R", ptp=ptp)
    for tr in [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]: ofat(f"trail {tr}R", trail=tr)
    for g in [0, 1, 2]: ofat(f"gate={g}", gate=float(g))
    ofat("direction flipped", dir=-SEL["dir"])
    for em in (1, 2):
        for lim in (0.1, 0.25, 0.5): ofat(f"entry {'limit' if em == 1 else 'stop'} {lim} ATR", emode=em, lim=lim)
    ofat("z-exit off (SL/TP/time only)", zexit=0)
    for sb in range(4): ofat(f"session bucket {sb} (server hours {sb*6:02d}-{sb*6+5:02d})", sess=sb)
    for rb in range(5): ofat(f"ATR/price regime quintile {rb}", reg=rb)
print(f"OFAT {oi} done {time.time()-t0:.0f}s", flush=True)

# --- P: per pair, W: vol-targeted sizing
for i, s in enumerate(PAIRS):
    add(f"P{i:02d}", f"selected config on {s} only", B, pairs=[s])
add("W00", "selected config, vol-targeted sizing (weight = trailing median ATR% / ATR% at entry, clip 0.25-2)", B, weight=True)

# --- L: Latin hypercube over the extended space
d = {"mega_grid": 7, "mega_zscore": 13, "mega_zscore_sweep2": 15}[FAM]
U = qmc.LatinHypercube(d=d, seed=20261112).random(NLHS)
for i, u in enumerate(U):
    if FAM == "mega_grid":
        c = dict(lo=10 + 30 * u[0], step=0.2 + 2.8 * u[1], legs=float(1 + int(u[2] * 12)), tpb=0.05 + 1.95 * u[3],
                 stop=1.5 + 18.5 * u[4], gate=float(int(u[5] * 3)), hold=float(12 + int(u[6] * 589)), flip=1, cmult=1.0)
        if i % 2: c["flip"] = -1
    else:
        c = dict(L=float(LOOKX[int(u[0] * len(LOOKX))]), ez=0.75 + 3.25 * u[1], xz=1.5 * u[2], sl=1 + 7 * u[3],
                 hold=float(6 + int(u[4] * 495)), be=(0.0 if u[5] < 0.5 else 0.3 + 2.4 * (u[5] - 0.5)),
                 tp=(0.0 if u[6] < 0.5 else 0.5 + 7 * (u[6] - 0.5)), gate=float(int(u[7] * 3)), dir=(1 if u[8] < 0.5 else -1),
                 emode=int(u[9] * 3), lim=0.5 * u[10], sess=int(u[11] * 5) - 1, reg=int(u[12] * 6) - 1, zexit=1)
        if FAM == "mega_zscore_sweep2":
            c["ptp"] = 0.0 if u[13] < 0.4 else 0.25 + 3 * (u[13] - 0.4); c["trail"] = 0.0 if u[14] < 0.4 else 0.25 + 3 * (u[14] - 0.4)
    add(f"L{i:05d}", "LHS", c)
    if i % 500 == 0:
        print(f"  LHS {i}/{NLHS} {time.time()-t0:.0f}s", flush=True)

out = FE / "reruns" / FAM
df = pd.DataFrame(rows)
df.to_csv(out / "new_variants.csv", index=False)
np.savez_compressed(out / "new_variants_MO.npz", MO=np.array(MOs, np.float32), ids=df.variant_id.values.astype(str))
json.dump({"selected": SEL, "n_new": len(df), "n_lhs": NLHS, "runtime_s": time.time() - t0, "cost_grid": Zc.tolist(),
           "main_vals": main_vals, "cost_mults": CM}, open(out / "new_variants_summary.json", "w"), indent=1, default=float)
print(f"done {len(df)} new variants in {time.time()-t0:.0f}s", flush=True)
