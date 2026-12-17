"""Battery + variants + 3D for the pre-registered cross-market lead-lag (leadlag.py, run #49).
H1 Brent->CAD pairs (direction -1) and H2 Nasdaq->risk FX (+1) are 'existing'; all else EXPLORATORY (seen data).
FX daily closes < 2026-01-01 (as source)."""
import sys, itertools, time
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "leadlag.py", 'print("=== PRE-REGISTERED')
fred, fx_daily = L["fred"], L["fx_daily"]
TV, CAP = 0.10, 4.0
HYP = {"H1": ({"DCOILBRENTEU": "Brent", "DCOILWTICO": "WTI"}, "DCOILBRENTEU", -1, ["GBPCAD", "EURCAD", "AUDCAD", "NZDCAD", "USDCAD"]),
       "H2": ({"NASDAQCOM": "Nasdaq", "SP500": "SP500"}, "NASDAQCOM", +1, ["AUDJPY", "EURJPY", "GBPJPY", "AUDUSD", "NZDUSD"])}
LOOK = [1, 2, 5, 10, 20]       # signal = sign of the k-day log change
HOLD = [1, 2, 5, 10]           # position = mean of the last h daily signals (overlapping)
THR = [0.0, 0.5, 1.0]          # |k-day change| must exceed thr x its 250-day rolling std
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]


def pair_parts(c, sp, sig):
    r = c.pct_change()
    sigma = np.log(c).diff().rolling(60).std() * np.sqrt(252)
    w = (sig.reindex(c.index) * TV / sigma).clip(-CAP, CAP).fillna(0.0)
    gross = w.shift(1) * r
    cost = w.diff().abs().fillna(w.abs()) * sp / c
    keep = c.index >= "2008-01-01"
    return pd.DataFrame({"g": gross, "c": cost})[keep].dropna()


def make_sig(signal, direction, look, hold, thr):
    lr = np.log(signal).diff(look)
    s = np.sign(lr) * direction
    if thr > 0:
        sd = lr.rolling(250).std()
        s = s.where(lr.abs() >= thr * sd, 0.0)
    return s.rolling(hold).mean() if hold > 1 else s


FXD = {p: fx_daily(p) for h in HYP.values() for p in h[3]}
SIGS = {k: (lambda x: x[x > 0])(fred(k)) for h in HYP.values() for k in h[0]}
for hyp, (srcs, main, dirn0, pairs) in HYP.items():
    rows, mst, yst, cst = [], {}, {}, {}
    for src, look, hold, thr, dsign in itertools.product(srcs, LOOK, HOLD, THR, (1, -1)):
        sig = make_sig(SIGS[src], dirn0 * dsign, look, hold, thr)
        P = {p: pair_parts(FXD[p][0], FXD[p][1], sig) for p in pairs}
        G = pd.concat({p: P[p].g for p in pairs}, axis=1).mean(axis=1)
        C = pd.concat({p: P[p].c for p in pairs}, axis=1).mean(axis=1)
        for cm in COSTM:
            d = (G - cm * C).dropna(); mo = to_month(d)
            vid = f"{hyp}_{srcs[src]}_look{look}_hold{hold}_thr{thr}_{'prereg-dir' if dsign > 0 else 'reversed'}_c{cm}"
            ex = (src == main and look == 1 and hold == 1 and thr == 0.0 and dsign == 1 and cm in (0.0, 1.0))
            rows.append({"variant": vid, "signal": srcs[src], "look_days": look, "hold_days": hold, "thr_sd": thr,
                         "direction": "prereg" if dsign > 0 else "reversed", "cost_mult": cm, "source": "existing" if ex else "new",
                         "ann_pct": float(d.mean() * 252 * 100), "sharpe_ann_monthly": B.sharpe(mo.to_numpy()),
                         "mean_monthly_pct": float(mo.mean() * 100), "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0],
                         "max_dd_pct": B.max_drawdown_pct(mo.to_numpy()) * 100,
                         "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
            if cm == 1.0:
                mst[vid] = mo
            if src == main and thr == 0.0 and dsign == 1 and hold == 1 and cm == 1.0:
                yst[look] = mo.groupby(mo.index.year).sum()
        if (src, look, hold, thr, dsign) == (main, 1, 1, 0.0, 1):
            SEL = (G, C, P)
    # per-pair existing rows
    G, C, P = SEL
    for p in pairs:
        d = (P[p].g - P[p].c); mo = to_month(d)
        rows.append({"variant": f"{hyp}_perpair_{p}", "signal": srcs[main], "look_days": 1, "hold_days": 1, "thr_sd": 0.0,
                     "direction": "prereg", "cost_mult": 1.0, "source": "existing (per-pair rows in leadlag_clean.out)",
                     "ann_pct": float(d.mean() * 252 * 100), "sharpe_ann_monthly": B.sharpe(mo.to_numpy()),
                     "mean_monthly_pct": float(mo.mean() * 100), "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0],
                     "max_dd_pct": B.max_drawdown_pct(mo.to_numpy()) * 100,
                     "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
    V = pd.DataFrame(rows); N = len(V)
    M1 = pd.concat(mst, axis=1).fillna(0.0)
    tsr = V.loc[(V.cost_mult == 1.0) & (V.direction == "prereg"), "sharpe_ann_monthly"].dropna().to_numpy() / np.sqrt(12)
    d = (G - C).dropna(); dg = G.dropna()
    sigr = make_sig(SIGS[main], -dirn0, 1, 1, 0.0)
    Pr = {p: pair_parts(FXD[p][0], FXD[p][1], sigr) for p in pairs}
    dr = pd.concat({p: Pr[p].g - Pr[p].c for p in pairs}, axis=1).mean(axis=1).dropna()
    rng = np.random.default_rng(20261108)
    base = np.sign(np.log(SIGS[main]).diff()) * dirn0
    nulls = []
    for _ in range(200):
        sh = pd.Series(np.roll(base.values, int(rng.integers(60, len(base) - 60))), index=base.index)
        nulls.append(pd.concat({p: pair_parts(FXD[p][0], FXD[p][1], sh).pipe(lambda x: x.g - x.c) for p in pairs}, axis=1).mean(axis=1).mean() * 25200)
    m = battery_periods(to_month(d), d, label=f"lead-lag {hyp} ({srcs[main]} -> {','.join(pairs)}), NET of observed spread",
                        n_trials=N, trials_src=f"2 pre-registered hypotheses (PREREGISTERED_leadlag.md) + {N-1} variants of {hyp} here",
                        trial_sharpes=tsr, grid=M1.to_numpy(), null_monthly=to_month(dr), scram=nulls, scram_val=float(d.mean() * 25200),
                        scram_name="timing null: 200 circular shifts of the daily signal (seed 20261108; own draw), %/yr; null_twin = reversed direction")
    m["breakeven_cost_multiplier"] = float(dg.mean() / C.mean()) if dg.mean() > 0 else 0.0
    m["notes"].append("unit: fraction of capital; 10% vol target per pair; spread = median observed (as source)")
    g = battery_periods(to_month(dg), dg, label=f"lead-lag {hyp}, GROSS")
    write_edge(f"leadlag/{hyp}", m, None, gross_metrics=g, extra={
        "ledger headline": "H1 Brent->CAD -5.4 %/yr t -3.20 (gross -2.2); H2 Nasdaq->risk FX -3.5 %/yr t -1.89 (gross +0.05) (leadlag_clean.out; RUNS.md #49)",
        "label": "prereg rule = confirmatory FAIL; variants EXPLORATORY (seen data)"})
    pd.DataFrame({"date": d.index, "net": d.values, "gross": dg.reindex(d.index).values}).to_csv(ROOT / f"metrics/leadlag/{hyp}/daily_returns.csv", index=False)
    V.to_csv(ROOT / f"metrics/leadlag/{hyp}/variants.csv", index=False)
    print(hyp, "ann", d.mean() * 25200, "sharpe", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)
    # 3D
    b = V[(V.signal == srcs[main]) & (V.thr_sd == 0.0) & (V.direction == "prereg") & (V.cost_mult == 1.0) & V.variant.str.contains("_c1.0")]
    Z = np.array([[b[(b.look_days == lk) & (b.hold_days == h)].sharpe_ann_monthly.iloc[0] for lk in LOOK] for h in HOLD])
    surface("leadlag", f"{hyp}_surface_look_x_hold_sharpe", LOOK, HOLD, Z, "signal look-back (days)", "holding (days)", "net Sharpe (ann.)",
            f"Lead-lag {hyp}: {describe_surface(Z, (0, 0), 'Sharpe')}", mark=(1, 1),
            subtitle=f"EXPLORATORY (seen data). {srcs[main]}, no threshold, prereg direction, spread 1x")
    c = V[(V.signal == srcs[main]) & (V.thr_sd == 0.0) & (V.direction == "prereg") & (V.look_days == 1) & ~V.variant.str.contains("perpair")]
    Zc = np.array([[c[(c.hold_days == h) & (c.cost_mult == cm)].mean_monthly_pct.iloc[0] for h in HOLD] for cm in COSTM])
    surface("leadlag", f"{hyp}_cost_x_hold_meanret", HOLD, COSTM, Zc, "holding (days)", "spread multiplier", "net mean monthly return (%)",
            f"Lead-lag {hyp}: next-day rule below zero even gross for {'oil' if hyp == 'H1' else 'most cells'}; longer holds only shrink cost",
            mark=(1, 1.0), subtitle="EXPLORATORY. look-back 1 day. Zero plane drawn")
    yrs = sorted(yst[1].index)
    Zt = np.array([[yst[lk].get(y, np.nan) * 100 for lk in LOOK] for y in yrs])
    surface("leadlag", f"{hyp}_time_year_x_look_return", LOOK, yrs, Zt, "signal look-back (days)", "year", "net return (%)",
            f"Lead-lag {hyp} by year: negative in most years at every look-back", mark=(1, yrs[0]),
            subtitle="EXPLORATORY. hold 1 day, spread 1x")
print("done", f"{time.time()-T0:.0f}s")
