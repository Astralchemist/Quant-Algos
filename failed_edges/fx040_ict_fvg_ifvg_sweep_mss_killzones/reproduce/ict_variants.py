"""ICT rulebook (ict.py, run #52): reproduction with trade dumps, battery per pre-registered H1 cell, variant grid, 3D.

SEALED-DATA CHANGE vs the source: ict.cost24() read the broker spread from data/h1f_<pair>.npz (2026 sealed files)
for the 13 pairs that have one. That file may not be loaded here, so EVERY pair uses the source's own fallback:
median Dukascopy spread by hour (2021+) + commission from the H1 file.  Track-1 R/trade therefore differs from
ict.out for those pairs; the mismatch is reported.  The 2026 holdout block is not run (it had no survivors anyway).
All variants except the 6 pre-registered cells x 2 tracks are EXPLORATORY (seen data).
"""
import sys, itertools, time, os
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_trades import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "ict.py", "def run_cell(")
detect, atr14, pipof, M, scan = L["detect"], L["atr14"], L["pipof"], L["M"], L["scan"]
CELLS = L["CELLS"]; PAIRS = L["PAIRS"]; DATA = L["DATA"]
assert os.environ.get("SURR") == "1"


def bars(s):
    if s in M.PAIRS:
        d = M.load(s); dsp = np.asarray(d["duka_spread"], float)
    else:
        scan.DATA = DATA; d = scan.load(s); dsp = np.asarray(d["spread"], float)
    t = pd.DatetimeIndex(d["t"]); rec = t.year >= 2021
    duka_h = pd.Series(dsp[rec]).groupby(t.hour[rec]).median().reindex(range(24)).ffill().bfill().values
    commv = float(d["commv"])
    keep = t < "2026-01-01"
    hrs = t.hour.values
    tot = duka_h[hrs] + commv
    return dict(t=t.values[keep], o=d["o"][keep], h=d["h"][keep], l=d["l"][keep], c=d["c"][keep],
                cost_px=(tot * pipof(s))[keep], spread_frac=(duka_h[hrs] / np.maximum(tot, 1e-12))[keep])


def detections(Bd, cell):
    t = Bd["t"].astype("datetime64[m]"); ti = pd.DatetimeIndex(t)
    mod = (ti.hour * 60 + ti.minute).values.astype(np.int64)
    day = t.astype("datetime64[D]").astype(np.int64)
    atr = atr14(Bd["h"], Bd["l"], Bd["c"])
    E, SD, ST = detect(Bd["o"], Bd["h"], Bd["l"], Bd["c"], atr, mod, day, 0, CELLS.index(cell))
    o_ = np.argsort(E, kind="stable")
    return E[o_], SD[o_], ST[o_], atr, day, ti.dayofweek.values.astype(np.int64)


H1 = {s: bars(s) for s in PAIRS}
DET = {(s, cell): detections(H1[s], cell) for s in PAIRS for cell in CELLS}
print("loaded + detected", f"{time.time()-T0:.0f}s", flush=True)
rng = np.random.default_rng(20261108)


def run_variant(cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode="orig"):
    frames = []
    for s in PAIRS:
        Bd = H1[s]; E, SD, ST, atr, day, dow = DET[(s, cell)]
        if mode == "orig":
            fl = np.zeros(len(E), np.int64)
        elif mode == "reverse":
            fl = -SD.astype(np.int64)
        else:
            fl = rng.choice(np.array([-1, 1], np.int64), len(E))
        out = execute(Bd["o"], Bd["h"], Bd["l"], Bd["c"], atr, Bd["cost_px"], 0.0, day, dow, E, SD, ST, fl,
                      tgtR, hold, be, trail, 0.25, True)
        frames.append(trades_frame(Bd["t"], s, *out, spread_frac=Bd["spread_frac"]))
    T = pd.concat(frames, ignore_index=True).sort_values("exit_time").reset_index(drop=True)
    return T


# ---------- 1. existing: the 6 pre-registered H1 cells (+ random twin), reproduction table ----------
LEDGER = {"FVG": (-0.061, -0.103), "FVG_KZ": (-0.066, -0.094), "IFVG": (-0.126, -0.171), "IFVG_KZ": (-0.077, -0.139),
          "SWEEP": (-0.123, -0.155), "SWEEP_FVG": (-0.050, -0.056)}
rows, MO = [], {}
repro = ["| cell | ledger R 07-16 / 17-25 (ict.out) | rerun R 07-16 / 17-25 (duka-cost fallback) | rerun gross 07-16 / 17-25 |", "|---|---|---|---|"]
BASE = {}
for cell in CELLS:
    T = run_variant(cell); Tw = run_variant(cell, mode="twin"); BASE[cell] = (T, Tw)
    y = T.entry_time.dt.year
    a, b = T[(y >= 2007) & (y <= 2016)], T[(y >= 2017) & (y <= 2025)]
    repro.append(f"| {cell} | {LEDGER[cell][0]:+.3f} / {LEDGER[cell][1]:+.3f} | {a.r_net.mean():+.3f} / {b.r_net.mean():+.3f} "
                 f"(n {len(a)}/{len(b)}) | {a.r_gross.mean():+.3f} / {b.r_gross.mean():+.3f} |")
    for src_mode, TT in (("orig", T), ("twin", Tw)):
        d, mo = vrow(f"H1_{cell}_t2_h48_be0_tr0_{src_mode}", dict(track="H1", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0,
                     mode=src_mode, cost_mult=1.0, filt="none"), TT, "existing")
        rows.append(d)
        if src_mode == "orig":
            MO[d["variant"]] = mo
(HERE / "REPRODUCTION.md").write_text("# ICT reproduction (H1 track 1)\n\nTolerance: |dR| <= 0.005 R/trade would count as reproduced. "
    "Costs differ by design (h1f broker spread not loadable), so differences are expected for the 13 pairs with h1f files.\n\n"
    + "\n".join(repro) + "\n")
print("\n".join(repro), flush=True)

# ---------- 2. new: exit/direction grid on every cell ----------
TGT, HOLDS, BES, TRS, MODES = [1.0, 1.5, 2.0, 3.0, 0.0], [12, 24, 48, 96], [0.0, 1.0], [0.0, 1.0], ["orig", "reverse"]
for cell, tg, hd, be, tr, md in itertools.product(CELLS, TGT, HOLDS, BES, TRS, MODES):
    if (tg, hd, be, tr, md) == (2.0, 48, 0.0, 0.0, "orig"):
        continue
    T = run_variant(cell, tg, hd, be, tr, md)
    d, mo = vrow(f"H1_{cell}_t{tg}_h{hd}_be{be}_tr{tr}_{md}", dict(track="H1", cell=cell, tgtR=tg, hold=hd, be=be, trail=tr,
                 mode=md, cost_mult=1.0, filt="none"), T, "new")
    rows.append(d); MO[d["variant"]] = mo
print("grid done", len(rows), f"{time.time()-T0:.0f}s", flush=True)

# ---------- 3. new: cost multipliers, session and ATR/price regime filters on the base config ----------
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
for cell in CELLS:
    T = BASE[cell][0]
    for cm in COSTM:
        TT = T.assign(r_net=T.r_gross - cm * T.cost_r)
        d, _ = vrow(f"H1_{cell}_base_cost{cm}", dict(track="H1", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode="orig",
                    cost_mult=cm, filt="none"), TT, "existing" if cm in (1.0,) else "new")
        if cm != 1.0:
            rows.append(d)
    hr = T.entry_time.dt.hour
    for nm, msk in (("asia_0-7", hr < 7), ("london_7-12", (hr >= 7) & (hr < 12)), ("ny_12-17", (hr >= 12) & (hr < 17)), ("late_17-24", hr >= 17)):
        d, mo = vrow(f"H1_{cell}_base_sess_{nm}", dict(track="H1", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode="orig",
                     cost_mult=1.0, filt=f"session {nm} (server hour)"), T[msk.values], "new")
        rows.append(d); MO[d["variant"]] = mo
    # ATR/price regime: tercile of entry ATR / price, terciles fixed on 2007-16 entries
    ap = []
    for s, g in T.groupby("pair"):
        Bd = H1[s]; atr = DET[(s, cell)][3]
        k = np.searchsorted(Bd["t"], g.entry_time.values.astype(Bd["t"].dtype))
        ap.append(pd.Series(atr[k] / Bd["c"][np.maximum(k - 1, 0)], index=g.index))
    ap = pd.concat(ap).reindex(T.index)
    q1, q2 = np.nanquantile(ap[T.entry_time.dt.year <= 2016], [1 / 3, 2 / 3])
    for nm, msk in (("lowvol", ap < q1), ("midvol", (ap >= q1) & (ap < q2)), ("highvol", ap >= q2)):
        d, mo = vrow(f"H1_{cell}_base_{nm}", dict(track="H1", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode="orig",
                     cost_mult=1.0, filt=f"ATR/price tercile {nm} (cuts from 2007-16)"), T[msk.values], "new")
        rows.append(d); MO[d["variant"]] = mo
    # per-pair
    for s, g in T.groupby("pair"):
        d, mo = vrow(f"H1_{cell}_base_pair_{s}", dict(track="H1", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode="orig",
                     cost_mult=1.0, filt=f"pair {s}"), g, "new")
        rows.append(d)

V = pd.DataFrame(rows); N = len(V)
Mmat = pd.concat(MO, axis=1).fillna(0.0)
tsr = V.loc[(V["mode"] == "orig") & (V.cost_mult == 1.0), "sharpe_ann_monthly"].dropna().to_numpy() / np.sqrt(12)
src = f"6 pre-registered H1 cells + 6 M5 cells (PREREGISTERED_ict.md) + variants here: {N} H1 rows total (reruns/ict/VARIANTS.md)"
V.to_csv(ROOT / "metrics/ict_variants_tmp.csv", index=False)

for cell in CELLS:
    T, Tw = BASE[cell]
    m = B.run_battery(T, risk_pct=0.01, n_trials=N + 6, n_trials_source=src, trial_sharpes=tsr,
                      grid_matrix=Mmat.to_numpy(), pbo_max_combos=2000, null_trades=Tw, label=f"ICT {cell} H1, NET (duka-cost fallback)",
                      start="2007-01-01", end="2025-12-31")
    m["notes"].append("pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits")
    g = B.run_battery(T.assign(r_net=T.r_gross), risk_pct=0.01, label=f"ICT {cell} H1, GROSS", start="2007-01-01", end="2025-12-31")
    write_edge(f"ict/{cell}", m, T, gross_metrics=g, extra={
        "ledger headline": f"R/trade 07-16 {LEDGER[cell][0]:+.3f}, 17-25 {LEDGER[cell][1]:+.3f} (ict.out; RUNS.md #52)",
        "reproduction": "reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed)",
        "label": "pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data)"})
    print(cell, "E", m["expectancy_R"], "sh", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)

# ---------- 4. existing: M5 track 2 (exploratory in the source) ----------
DUKA = Path("~/duka/npz")
for s in L["MPAIRS"]:
    z = np.load(DUKA / f"duka_{s}.npz")
    ok = (z["bid_c"] > 0) & (z["ask_c"] > z["bid_c"])
    t = pd.DatetimeIndex(z["t"][ok])
    df = pd.DataFrame({k: (z[f"bid_{k}"][ok] + z[f"ask_{k}"][ok]) / 2 for k in ("o", "h", "l", "c")}, index=t)
    spr = pd.Series((z["ask_c"][ok] - z["bid_c"][ok]) / 1e-4, index=t)
    del z
    g = df.resample("5min"); b = pd.DataFrame(dict(o=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last())).dropna()
    rec = spr.index.year >= 2021
    duka_h = spr[rec].groupby(spr.index[rec].hour).median().reindex(range(24)).ffill().bfill().values
    commv = float(np.ravel(np.load(DATA / f"h1_{s}.npz")["comm"])[0]) if (DATA / f"h1_{s}.npz").exists() else 0.0
    hrs = b.index.hour.values; tot = duka_h[hrs] + commv
    H1[("M5", s)] = dict(t=b.index.values, o=b.o.values, h=b.h.values, l=b.l.values, c=b.c.values, cost_px=tot * 1e-4,
                         spread_frac=duka_h[hrs] / np.maximum(tot, 1e-12))
    del df, b, spr
    print("m5", s, f"{time.time()-T0:.0f}s", flush=True)
m5rows = []
for cell in CELLS:
    for md in ("orig", "twin"):
        fr = []
        for s in L["MPAIRS"]:
            Bd = H1[("M5", s)]
            E, SD, ST, atr, day, dow = detections(Bd, cell)
            fl = np.zeros(len(E), np.int64) if md == "orig" else rng.choice(np.array([-1, 1], np.int64), len(E))
            out = execute(Bd["o"], Bd["h"], Bd["l"], Bd["c"], atr, Bd["cost_px"], 0.0, day, dow, E, SD, ST, fl, 2.0, 48, 0.0, 0.0, 0.25, True)
            fr.append(trades_frame(Bd["t"], s, *out, spread_frac=Bd["spread_frac"]))
        T = pd.concat(fr, ignore_index=True)
        d, _ = vrow(f"M5_{cell}_{md}", dict(track="M5", cell=cell, tgtR=2.0, hold=48, be=0.0, trail=0.0, mode=md, cost_mult=1.0, filt="none"),
                    T, "existing (track 2, exploratory in source)")
        m5rows.append(d)
V = pd.concat([V, pd.DataFrame(m5rows)], ignore_index=True)
V.to_csv(ROOT / "metrics/ict/variants.csv", index=False)
os.remove(ROOT / "metrics/ict_variants_tmp.csv")

# ---------- 3D ----------
for cell in ("FVG", "SWEEP_FVG"):
    b = V[(V.track == "H1") & (V.cell == cell) & (V.be == 0) & (V.trail == 0) & (V["mode"] == "orig") & (V.filt == "none") & (V.cost_mult == 1.0)]
    Z = np.array([[b[(b.tgtR == tg) & (b.hold == hd)].expectancy_R.mean() for tg in TGT] for hd in HOLDS])
    surface("ict", f"{cell}_surface_target_x_hold_meanR", [str(x) if x else "none" for x in TGT], HOLDS, Z, "target (R; none = time exit)",
            "max hold (H1 bars)", "net mean R/trade", f"ICT {cell}: every exit cell negative ({np.nanmax(Z):+.3f} best) - no exit rescues it",
            mark=("2.0", 48), x_is_cat=True, subtitle="EXPLORATORY (seen data). 19 pairs H1 2007-25, no BE/trail, cost 1x")
    Zs = np.array([[b[(b.tgtR == tg) & (b.hold == hd)].sharpe_ann_monthly.mean() for tg in TGT] for hd in HOLDS])
    surface("ict", f"{cell}_surface_target_x_hold_sharpe", [str(x) if x else "none" for x in TGT], HOLDS, Zs, "target (R)",
            "max hold (H1 bars)", "net Sharpe (ann., 1% risk)", f"ICT {cell}: {describe_surface(Zs, (2, 2), 'Sharpe')}",
            mark=("2.0", 48), x_is_cat=True, subtitle="EXPLORATORY")
cm_rows = V[(V.track == "H1") & V.variant.str.contains("_base_cost|_t2_h48_be0_tr0_orig")]
Zc = np.array([[cm_rows[(cm_rows.cell == c) & (cm_rows.cost_mult == m_)].expectancy_R.iloc[0] for c in CELLS] for m_ in COSTM])
surface("ict", "cost_x_cell_meanR", CELLS, COSTM, Zc, "pre-registered cell", "cost multiplier", "net mean R/trade",
        "ICT: gross (0x cost) already <= ~0 for every cell; costs only deepen the loss", mark=("FVG", 1.0), x_is_cat=True,
        subtitle="Zero plane drawn. 1x = duka-spread fallback + commission")
yrs = list(range(2007, 2026))
Zt = np.array([[BASE[c][0][BASE[c][0].exit_time.dt.year == y].r_net.sum() for c in CELLS] for y in yrs])
surface("ict", "time_year_x_cell_netR", CELLS, yrs, Zt, "pre-registered cell", "year", "net R (sum, pooled pairs)",
        "ICT by year: negative in nearly every year for every cell", mark=("FVG", 2007), x_is_cat=True,
        subtitle="Pre-registered cells (confirmatory FAIL) - not exploratory")
print("done", len(V), f"{time.time()-T0:.0f}s")
