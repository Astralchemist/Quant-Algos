"""Battery + variants + 3D for H1 FX carry and H2 index/commodity trend (fxcarry_indextrend.py, run #48).
Uses the copied script's definitions; FX data < 2026 (script already cuts the 3 CAD pairs; holdout_mp pairs end 2025).
Variants beyond the pre-registered H1/H2 rules are EXPLORATORY (seen data).
Writes metrics/fx_carry and metrics/index_trend, models3d/fx_carry and models3d/index_trend."""
import sys, itertools, time
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "fxcarry_indextrend.py", 'print("=== PRE-REGISTERED')
fred, run_asset, weekly_last = L["fred"], L["run_asset"], L["weekly_last"]
R = {c: fred(i) for c, i in L["RATE"].items()}
FX = L["fx"]()
for p, (c, sp) in list(FX.items()):
    FX[p] = (c[c.index < "2026-01-01"], sp)
TV, CAP, START = 0.10, 4.0, "2008-01-01"


def reb_mask(idx, reb):
    if reb == "D":
        return pd.Series(True, index=idx)
    per = idx.to_period(reb)
    return pd.Series(idx, index=idx).groupby(per).transform("max") == idx


def carry_w(close, lag, thr, volw, reb, sizing):
    p = close.name
    b, q = p[:3], p[3:]
    dm = (R[b] - R[q]).dropna(); dm.index = dm.index.to_period("M") + lag
    diff = pd.Series(dm.reindex(close.index.to_period("M")).values, index=close.index)
    s = np.sign(diff).where(diff.abs() >= thr, 0.0)
    if sizing == "voltarget":
        sig = np.log(close).diff().rolling(volw).std() * np.sqrt(252)
        w = (s * TV / sig).clip(-CAP, CAP)
    else:
        w = s.where(np.log(close).diff().rolling(volw).count() >= volw)
    return w.where(reb_mask(close.index, reb)).dropna(), diff / 100 / 252


def asset_parts(close, wreb, spread_frac, acc):
    g_all = run_asset(close, wreb, 0.0, acc)
    g_px = run_asset(close, wreb, 0.0, None)
    n1 = run_asset(close, wreb, spread_frac, acc)
    return pd.DataFrame({"price": g_px, "accrual": g_all - g_px, "cost": g_all - n1})


def pool(P, dirn, cm, part="net"):
    cols = []
    for k, df in P.items():
        if part == "net":
            x = dirn * (df.price + df.accrual) - cm * df.cost
        else:
            x = dirn * df[part]
        cols.append(x.rename(k))
    return pd.concat(cols, axis=1, sort=True).mean(axis=1).dropna()


COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
# ============================ H1 FX carry ============================
LAGS, THRS, VOLWS, REBS, SZ = [1, 2, 3], [0.0, 0.25, 0.5, 1.0], [20, 60, 120], ["W", "M"], ["voltarget", "fixed1x"]
rows, mst, yst, SEL = [], {}, {}, None
for lag, thr, vw, reb, sz in itertools.product(LAGS, THRS, VOLWS, REBS, SZ):
    P = {}
    for p, (close, sp) in FX.items():
        cl = close.rename(p)
        w, acc = carry_w(cl, lag, thr, vw, reb, sz)
        P[p] = asset_parts(cl, w, sp / cl, acc)
    if (lag, thr, vw, reb, sz) == (2, 0.25, 60, "W", "voltarget"):
        SEL = P
    for dirn, cm in itertools.product((1, -1), COSTM):
        d = pool(P, dirn, cm); mo = to_month(d)
        vid = f"lag{lag}_thr{thr}_vw{vw}_{reb}_{sz}_{'carry' if dirn > 0 else 'anti'}_c{cm}"
        ex = (lag, thr, vw, reb, sz, dirn) == (2, 0.25, 60, "W", "voltarget", 1) and cm in (0.0, 1.0)
        rows.append({"variant": vid, "rate_lag_m": lag, "threshold_pct": thr, "volw": vw, "rebalance": reb, "sizing": sz,
                     "direction": "carry" if dirn > 0 else "anti", "cost_mult": cm, "source": "existing" if ex else "new",
                     "ann_pct": float(d.mean() * 252 * 100), "sharpe_ann_monthly": B.sharpe(mo.to_numpy()),
                     "mean_monthly_pct": float(mo.mean() * 100), "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0],
                     "max_dd_pct": B.max_drawdown_pct(mo.to_numpy()) * 100,
                     "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
        if cm == 1.0:
            mst[vid] = mo
        if (vw, reb, sz, dirn, cm) == (60, "W", "voltarget", 1, 1.0) and lag == 2:
            yst[thr] = mo.groupby(mo.index.year).sum()
    print("fxc", lag, thr, vw, reb, sz, f"{time.time()-T0:.0f}s", flush=True)
V = pd.DataFrame(rows); N = len(V)
M1 = pd.concat(mst, axis=1).fillna(0.0)
tsr = V.loc[(V.cost_mult == 1.0) & (V.direction == "carry"), "sharpe_ann_monthly"].to_numpy() / np.sqrt(12)
d = pool(SEL, 1, 1.0); dg = pool(SEL, 1, 0.0); da = pool(SEL, -1, 1.0)
rng = np.random.default_rng(20261108)
CW = {p: carry_w(FX[p][0].rename(p), 2, 0.25, 60, "W", "voltarget")[0] for p in FX}
nulls = []
for _ in range(200):
    sh = {k: pd.Series(np.roll(v.values, int(rng.integers(26, max(27, len(v) - 26)))), index=v.index) for k, v in CW.items()}
    Pn = {p: asset_parts(FX[p][0].rename(p), sh[p], FX[p][1] / FX[p][0], carry_w(FX[p][0].rename(p), 2, 0.25, 60, "W", "voltarget")[1]) for p in FX}
    nulls.append(pool(Pn, 1, 1.0).mean() * 252 * 100)
m = battery_periods(to_month(d), d, label="H1 FX carry (prereg), NET of observed spread",
                    n_trials=N, trials_src=f"1 pre-registered H1 rule (PREREGISTERED_fxcarry_indextrend.md) + {N-1} variants here",
                    trial_sharpes=tsr, grid=M1.to_numpy(), null_monthly=to_month(da), scram=nulls, scram_val=float(d.mean() * 252 * 100),
                    scram_name="timing null: 200 circular shifts of weekly carry weights (seed 20261108), %/yr; null_twin = anti-carry")
m["cost_breakdown_mean_daily_pct"] = {"price": float(pool(SEL, 1, 0, "price").mean() * 100),
                                      "rate_accrual": float(pool(SEL, 1, 0, "accrual").mean() * 100),
                                      "spread": float(-pool(SEL, 1, 0, "cost").mean() * 100)}
m["breakeven_cost_multiplier"] = float(dg.mean() / (dg.mean() - d.mean())) if dg.mean() > d.mean() else None
m["notes"].append("unit: fraction of capital, 10% vol target per pair; FX swap = FRED 3m rate differential (as prereg)")
g = battery_periods(to_month(dg), dg, label="H1 FX carry, GROSS (no spread)")
write_edge("fx_carry", m, None, gross_metrics=g, extra={
    "ledger headline": "H1 total -0.01 %/yr t -0.01; accrual +1.61, price -1.62 %/yr (fxcarry_indextrend.out; RUNS.md #48)",
    "label": "prereg H1 = confirmatory FAIL; variants EXPLORATORY (seen data)"})
pd.DataFrame({"date": d.index, "net": d.values, "gross": dg.reindex(d.index).values}).to_csv(ROOT / "metrics/fx_carry/daily_returns.csv", index=False)
V.to_csv(ROOT / "metrics/fx_carry/variants.csv", index=False)
print("FXC sharpe", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)
b = V[(V.direction == "carry") & (V.cost_mult == 1.0) & (V.sizing == "voltarget") & (V.rebalance == "W")]
for vw_fix in [60]:
    Z = np.array([[b[(b.rate_lag_m == lg) & (b.threshold_pct == t) & (b.volw == vw_fix)].sharpe_ann_monthly.iloc[0] for t in THRS] for lg in LAGS])
surface("fx_carry", "surface_threshold_x_ratelag_sharpe", THRS, LAGS, Z, "rate-gap threshold (% p.a.)", "rate lag (months)",
        "net Sharpe (ann.)", f"FX carry: {describe_surface(Z, (1, 1), 'Sharpe')}; max {np.nanmax(Z):.2f}", mark=(0.25, 2),
        subtitle="EXPLORATORY (seen data). vol window 60, weekly, 10% vol target, spread 1x")
c = V[(V.direction == "carry") & (V.sizing == "voltarget") & (V.rebalance == "W") & (V.volw == 60) & (V.rate_lag_m == 2)]
Zc = np.array([[c[(c.threshold_pct == t) & (c.cost_mult == cm)].mean_monthly_pct.iloc[0] for t in THRS] for cm in COSTM])
surface("fx_carry", "cost_x_threshold_meanret", THRS, COSTM, Zc, "rate-gap threshold (% p.a.)", "spread multiplier",
        "net mean monthly return (%)", "FX carry: ~zero even at zero cost - price moves cancel the rate accrual",
        mark=(0.25, 1.0), subtitle="EXPLORATORY. Zero plane drawn")
yrs = sorted(yst[0.25].index)
Zt = np.array([[yst[t].get(y, np.nan) * 100 for t in THRS] for y in yrs])
surface("fx_carry", "time_year_x_threshold_return", THRS, yrs, Zt, "rate-gap threshold (% p.a.)", "year", "net return (%)",
        "FX carry by year: alternating signs, no regime where it pays steadily", mark=(0.25, yrs[0]),
        subtitle="EXPLORATORY. lag 2, vw 60, weekly, spread 1x")

# ============================ H2 index / commodity trend ============================
IDX = {"NASDAQCOM": "INDEX", "NIKKEI225": "INDEX", "SP500": "INDEX", "DJIA": "INDEX",
       "DCOILBRENTEU": "COMMODITY", "DCOILWTICO": "COMMODITY", "DHHNGSP": "COMMODITY"}   # copied from fxcarry_indextrend.py
CST = {"INDEX": 0.0002, "COMMODITY": 0.0005}                                             # copied (PRIOR costs)
S = {k: fred(k) for k in IDX}
LBS = {"21-63-252": (21, 63, 252), "21": (21,), "63": (63,), "126": (126,), "252": (252,), "63-252": (63, 252),
       "10-21-63": (10, 21, 63), "21-63-126-252": (21, 63, 126, 252)}
VOLW2 = [20, 60, 120]; REB2 = ["W", "D", "M"]; UNI = {"all": ("INDEX", "COMMODITY"), "INDEX": ("INDEX",), "COMMODITY": ("COMMODITY",)}


def tw(close, lbs, volw, reb, sz):
    pos = close[close > 0]
    lr = np.log(pos).diff()
    s = sum(np.sign(np.log(pos / pos.shift(k))) for k in lbs) / len(lbs)
    if sz == "voltarget":
        w = (s * TV / (lr.rolling(volw).std() * np.sqrt(252))).clip(-CAP, CAP)
    else:
        w = s.where(lr.rolling(volw).count() >= volw)
    w = w.reindex(close.index).ffill()
    return w.where(reb_mask(close.index, reb)).dropna()


def it_daily(P, uni, dirn, cm):
    by = {}
    for k, cls in IDX.items():
        if cls not in UNI[uni]:
            continue
        x = dirn * P[k].price - cm * P[k].cost
        by.setdefault(cls, []).append(x.rename(k))
    cmn = {c: pd.concat(v, axis=1, sort=True).mean(axis=1) for c, v in by.items()}
    return pd.concat(cmn, axis=1, sort=True).mean(axis=1).dropna()


rows2, mst2, yst2, SEL2 = [], {}, {}, None
for lbn, vw, reb, sz in itertools.product(LBS, VOLW2, REB2, ["voltarget", "fixed1x"]):
    P = {}
    for k, cls in IDX.items():
        w = tw(S[k], LBS[lbn], vw, reb, sz)
        g = run_asset(S[k], w, 0.0); n = run_asset(S[k], w, CST[cls])
        P[k] = pd.DataFrame({"price": g, "cost": g - n})
    if (lbn, vw, reb, sz) == ("21-63-252", 60, "W", "voltarget"):
        SEL2 = P
    for uni, dirn, cm in itertools.product(UNI, (1, -1), COSTM):
        d2 = it_daily(P, uni, dirn, cm); mo = to_month(d2)
        vid = f"lb{lbn}_vw{vw}_{reb}_{sz}_{uni}_{'trend' if dirn > 0 else 'flip'}_c{cm}"
        ex = (lbn, vw, reb, sz, dirn) == ("21-63-252", 60, "W", "voltarget", 1) and cm in (0.0, 1.0)
        rows2.append({"variant": vid, "lookbacks": lbn, "volw": vw, "rebalance": reb, "sizing": sz, "universe": uni,
                      "direction": "trend" if dirn > 0 else "flip", "cost_mult": cm, "source": "existing" if ex else "new",
                      "ann_pct": float(d2.mean() * 252 * 100), "sharpe_ann_monthly": B.sharpe(mo.to_numpy()),
                      "mean_monthly_pct": float(mo.mean() * 100), "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0],
                      "max_dd_pct": B.max_drawdown_pct(mo.to_numpy()) * 100,
                      "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
        if cm == 1.0:
            mst2[vid] = mo
        if (vw, reb, sz, uni, dirn, cm) == (60, "W", "voltarget", "all", 1, 1.0):
            yst2[lbn] = mo.groupby(mo.index.year).sum()
    print("idx", lbn, vw, reb, sz, f"{time.time()-T0:.0f}s", flush=True)
V2 = pd.DataFrame(rows2); N2 = len(V2)
M2 = pd.concat(mst2, axis=1).fillna(0.0)
tsr2 = V2.loc[(V2.cost_mult == 1.0) & (V2.direction == "trend"), "sharpe_ann_monthly"].to_numpy() / np.sqrt(12)
d = it_daily(SEL2, "all", 1, 1.0); dg = it_daily(SEL2, "all", 1, 0.0); df_ = it_daily(SEL2, "all", -1, 1.0)
TW = {k: tw(S[k], (21, 63, 252), 60, "W", "voltarget") for k in IDX}
nulls = []
for _ in range(200):
    sh = {k: pd.Series(np.roll(v.values, int(rng.integers(26, max(27, len(v) - 26)))), index=v.index) for k, v in TW.items()}
    Pn = {}
    for k, cls in IDX.items():
        g_ = run_asset(S[k], sh[k], 0.0); n_ = run_asset(S[k], sh[k], CST[cls]); Pn[k] = pd.DataFrame({"price": g_, "cost": g_ - n_})
    nulls.append(it_daily(Pn, "all", 1, 1.0).mean() * 252 * 100)
m = battery_periods(to_month(d), d, label="H2 index+commodity trend (prereg), NET (PRIOR costs 2/5 bp)",
                    n_trials=N2, trials_src=f"1 pre-registered H2 rule + {N2-1} variants here (reruns/fx_carry/VARIANTS.md, H2 section)",
                    trial_sharpes=tsr2, grid=M2.to_numpy(), null_monthly=to_month(df_), scram=nulls, scram_val=float(d.mean() * 252 * 100),
                    scram_name="timing null: 200 circular shifts (seed 20261108, drawn after the H1 null), %/yr; null_twin = sign flip")
m["breakeven_cost_multiplier"] = float(dg.mean() / (dg.mean() - d.mean())) if dg.mean() > d.mean() else None
m["notes"].append("unit: fraction of capital, 10% vol target per instrument; FRED daily closes; no roll/financing cost modelled")
g = battery_periods(to_month(dg), dg, label="H2 index+commodity trend, GROSS")
write_edge("index_trend", m, None, gross_metrics=g, extra={
    "ledger headline": "H2 +1.11 %/yr t 0.98; timing-null median +1.69, 95th +3.45 (fxcarry_indextrend.out; RUNS.md #48)",
    "label": "prereg H2 = confirmatory FAIL; variants EXPLORATORY (seen data)"})
pd.DataFrame({"date": d.index, "net": d.values, "gross": dg.reindex(d.index).values}).to_csv(ROOT / "metrics/index_trend/daily_returns.csv", index=False)
V2.to_csv(ROOT / "metrics/index_trend/variants.csv", index=False)
print("IDX sharpe", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)
lbl = list(LBS)
b = V2[(V2.universe == "all") & (V2.direction == "trend") & (V2.cost_mult == 1.0) & (V2.sizing == "voltarget")]
Z = np.array([[b[(b.lookbacks == lb) & (b.volw == vw) & (b.rebalance == "W")].sharpe_ann_monthly.iloc[0] for lb in lbl] for vw in VOLW2])
surface("index_trend", "surface_lookback_x_volwindow_sharpe", lbl, VOLW2, Z, "lookback set (days)", "vol window (days)",
        "net Sharpe (ann.)", f"Index/commodity trend: {describe_surface(Z, (1, 0), 'Sharpe')}; below the long-drift timing null",
        mark=("21-63-252", 60), x_is_cat=True, subtitle="EXPLORATORY (seen data). weekly, all classes, PRIOR cost 1x")
c = V2[(V2.universe == "all") & (V2.direction == "trend") & (V2.sizing == "voltarget") & (V2.volw == 60) & (V2.rebalance == "W")]
Zc = np.array([[c[(c.lookbacks == lb) & (c.cost_mult == cm)].mean_monthly_pct.iloc[0] for lb in lbl] for cm in COSTM])
surface("index_trend", "cost_x_lookback_meanret", lbl, COSTM, Zc, "lookback set (days)", "cost multiplier",
        "net mean monthly return (%)", "Index trend: cost is not the problem; the small positive is drift exposure",
        mark=("21-63-252", 1.0), x_is_cat=True, subtitle="EXPLORATORY. Zero plane drawn")
yrs = sorted(yst2["21-63-252"].index)
Zt = np.array([[yst2[lb].get(y, np.nan) * 100 for lb in lbl] for y in yrs])
surface("index_trend", "time_year_x_lookback_return", lbl, yrs, Zt, "lookback set (days)", "year", "net return (%)",
        "Index trend by year: a few crash years (2008, 2020, 2022) carry everything", mark=("21-63-252", yrs[0]), x_is_cat=True,
        subtitle="EXPLORATORY. all classes, weekly, vol target")
print("done", N, N2, f"{time.time()-T0:.0f}s")
