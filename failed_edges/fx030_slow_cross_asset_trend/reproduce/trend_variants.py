"""Battery + variants + 3D for the pre-registered slow cross-asset trend (trend.py, run #44).
Uses the COPIED trend.py definitions (run block not executed). EXPLORATORY (seen data) for every
variant other than the pre-registered rule.  FX and gold are cut to < 2026-01-01 here (task rule);
crypto ends 2026-11-07 as in the source.  The reproduction of the original (gold to 2026-11-03) is trend_repro.out.
"""
import sys, json, itertools, time
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "trend.py", "# ---------------- run ----------------")
A = L["load_fx_gold"](); A.update(L["load_crypto"]())
CUT = pd.Timestamp("2026-01-01")
for k, (cls, close, sp, fu) in list(A.items()):
    if cls in ("FX", "GOLD"):
        A[k] = (cls, close[close.index < CUT], sp, fu)

LBS = {"21-63-252": (21, 63, 252), "21": (21,), "63": (63,), "126": (126,), "252": (252,),
       "63-252": (63, 252), "10-21-63": (10, 21, 63), "21-63-126-252": (21, 63, 126, 252)}
VOLWS = [20, 60, 120]
REBS = ["W", "D", "M"]
SIZING = ["voltarget", "fixed1x"]
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
UNIV = {"all": ("FX", "GOLD", "CRYPTO"), "FX": ("FX",), "GOLD": ("GOLD",), "CRYPTO": ("CRYPTO",)}
FEE = 0.0005; TV = 0.10; CAP = 4.0


def weights(close, annf, lbs, volw, reb, sizing):
    lr = np.log(close).diff()
    s = sum(np.sign(np.log(close / close.shift(k))) for k in lbs) / len(lbs)
    if sizing == "voltarget":
        sig = lr.rolling(volw).std() * np.sqrt(annf)
        w = (s * TV / sig).clip(-CAP, CAP)
    else:
        w = s.where(lr.rolling(volw).count() >= volw)
    if reb == "D":
        rb = pd.Series(True, index=close.index)
    else:
        per = close.index.to_period(reb)
        rb = pd.Series(close.index, index=close.index).groupby(per).transform("max") == close.index
    return w.where(rb).dropna()


def parts(close, wreb, spread, funding, cls):
    """gross, cost-at-1x, funding (all daily, aligned) exactly as trend.asset_daily, split."""
    w = pd.Series(np.nan, index=close.index); w.loc[wreb.index] = wreb.values
    held = w.ffill().shift(1)
    r = close.pct_change()
    gross = held.shift(1) * r
    turn = held.diff().abs().fillna(held.abs())
    cost = (turn * (spread / close + (FEE if cls == "CRYPTO" else 0.0))).fillna(0.0)
    fund = (held.shift(1) * funding).fillna(0.0) if funding is not None else 0.0 * gross
    df = pd.DataFrame({"g": gross, "c": cost, "f": fund}).dropna(subset=["g"])
    return df[df.index >= "2008-01-01"]


def port_daily(P, univ, dirn, cm):
    by = {}
    for name, (cls, df) in P.items():
        if cls not in UNIV[univ]:
            continue
        net = dirn * df["g"] - cm * df["c"] - dirn * df["f"]
        by.setdefault(cls, []).append(net.rename(name))
    cls_ret = {c: pd.concat(v, axis=1).mean(1) for c, v in by.items()}
    return pd.concat(cls_ret, axis=1).mean(1).sort_index()


rows, monthly_store, yearly_store = [], {}, {}
sel_key = ("21-63-252", 60, "W", "voltarget")
SEL = {}
for lbn, volw, reb, sz in itertools.product(LBS, VOLWS, REBS, SIZING):
    P = {}
    for k, (cls, close, sp, fu) in A.items():
        wr = weights(close, 365 if cls == "CRYPTO" else 252, LBS[lbn], volw, reb, sz)
        P[k] = (cls, parts(close, wr, sp, fu, cls))
    if (lbn, volw, reb, sz) == sel_key:
        SEL = P
    for univ, dirn, cm in itertools.product(UNIV, (1, -1), COSTM):
        d = port_daily(P, univ, dirn, cm)
        mo = to_month(d)
        vid = f"lb{lbn}_vw{volw}_{reb}_{sz}_{univ}_{'trend' if dirn > 0 else 'flip'}_c{cm}"
        existing = (lbn, volw, reb, sz) == sel_key and cm in (0.0, 1.0) and (univ == "all" or dirn == 1)
        r = {"variant": vid, "lookbacks": lbn, "volw": volw, "rebalance": reb, "sizing": sz, "universe": univ,
             "direction": "trend" if dirn > 0 else "flip", "cost_mult": cm,
             "source": "existing" if existing else "new",
             "ann_pct": float(d.mean() * 252 * 100) if univ != "CRYPTO" else float(d.mean() * 365 * 100),
             "sharpe_ann_monthly": B.sharpe(mo.to_numpy(), 12), "mean_monthly_pct": float(mo.mean() * 100),
             "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0], "max_dd_pct": B.max_drawdown_pct(mo.to_numpy()) * 100,
             "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100}
        rows.append(r)
        if cm == 1.0:
            monthly_store[vid] = mo
        if univ == "all" and dirn == 1 and reb == "W" and sz == "voltarget" and volw == 60:
            yearly_store[(lbn, cm)] = mo.groupby(mo.index.year).sum()
    print(lbn, volw, reb, sz, f"{time.time()-T0:.0f}s", flush=True)

V = pd.DataFrame(rows)
N_ALL = len(V)
# PBO / trial Sharpes: strategies at cost 1x (each = one trial)
M1 = pd.concat(monthly_store, axis=1).fillna(0.0)
N_STRAT = M1.shape[1]
trial_sr = V.loc[(V.cost_mult == 1.0) & (V.direction == "trend"), "sharpe_ann_monthly"].to_numpy() / np.sqrt(12)

# ---------------- selected (pre-registered) rule: net (cost 1x, crypto fee 0.05% PRIOR) and gross ----------------
d_net = port_daily(SEL, "all", 1, 1.0); d_gross = port_daily(SEL, "all", 1, 0.0)
mo_net, mo_gross = to_month(d_net), to_month(d_gross)
d_flip = port_daily(SEL, "all", -1, 1.0)
# timing null using the original functions (weekly, as in the prereg) - real annualised vs null distribution
rng = np.random.default_rng(20261108)
W0 = {k: L["signals"](c, 365 if cls == "CRYPTO" else 252)[0] for k, (cls, c, sp, fu) in A.items()}
L["W0"] = W0
real_w, _ = L["portfolio"](A, 0.0005)
nulls, null_m = [], []
for i in range(200):
    wo = {k: pd.Series(np.roll(v.values, int(rng.integers(26, max(27, len(v) - 26)))), index=v.index) for k, v in W0.items()}
    pn = L["portfolio"](A, 0.0005, wo)[0]
    nulls.append(pn.mean() * 52 * 100)
real_ann = real_w.mean() * 52 * 100
n_trials = N_ALL
src = (f"1 pre-registered rule (PREREGISTERED_trend.md) + {N_ALL - 1} variants run here "
       f"(reruns/trend_xasset/VARIANTS.md; {N_STRAT} strategies x 6 cost levels)")
m = battery_periods(mo_net, d_net, label="trend_xasset prereg rule, NET (FX/gold to 2025-12, crypto fee 0.05% PRIOR)",
                    n_trials=n_trials, trials_src=src, trial_sharpes=trial_sr, grid=M1.to_numpy(),
                    null_monthly=to_month(d_flip), scram=nulls, scram_val=real_ann,
                    scram_name="timing null (200 circular shifts of weekly signals, seed 20261108): annualised %/yr; null_twin = sign-flip")
m["notes"].append("unit: fractional portfolio returns; 'R' fields = fraction of capital (risk_pct=1). 10% vol target per asset.")
m["weekly_ann_pct_original_def"] = float(real_ann)
m["weekly_nw_t_lag4_original_def"] = float(L["nw_t"](real_w.to_numpy(), 4))
m["timing_null_95th_ann_pct"] = float(np.percentile(nulls, 95))
g = battery_periods(mo_gross, d_gross, label="trend_xasset prereg rule, GROSS (no spread/fee; crypto funding kept: it is a cash flow)")
write_edge("trend_xasset", m, None, gross_metrics=g, extra={
    "source rule": "protocol_2026-11-08/PREREGISTERED_trend.md; script trend.py (copied)",
    "ledger headline": "+1.52 %/yr, NW t +1.41, maxDD 22.9% (trend.out; RUNS.md #44)",
    "reproduction": "reruns/trend_xasset/trend_repro.out identical to trend.out (to printed precision)",
    "battery period": "FX/gold cut < 2026-01-01 (gold 2026 dropped vs the source); crypto to 2026-11-07",
    "label": "pre-registered rule = confirmatory FAIL; all other rows EXPLORATORY (seen data)"})
pd.DataFrame({"date": d_net.index, "net": d_net.values, "gross": d_gross.reindex(d_net.index).values}).to_csv(
    ROOT / "metrics/trend_xasset/daily_returns.csv", index=False)
V.to_csv(ROOT / "metrics/trend_xasset/variants.csv", index=False)

# ---------------- 3D ----------------
base = V[(V.universe == "all") & (V.direction == "trend") & (V.cost_mult == 1.0) & (V.sizing == "voltarget")]
lbl = list(LBS)
Z = np.array([[base[(base.lookbacks == lb) & (base.volw == vw) & (base.rebalance == "W")].sharpe_ann_monthly.iloc[0] for lb in lbl] for vw in VOLWS])
desc = describe_surface(Z, (VOLWS.index(60), 0), "Sharpe")
surface("trend_xasset", "surface_lookback_x_volwindow_sharpe", lbl, VOLWS, Z, "lookback set (days)", "vol window (days)",
        "net Sharpe (ann.)", f"Trend: {desc}; best cell Sharpe {np.nanmax(Z):.2f}", mark=("21-63-252", 60), x_is_cat=True,
        subtitle="EXPLORATORY (seen data). Weekly rebalance, 10% vol target, all classes, cost 1x")
Z2 = np.array([[base[(base.lookbacks == lb) & (base.volw == 60) & (base.rebalance == rb)].sharpe_ann_monthly.iloc[0] for lb in lbl] for rb in REBS])
surface("trend_xasset", "surface_lookback_x_rebalance_sharpe", lbl, REBS, Z2, "lookback set (days)", "rebalance",
        "net Sharpe (ann.)", f"Trend: {describe_surface(Z2, (0, 0), 'Sharpe')}", mark=("21-63-252", "W"), x_is_cat=True, y_is_cat=True,
        subtitle="EXPLORATORY. vol window 60, all classes, cost 1x")
cs = V[(V.universe == "all") & (V.direction == "trend") & (V.sizing == "voltarget") & (V.volw == 60) & (V.rebalance == "W")]
Zc = np.array([[cs[(cs.lookbacks == lb) & (cs.cost_mult == c)].mean_monthly_pct.iloc[0] for lb in lbl] for c in COSTM])
be = [c for c in COSTM if cs[(cs.lookbacks == "21-63-252") & (cs.cost_mult == c)].mean_monthly_pct.iloc[0] > 0]
surface("trend_xasset", "cost_x_lookback_meanret", lbl, COSTM, Zc, "lookback set (days)", "cost multiplier",
        "net mean monthly return (%)", "Trend: cost barely matters (weekly turnover is low); the sign is set by the signal, not by cost",
        mark=("21-63-252", 1.0), x_is_cat=True, subtitle="EXPLORATORY. Zero plane drawn. Crypto fee 0.05% x mult is a PRIOR")
yrs = sorted(set().union(*[set(s.index) for s in yearly_store.values()]))
Zt = np.array([[yearly_store[(lb, 1.0)].get(y, np.nan) * 100 for lb in lbl] for y in yrs])
surface("trend_xasset", "time_year_x_lookback_return", lbl, yrs, Zt, "lookback set (days)", "year", "net return (%)",
        f"Trend by year: positive in {np.mean(Zt[:, 0] > 0)*100:.0f}% of years for the prereg set; years, not parameters, drive the sign",
        mark=("21-63-252", 2008), x_is_cat=True, subtitle="EXPLORATORY. All classes, weekly, 10% vol target, cost 1x")
print("done", f"{time.time()-T0:.0f}s", "variants", N_ALL, "strategies", N_STRAT,
      "sharpe", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "maxdd", m["max_dd_pct"])
