"""Battery + variants + 3D for the pre-registered crypto funding carry (carry.py, run #45, the one PASS).
Pre-registered rules A (always on) and B (on when 7-day mean funding > 0) are 'existing'; everything else
EXPLORATORY (seen data). Data end 2026-10-31 (< 2026-11-07 forward cut). Liquidation NOT modelled (as source)."""
import sys, itertools, time
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "carry.py", 'print("=== PRE-REGISTERED')
D = L["D"]
FS, FP = 0.0010, 0.0005


def coin(df, feem, switch=None, reb_freq="M", dirn=1):
    """carry.coin with a fee multiplier, rebalance frequency and direction (dirn=-1 = short spot / long perp)."""
    rs, rp = df.spot.pct_change(), df.perp.pct_change()
    on = pd.Series(1.0, index=df.index) if switch is None else switch
    held = on.shift(1).fillna(0.0).shift(1).fillna(0.0)
    gross = dirn * held * (df.fund + rs - rp)
    turn = held.diff().abs().fillna(held.abs())
    per = df.index.to_period(reb_freq); pend = pd.Series(per != np.roll(per, -1), index=df.index)
    rel = ((1 + rs).fillna(1) / (1 + rp).fillna(1))
    drift = (rel.groupby(per).cumprod() - 1).abs()
    cost = (turn + held * pend * drift) * (FS + FP) * feem
    return gross.dropna(), cost.reindex(gross.dropna().index).fillna(0.0), (dirn * held * df.fund).reindex(gross.dropna().index)


def port(feem, sw=None, cap=1.5, reb="M", dirn=1, coins=None):
    g, c = {}, {}
    for k, df in D.items():
        if coins and k not in coins:
            continue
        gg, cc, _ = coin(df, 1.0, None if sw is None else sw[k], reb, dirn)
        g[k], c[k] = gg, cc
    G, C = pd.concat(g, axis=1), pd.concat(c, axis=1)
    net = (G - feem * C)
    return net.where(G.notna()).mean(1).dropna() / cap, G.mean(1).dropna() / cap, C.where(G.notna()).mean(1).dropna() / cap


def sw_rule(win, thr):
    return {k: (df.fund.rolling(win).mean() > thr).astype(float) for k, df in D.items()} if win else None


WINS = [0, 1, 3, 7, 14, 30]                  # 0 = always on (rule A)
THRS = [-0.0001, 0.0, 0.0001, 0.0003]        # daily funding sum threshold
CAPS = [1.0, 1.5, 2.0]                        # capital per unit notional (1.5 = prereg; 2.0 = 1x margin per the report)
REBS = ["M", "W"]
DIRS = [1, -1]
FEEM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
rows, mstore, ystore = [], {}, {}
for win, thr, cap, reb, dirn in itertools.product(WINS, THRS, CAPS, REBS, DIRS):
    if win == 0 and thr != 0.0:
        continue
    sw = sw_rule(win, thr)
    for fm in FEEM:
        d, gd, cd = port(fm, sw, cap, reb, dirn)
        mo = to_month(d)
        vid = f"{'A' if win == 0 else f'B{win}d>{thr}'}_cap{cap}_reb{reb}_{'long-carry' if dirn > 0 else 'reverse'}_fee{fm}"
        ex = (win in (0, 7) and thr == 0.0 and cap == 1.5 and reb == "M" and dirn == 1 and fm in (0.0, 1.0))
        rows.append({"variant": vid, "switch_window_d": win, "threshold": thr, "capital_per_notional": cap, "rebalance": reb,
                     "direction": dirn, "fee_mult": fm, "source": "existing" if ex else "new",
                     "ann_pct_weekly_def": float(d.groupby(d.index.to_period("W")).sum().mean() * 52 * 100),
                     "sharpe_ann_monthly": B.sharpe(mo.to_numpy()), "mean_monthly_pct": float(mo.mean() * 100),
                     "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0], "max_dd_pct": B.max_drawdown_pct(d.to_numpy()) * 100,
                     "worst_day_pct": float(d.min() * 100),
                     "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
        if fm == 1.0:
            mstore[vid] = mo
        if cap == 1.5 and reb == "M" and dirn == 1 and fm == 1.0 and thr == 0.0:
            ystore[win] = mo.groupby(mo.index.year).sum()
    print(win, thr, cap, reb, dirn, f"{time.time()-T0:.0f}s", flush=True)
# per-coin (rule A, prereg settings)
for k in D:
    d, _, _ = port(1.0, None, 1.5, "M", 1, [k]); mo = to_month(d)
    rows.append({"variant": f"A_percoin_{k}", "switch_window_d": 0, "threshold": 0.0, "capital_per_notional": 1.5,
                 "rebalance": "M", "direction": 1, "fee_mult": 1.0, "source": "existing (per-coin rows in carry_clean.out)",
                 "ann_pct_weekly_def": float(d.groupby(d.index.to_period("W")).sum().mean() * 52 * 100),
                 "sharpe_ann_monthly": B.sharpe(mo.to_numpy()), "mean_monthly_pct": float(mo.mean() * 100),
                 "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0], "max_dd_pct": B.max_drawdown_pct(d.to_numpy()) * 100,
                 "worst_day_pct": float(d.min() * 100),
                 "pct_pos_years": B.pct_positive(mo.groupby(mo.index.year).sum().to_numpy()) * 100})
V = pd.DataFrame(rows); N = len(V)
M1 = pd.concat(mstore, axis=1).fillna(0.0)
tsr = V.loc[(V.fee_mult == 1.0) & (V.direction == 1), "sharpe_ann_monthly"].to_numpy() / np.sqrt(12)
src = f"2 pre-registered rules A,B (PREREGISTERED_carry.md) + {N-2} variants run here (reruns/crypto_carry/VARIANTS.md)"

# timing null for B (as source, 200 shifts) -> percentile of B
rng = np.random.default_rng(20261108)
SW7 = sw_rule(7, 0.0)
nulls = []
for _ in range(200):
    sh = {k: pd.Series(np.roll(v.values, int(rng.integers(30, len(v) - 30))), index=v.index) for k, v in SW7.items()}
    d, _, _ = port(1.0, sh); nulls.append(d.groupby(d.index.to_period("W")).sum().mean() * 5200)

for rule, sw in (("A", None), ("B", SW7)):
    d, gd, cd = port(1.0, sw); dg, _, _ = port(0.0, sw); dr, _, _ = port(1.0, sw, dirn=-1)
    annw = d.groupby(d.index.to_period("W")).sum().mean() * 5200
    m = battery_periods(to_month(d), d, label=f"crypto carry rule {rule}, NET (fees 0.10% spot + 0.05% perp per side = PRIOR)",
                        n_trials=N, trials_src=src, trial_sharpes=tsr, grid=M1.to_numpy(), null_monthly=to_month(dr),
                        scram=nulls if rule == "B" else None, scram_val=annw,
                        scram_name="B timing null: 200 circular shifts of the switch (seed 20261108), %/yr" if rule == "B" else "")
    m["notes"].append("unit: fraction of capital (1.5x notional per prereg); null_twin = reverse (short spot/long perp)")
    m["ann_pct_weekly_def"] = float(annw)
    m["cost_breakdown_daily_mean_pct"] = {"gross": float(gd.mean() * 100), "fees_and_rebalance": float(cd.mean() * 100),
                                          "funding_part": None}
    fund = pd.concat({k: coin(df, 1.0, None if sw is None else sw[k])[2] for k, df in D.items()}, axis=1).mean(1) / 1.5
    m["cost_breakdown_daily_mean_pct"]["funding_part"] = float(fund.mean() * 100)
    m["breakeven_fee_multiplier"] = float(gd.mean() / cd.mean()) if cd.mean() > 0 else None
    g = battery_periods(to_month(dg), dg, label=f"crypto carry rule {rule}, GROSS (zero fees)")
    write_edge(f"crypto_carry/rule_{rule}", m, None, gross_metrics=g, extra={
        "source rule": "protocol_2026-11-08/PREREGISTERED_carry.md; carry.py (copied)",
        "ledger headline": "A +6.55 %/yr NW t 4.08; B +6.92 %/yr t 4.63 (carry_clean.out; RUNS.md #45)",
        "caveat": "liquidation of the short perp NOT modelled; fees are a PRIOR",
        "label": "rules A/B confirmatory PASS (with caveats); variants EXPLORATORY (seen data)"})
    pd.DataFrame({"date": d.index, "net": d.values, "gross": dg.reindex(d.index).values}).to_csv(
        ROOT / f"metrics/crypto_carry/rule_{rule}/daily_returns.csv", index=False)
    print(rule, "sharpe", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], "ann", annw)
V.to_csv(ROOT / "metrics/crypto_carry/variants.csv", index=False)

# 3D
b = V[(V.fee_mult == 1.0) & (V.rebalance == "M") & (V.direction == 1) & (V.threshold == 0.0)]
Z = np.array([[b[(b.switch_window_d == w) & (b.capital_per_notional == c)].sharpe_ann_monthly.iloc[0] for w in WINS] for c in CAPS])
surface("crypto_carry", "surface_switchwindow_x_capital_sharpe", WINS, CAPS, Z, "switch window (days, 0=always on)",
        "capital per unit notional", "net Sharpe (ann.)",
        f"Carry: plateau - every window/margin cell positive ({np.nanmin(Z):.2f}..{np.nanmax(Z):.2f}); margin only rescales",
        mark=(7, 1.5), subtitle="EXPLORATORY (seen data). Threshold 0, monthly rebalance, fees 1x PRIOR. Liquidation not modelled")
b2 = V[(V.fee_mult == 1.0) & (V.rebalance == "M") & (V.direction == 1) & (V.capital_per_notional == 1.5) & (V.switch_window_d > 0)]
W2 = [w for w in WINS if w > 0]
Z2 = np.array([[b2[(b2.switch_window_d == w) & (b2.threshold == t)].sharpe_ann_monthly.iloc[0] for w in W2] for t in THRS])
surface("crypto_carry", "surface_switchwindow_x_threshold_sharpe", W2, [str(t) for t in THRS], Z2, "switch window (days)",
        "funding threshold (daily sum)", "net Sharpe (ann.)", f"Carry switch: {describe_surface(Z2, (1, W2.index(7)), 'Sharpe')}",
        mark=(7, "0.0"), y_is_cat=True, subtitle="EXPLORATORY. cap 1.5, monthly rebalance, fees 1x")
c = V[(V.rebalance == "M") & (V.direction == 1) & (V.capital_per_notional == 1.5) & (V.threshold == 0.0)]
Zc = np.array([[c[(c.switch_window_d == w) & (c.fee_mult == f)].mean_monthly_pct.iloc[0] for w in WINS] for f in FEEM])
surface("crypto_carry", "cost_x_switchwindow_meanret", WINS, FEEM, Zc, "switch window (days, 0=always on)", "fee multiplier",
        "net mean monthly return (%)", "Carry: survives 3x fees except the churning 1-day switch; funding, not fees, decides it",
        mark=(7, 1.0), subtitle="EXPLORATORY. Zero plane drawn")
yrs = sorted(ystore[0].index)
Zt = np.array([[ystore[w].get(y, np.nan) * 100 for w in WINS] for y in yrs])
surface("crypto_carry", "time_year_x_switchwindow_return", WINS, yrs, Zt, "switch window (days, 0=always on)", "year",
        "net return (%)", "Carry decays: +24% in 2021, between -7% and +2% in 2025-26 across switch windows",
        mark=(7, 2021), subtitle="EXPLORATORY. 2026 = Jan-Oct only")
print("done", N, f"{time.time()-T0:.0f}s")
