"""Level edge map (levels/level_map.py, run #37): reproduction of all 570 cells, extension to 9 horizons
(1,2,4,8,12,24,48,72,120 h: the 4 new ones are EXPLORATORY), monthly net per cell (for PBO/DSR), event dump for the
best discovery cell, battery, 3D.  Unit: x = signed move / round-trip cost ("cost units"); net = x - cost_mult."""
import sys, time, itertools
from collections import defaultdict
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "level_map.py", "def events(")
M, scan = L["M"], L["scan"]
HS_ORIG = [1, 4, 12, 24, 72]
HS = [1, 2, 4, 8, 12, 24, 48, 72, 120]
EVENTS = L["EVENTS"]
NMO = 228
SEL = ("PIV_R1", "TOUCH", "bounce", 72)
MON = {"real": defaultdict(lambda: np.zeros(NMO)), "null": defaultdict(lambda: np.zeros(NMO))}
DUMP = {"real": [], "null": []}


def events(d, lv, day, period, cost, acc, pair, tag, which):
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c)
    ti = pd.DatetimeIndex(d["t"]); midx = ((ti.year - 2007) * 12 + ti.month - 1).values
    cp = np.r_[np.nan, c[:-1]]
    ok = ~np.isnan(lv) & ~np.isnan(cp) & (period >= 0)
    s = np.sign(cp - lv)
    touch = ok & (s != 0) & (l <= lv) & (lv <= h)
    cs = np.sign(c - lv)
    masks = {"TOUCH": touch, "BREAK": touch & (cs == -s), "FALSE": touch & (cs == s)}
    for ev, m in masks.items():
        idx = np.nonzero(m)[0]
        if len(idx) == 0:
            continue
        _, first = np.unique(day[idx], return_index=True)
        idx = idx[first]
        for H in HS:
            i = idx[idx + H < n]
            x = s[i] * (c[i + H] - o[i + 1]) / cost
            for dname, sign in zip(EVENTS[ev], (1, -1)):
                xx = sign * x
                for p in (0, 1):
                    sel = period[i] == p
                    v = xx[sel]
                    a = acc[(tag, ev, dname, H, p)]
                    a["n"] += len(v); a["s"] += v.sum(); a["q"] += (v * v).sum()
                    if p == 0 and len(v):
                        a["pairs_pos"] += int(v.mean() - 1 > 0); a["pairs"] += 1
                mi = midx[i + H]; okm = (mi >= 0) & (mi < NMO) & (period[i] >= 0)
                np.add.at(MON[which][(tag, ev, dname, H)], mi[okm], xx[okm] - 1)
                if (tag, ev, dname, H) == SEL:
                    DUMP[which].append(pd.DataFrame({"pair": pair, "entry_time": ti[i + 1], "exit_time": ti[i + H],
                                                     "side": (sign * s[i]).astype(int), "r_gross": xx, "r_net": xx - 1.0,
                                                     "cost_r": 1.0, "period": period[i]})[period[i] >= 0])


D = L["load_all"]()
rng = np.random.default_rng(2026)
acc = {"real": defaultdict(lambda: defaultdict(float)), "null": defaultdict(lambda: defaultdict(float))}
for pair, d in D.items():
    yr = pd.DatetimeIndex(d["t"]).year.values
    period = np.where(yr < 2007, -1, np.where(yr <= 2016, 0, np.where(yr <= 2025, 1, -1)))
    spread = float(np.nanmedian(np.atleast_1d(d["spread"])))
    cost = (spread + float(d["commv"]) + 0.3) * d["pipv"]
    Lv, day, drng = L["levels"](d)
    ud, inv = np.unique(day, return_inverse=True)
    for kind, lv in Lv.items():
        events(d, lv, day, period, cost, acc["real"], pair, kind, "real")
        off = rng.uniform(-0.5, 0.5, len(ud))[inv] * drng
        events(d, lv + off, day, period, cost, acc["null"], pair, kind, "null")
    print(pair, f"{time.time()-T0:.0f}s", flush=True)


def table(a):
    rows = []
    for (kind, ev, dn, H, p), v in a.items():
        n = v["n"]
        if n < 2:
            continue
        m = v["s"] / n; sd = np.sqrt(max(v["q"] / n - m * m, 1e-12))
        rows.append(dict(level=kind, event=ev, dir=dn, H=H, period=p, n=int(n), edge_cost=m, net=m - 1,
                         t=(m - 1) / sd * np.sqrt(n), pairs_pos=v["pairs_pos"] / max(v["pairs"], 1)))
    f = pd.DataFrame(rows)
    w = f.pivot_table(index=["level", "event", "dir", "H"], columns="period", values=["n", "edge_cost", "net", "t", "pairs_pos"])
    w.columns = [f"{a}_{'disc' if b == 0 else 'chk'}" for a, b in w.columns]
    return w.reset_index()


R, N = table(acc["real"]), table(acc["null"])
# ---- reproduction vs stored CSV (original 5 horizons) ----
S = pd.read_csv("~/Development/algo-scan/levels/level_map_real.csv")
key = ["level", "event", "dir", "H"]
mm = S.merge(R[R.H.isin(HS_ORIG)], on=key, suffixes=("_src", "_new"))
dmax = float(np.nanmax(np.abs(mm.edge_cost_disc_src - mm.edge_cost_disc_new).to_numpy()))
dmax2 = float(np.nanmax(np.abs(mm.edge_cost_chk_src - mm.edge_cost_chk_new).to_numpy()))
(HERE / "REPRODUCTION.md").write_text(f"# Level map reproduction\n\ncells matched: {len(mm)} of {len(S)} stored (levels/level_map_real.csv)\n"
                                      f"max |d edge/cost| disc {dmax:.2e}, chk {dmax2:.2e} (tolerance 1e-9)\n")
print("repro", len(mm), dmax, dmax2, flush=True)
bar = float(np.nanpercentile(np.abs(N[N.H.isin(HS_ORIG)].edge_cost_disc), 99))

# ---- variants: every cell x 9 horizons x cost multipliers ----
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
rows, MO = [], {}
for _, r in R.iterrows():
    k = (r.level, r.event, r.dir, int(r.H))
    mo = pd.Series(MON["real"][k], index=pd.period_range("2007-01", periods=NMO, freq="M"))
    vid = f"{r.level}_{r.event}_{r.dir}_H{int(r.H)}"
    MO[vid] = mo
    n_all = r.n_disc + r.n_chk
    for cm in COSTM:
        mean_all = (r.edge_cost_disc * r.n_disc + r.edge_cost_chk * r.n_chk) / n_all
        rows.append({"variant": f"{vid}_c{cm}", "level": r.level, "event": r.event, "dir": r.dir, "H": int(r.H), "cost_mult": cm,
                     "source": "existing" if (int(r.H) in HS_ORIG and cm == 1.0) else "new",
                     "n_disc": r.n_disc, "n_chk": r.n_chk, "edge_cost_disc": r.edge_cost_disc, "edge_cost_chk": r.edge_cost_chk,
                     "net_disc": r.edge_cost_disc - cm, "net_chk": r.edge_cost_chk - cm, "expectancy_costunits": mean_all - cm,
                     "t_disc_at_1x": r.t_disc, "t_chk_at_1x": r.t_chk, "pairs_pos_disc": r.pairs_pos_disc,
                     "sharpe_ann_monthly_at_1x": B.sharpe(mo.to_numpy()) if cm == 1.0 else None,
                     "beats_null_bar_disc": bool(r.edge_cost_disc > bar)})
V = pd.DataFrame(rows); Nv = len(V)
Mmat = pd.concat(MO, axis=1)
tsr = np.array([B.sharpe(Mmat[c].to_numpy(), 1) for c in Mmat.columns])
n_cells = Mmat.shape[1]

T = pd.concat(DUMP["real"], ignore_index=True).sort_values("exit_time").reset_index(drop=True)
Tn = pd.concat(DUMP["null"], ignore_index=True).sort_values("exit_time").reset_index(drop=True)
m = B.run_battery(T, risk_pct=0.001, n_trials=n_cells, grid_matrix=Mmat.to_numpy(), pbo_max_combos=2000,
                  n_trials_source=f"570 pre-registered cells (PREREGISTERED_level_map.md) + {n_cells-570} new horizon cells = {n_cells} (null map not counted)",
                  trial_sharpes=tsr, null_trades=Tn, label="Level map best discovery cell PIV_R1 TOUCH bounce 72h (unit = round-trip cost)",
                  start="2007-01-01", end="2025-12-31")
m["notes"].append("R here = cost units (1 = realistic round trip); risk_pct 0.001 per cost unit is a PRIOR used only for % metrics; "
                  "events overlap (72 h holds, 19 pairs pooled); null_twin = same cell on pseudo-levels (prereg null)")
m["breakeven_cost_multiplier"] = float(T.r_gross.mean())
g = B.run_battery(T.assign(r_net=T.r_gross), risk_pct=0.001, label="PIV_R1 TOUCH bounce 72h GROSS", start="2007-01-01", end="2025-12-31")
from report import write_edge as WE
WE("level_map", m, T, gross_metrics=g, extra={
    "ledger headline": "0 PASS, 0 CANDIDATE of 570 cells; best real PIV_R1 bounce 72h edge/cost 3.90 disc, -0.48 chk (level_map.out; RUNS.md #37)",
    "selected cell": "best discovery edge/cost (as listed first in level_map.out) - selection on discovery is the prereg's own ranking",
    "label": "pre-registered map = confirmatory FAIL; new horizons EXPLORATORY (seen data)"})
V.to_csv(ROOT / "metrics/level_map/variants.csv", index=False)
print("battery E", m["expectancy_R"], "sh", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_R"], flush=True)

# ---- 3D ----
kinds = sorted(R.level.unique())
b = R[(R.event == "TOUCH") & (R.dir == "bounce")]
Z = np.array([[b[(b.level == k) & (b.H == H)].edge_cost_chk.iloc[0] - 1 for k in kinds] for H in HS])
surface("level_map", "surface_level_x_horizon_netchk", kinds, HS, Z, "level kind", "horizon (h)", "net 2017-25 (cost units)",
        f"Level map, TOUCH-bounce: net check-period edge {describe_surface(Z, None, 'net')} - no level kind clears cost",
        mark=("PIV_R1", 72), x_is_cat=True, subtitle="Pre-registered 5 horizons + 4 EXPLORATORY (2, 8, 48, 120 h). 19 pairs H1")
Zs = np.array([[B.sharpe(Mmat[f"{k}_TOUCH_bounce_H{H}"].to_numpy()) for k in kinds] for H in HS])
surface("level_map", "surface_level_x_horizon_sharpe", kinds, HS, Zs, "level kind", "horizon (h)", "net Sharpe (ann., monthly sum)",
        f"Level map TOUCH-bounce Sharpe: {describe_surface(Zs, (HS.index(72), kinds.index('PIV_R1')), 'Sharpe')}",
        mark=("PIV_R1", 72), x_is_cat=True, subtitle="2007-25 pooled, cost 1x")
sel = R[(R.level == "PIV_R1") & (R.event == "TOUCH") & (R.dir == "bounce")].set_index("H")
allm = (sel.edge_cost_disc * sel.n_disc + sel.edge_cost_chk * sel.n_chk) / (sel.n_disc + sel.n_chk)
Zc = np.array([[allm[H] - cm for H in HS] for cm in COSTM])
surface("level_map", "cost_x_horizon_meanR", HS, COSTM, Zc, "horizon (h)", "cost multiplier", "net mean per event (cost units)",
        "PIV_R1 bounce: positive only at long holds, and the 2007-16 drift that made it so reverses in 2017-25",
        mark=(72, 1.0), subtitle="Zero plane drawn. 2007-25 pooled")
yrs = list(range(2007, 2026))
Zt = np.array([[Mmat[f"PIV_R1_TOUCH_bounce_H{H}"].groupby(Mmat.index.year).sum().get(y, np.nan) for H in HS] for y in yrs])
surface("level_map", "time_year_x_horizon_net", HS, yrs, Zt, "horizon (h)", "year", "net (cost units, sum of events)",
        "PIV_R1 bounce by year: the long-hold gains sit in 2007-16 and flip sign after", mark=(72, 2007),
        subtitle="Unit = cost units summed over all events in the year")
print("done", Nv, f"{time.time()-T0:.0f}s")
