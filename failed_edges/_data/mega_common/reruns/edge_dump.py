"""failed-edges fork A: edge map (mega_sweep/edge_map.py) re-run with event dumps, battery, PBO, 3D, NEW cells.

Reproduces every stored cell (prior cost) and compares to mega_sweep/edge_map.pkl. Units: one event's raw move
divided by ITS OWN worst-case round-trip cost (incl. swap for nights held) = "cost units" (cu); net = move - 1 cu.
Battery uses r_net = mv - 1, r_gross = mv, at an assumed 0.1% of equity per cost unit (scale choice: Sharpe/t/DSR
are scale-free). Selected cell = the source's own ranking: highest discovery edge/cost (edge_map.out "Top 40").
NEW (EXPLORATORY): extra horizons (2, 8, 48, 120, 240, 336 h) and extra z-fade lookbacks/thresholds
(L 12/48/96/336/720 x z 1.0..3.5) and cost multipliers 0..3 (net = mv - k).
"""
import os, sys, time, math, json
from pathlib import Path
import numpy as np, pandas as pd
os.environ.setdefault("SURR", "1")
FE = Path("~/failed-edges")
sys.path.insert(0, str(FE / "metrics")); sys.path.insert(0, str(FE / "models3d")); sys.path.insert(0, str(FE / "reruns/mega_common"))
from battery import run_battery, pbo_cscv  # noqa
from report import write_edge, write_variants  # noqa
from lib3d import surface  # noqa
import sweep as S  # noqa
import edge_map as EM  # noqa
import mp_eval as M, scan  # noqa

t0 = time.time()
OUT = FE / "reruns/mega_edge_map"
NMO = 228; months = pd.period_range("2007-01", periods=NMO, freq="M")
S.LOOK = [168]; P = S.prep()
for s in P:
    try:
        d = M.load(s)
    except Exception:
        scan.DATA = scan.Path("~/Development/algo-scan/data"); d = scan.load(s)
    P[s]["t"] = d["t"]; P[s]["swc_l"] = d["swap_lv"]; P[s]["swc_s"] = d["swap_sv"]

H_ORIG = EM.H
H_NEW = [2, 8, 48, 120, 240, 336]


def extra_signals(p):
    c = pd.Series(p["c"]); out = {}
    for L in (12, 48, 96, 336, 720):
        z = ((c - c.rolling(L).mean()) / c.rolling(L).std()).values
        for e in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5):
            out[f"zfade L{L} z{e}"] = np.where(z >= e, -1, np.where(z <= -e, 1, 0))
    return {k: np.nan_to_num(v).astype(np.int64) for k, v in out.items()}


rng = np.random.default_rng(99)
acc = {}
for s, p in P.items():
    t = p["t"]; o, c, cost, swc, day = p["o"], p["c"], p["cost"], p["swc"], p["day"]
    nightcum = np.r_[0, np.cumsum(np.diff(day) != 0)]
    sigs = EM.signals(p)
    for src, sd in (("existing", sigs), ("new", extra_signals(p))):
        for name, sig in sd.items():
            for h in (H_ORIG + H_NEW):
                ev = EM.events(sig, h, p["start"])
                if len(ev) == 0: continue
                cst = cost[ev] + swc * (nightcum[ev + h - 1] - nightcum[ev])
                mv = (c[ev + h - 1] - o[ev]) * sig[ev - 1] / cst
                rs = rng.choice([-1, 1], len(ev)) if (src == "existing" and h in H_ORIG) else np.random.default_rng(7).choice([-1, 1], len(ev))
                mvn = (c[ev + h - 1] - o[ev]) * rs / cst
                key = (name, h, "existing" if (src == "existing" and h in H_ORIG) else "new")
                a = acc.setdefault(key, dict(mv=[], t=[], tx=[], pair=[], mvn=[]))
                a["mv"].append(mv); a["t"].append(t[ev]); a["tx"].append(t[ev + h - 1]); a["pair"].append(np.full(len(ev), s)); a["mvn"].append(mvn)
    print("pair", s, f"{time.time()-t0:.0f}s", flush=True)

stored = pd.read_pickle("~/Development/algo-scan/mega_sweep/edge_map.pkl")
rows = []; MOcell = []; keys = []
WIN = EM.WIN
for (name, h, src), a in acc.items():
    mv, t, tx, mvn = (np.concatenate(a[k]) for k in ("mv", "t", "tx", "mvn"))
    yr = t.astype("datetime64[Y]").astype(int) + 1970
    dsc, chk = yr <= 2016, yr >= 2017
    ec = lambda x, m: x[m].mean() if m.sum() > 20 else np.nan
    tstat = mv[dsc].mean() / (mv[dsc].std() / np.sqrt(dsc.sum())) if dsc.sum() > 20 else np.nan
    mi = (t.astype("datetime64[M]") - np.datetime64("2007-01", "M")).astype(int); ok = (mi >= 0) & (mi < NMO)
    mo = np.bincount(mi[ok], (mv - 1)[ok], NMO)
    row = dict(variant_id=f"{'E' if src == 'existing' else 'N'}_{name}_H{h}".replace(" ", "_"), source=src, signal=name, H=h,
               per_year=len(mv) / 19, disc_edge_cost=ec(mv, dsc), chk_edge_cost=ec(mv, chk), null_edge_cost=ec(mvn, np.ones(len(mvn), bool)),
               disc_t=tstat, net_cu_per_trade=(mv - 1).mean(), chk_net_cu=(mv[chk] - 1).mean() if chk.sum() else np.nan,
               sharpe_ann_monthly=(mo.mean() / mo.std(ddof=1) * math.sqrt(12)) if mo.std() > 0 else np.nan, n_trades=len(mv))
    for k in (0.0, 0.5, 1.5, 2.0, 3.0):
        row[f"net_cu_cost_x{k}"] = (mv - k).mean()
    rows.append(row); MOcell.append(mo); keys.append((name, h, src))
V = pd.DataFrame(rows)
# reproduction vs stored pkl (existing cells)
E = V[V.source == "existing"].merge(stored, on=["signal", "H"], suffixes=("", "_stored"))
rep = {c: float(np.nanmax(np.abs(E[c] - E[c + "_stored"]))) for c in ("disc_edge_cost", "chk_edge_cost", "disc_t", "per_year")}
rep["null_edge_cost_note"] = "null uses a different RNG draw order here (new cells interleaved) - not compared"
rep["n_cells_matched"] = int(len(E)); rep["n_cells_stored"] = int(len(stored))
print("repro", rep, flush=True)
datap = pd.read_pickle("~/Development/algo-scan/protocol_2026-11-08/data/edge_map.pkl")
V = V.merge(datap[["signal", "H", "disc_edge_cost", "chk_edge_cost", "disc_t"]].rename(
    columns={"disc_edge_cost": "data_cost_disc_edge_cost", "chk_edge_cost": "data_cost_chk_edge_cost", "disc_t": "data_cost_disc_t"}),
    on=["signal", "H"], how="left")
write_variants("mega_edge_map", V)
MOcell = np.array(MOcell)
ex = (V.source == "existing").values
pb = pbo_cscv(MOcell[ex], 16); pba = pbo_cscv(MOcell, 16)
# selected cell
sel = V[ex].sort_values("disc_edge_cost", ascending=False).iloc[0]
a = acc[(sel.signal, int(sel.H), "existing")]
T = pd.DataFrame(dict(pair=np.concatenate(a["pair"]), entry_time=np.concatenate(a["t"]), exit_time=np.concatenate(a["tx"]),
                      r_gross=np.concatenate(a["mv"])))
T["r_net"] = T.r_gross - 1.0; T["cost_total_r"] = 1.0
T = T[(T.entry_time >= "2007-01-01")].sort_values("exit_time").reset_index(drop=True)
nulls = pd.DataFrame(dict(exit_time=np.concatenate(a["tx"]), r_net=np.concatenate(a["mvn"]) - 1.0))
sr = np.array([r for r in V[ex].sharpe_ann_monthly.values / math.sqrt(12) if np.isfinite(r)])
ntr = int(ex.sum()) + int((~ex).sum())
m = run_battery(T, risk_pct=0.001, start="2007-01-01", end="2025-12-31", n_trials=ntr,
                n_trials_source=f"306 stored cells (mega_sweep/CONCLUSIONS.md) + {int((~ex).sum())} NEW cells run here",
                trial_sharpes=sr, null_trades=nulls, label=f"edge map cell '{sel.signal}' H={int(sel.H)}h (best discovery edge/cost)")
m["pbo"] = pb["pbo"]; m["pbo_n_configs"] = int(ex.sum()); m["pbo_splits"] = 16; m["pbo_n_combos"] = pb["n_combos"]
m["pbo_incl_new_cells"] = pba["pbo"]
m["notes"].append("units: 1 R = 1 worst-case round-trip cost of that event (cost unit); risk 0.1% equity per cost unit (scale choice)")
m["notes"].append("events overlap across pairs; per pair non-overlapping (source rule)")
mg = run_battery(T.assign(r_net=T.r_gross), risk_pct=0.001, start="2007-01-01", end="2025-12-31", label="GROSS (raw move)")
write_edge("mega_edge_map", m, T, header="# mega_edge_map: selected cell, NET = move - 1 worst-case cost (EXPLORATORY, seen data)",
           extra={"selection": "highest discovery edge/cost among the 306 stored cells (source ranking)", "repro_vs_stored_pkl": rep,
                  "stored": "~/Development/algo-scan/mega_sweep/edge_map.pkl", "status": "EXPLORATORY (seen data)"}, gross_metrics=mg)

# 3D: zfade L x z x disc edge/cost at H of the selected cell (existing + new L)
zf = V[V.signal.str.startswith("zfade") & (V.H == int(sel.H))].copy()
zf["L"] = zf.signal.str.extract(r"L(\d+)").astype(int); zf["z"] = zf.signal.str.extract(r"z([\d.]+)").astype(float)
Ls = sorted(zf.L.unique()); Zs = sorted(zf.z.unique())
Z = np.full((len(Zs), len(Ls)), np.nan)
for _, r in zf.iterrows(): Z[Zs.index(r.z), Ls.index(r.L)] = r.disc_edge_cost
selL = int(sel.signal.split("L")[1].split()[0]); selz = float(sel.signal.split("z")[-1])
surface("mega_edge_map", "surface_edge_L_z", Ls, Zs, Z, "z-fade lookback L (h)", "entry z", "discovery edge / worst-case cost",
        f"Raw edge never pays cost: max discovery edge/cost {np.nanmax(Z):.2f} < 1 (horizon {int(sel.H)}h)",
        mark=(selL, selz), zero_plane=False, subtitle="1.0 = raw move exactly pays worst-case cost; 2007-16; existing + NEW lookbacks; EXPLORATORY")
# cost multiplier x horizon x net (cost units) for the selected signal
hs = sorted(V[V.signal == sel.signal].H.unique()); CM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
Zc = np.full((len(CM), len(hs)), np.nan)
for j, h in enumerate(hs):
    r = V[(V.signal == sel.signal) & (V.H == h)].iloc[0]
    for i, k in enumerate(CM):
        Zc[i, j] = r.net_cu_per_trade if k == 1.0 else r[f"net_cu_cost_x{k}"]
surface("mega_edge_map", "surface_cost", hs, CM, Zc, "horizon H (h)", "cost multiplier (x worst-case)", "net per event (cost units)",
        f"'{sel.signal}': net > 0 only below ~{float(np.nanmax(V[V.signal == sel.signal]["net_cu_cost_x0.0"])):.2f}x worst-case cost",
        mark=(int(sel.H), 1.0), subtitle="net = raw move - k x own worst-case cost; EXPLORATORY")
# year x horizon x net per year (cost units)
yrs = list(range(2007, 2026)); Zy = np.full((len(yrs), len(hs)), np.nan)
for j, h in enumerate(hs):
    a2 = acc[(sel.signal, int(h), "existing" if h in H_ORIG else "new")]
    mv = np.concatenate(a2["mv"]); yy = np.concatenate(a2["t"]).astype("datetime64[Y]").astype(int) + 1970
    for i, y in enumerate(yrs):
        Zy[i, j] = (mv[yy == y] - 1).sum()
surface("mega_edge_map", "surface_time", hs, yrs, Zy, "horizon H (h)", "year", "net per year (cost units, summed)",
        f"'{sel.signal}': net negative in {np.mean(Zy < 0)*100:.0f}% of year x horizon cells", mark=(int(sel.H), 2016),
        subtitle="all 19 pairs pooled; EXPLORATORY")
json.dump(dict(selected=dict(signal=sel.signal, H=int(sel.H)), repro=rep, pbo=pb["pbo"], pbo_all=pba["pbo"], n_cells=len(V),
               n_new=int((~ex).sum()), runtime_s=time.time() - t0), open(OUT / "analysis_summary.json", "w"), indent=1, default=float)
print("done", time.time() - t0, flush=True)
