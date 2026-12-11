"""Prior-period break continuation (continuation.py, run #56): reproduction with trade dumps, battery, variants, 3D.

SEALED-DATA CHANGE: continuation.fx_costs() read data/h1f_<pair>.npz (incl. gold h1f_XAUUSD) for the broker spread.
Not loadable here, so every FX pair and gold use the source's fallback (median Dukascopy/H1-file spread by hour 2021+
plus commission).  Crypto is cut at 2026-11-07 (forward data after).  Gold H1 holds daily bars before 2016
(RUNS.md inconsistency #4) - kept as in the source, flagged.  2026 holdout block not run (no survivors).
Pre-registered: 4 FX cells (D/W x time/2R); gold and crypto rows were 'reported'.  Everything else EXPLORATORY."""
import sys, itertools, time, os
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
sys.path.insert(0, "~/failed-edges/reruns")
from _c_trades import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "continuation.py", "@njit")
M, scan, DATA, CRY, FX = L["M"], L["scan"], L["DATA"], L["CRY"], L["FX"]
levels, pipof = L["levels"], L["pipof"]
assert os.environ.get("SURR") == "1"


def load(s):
    if s in FX or s == "XAUUSD":
        if s in M.PAIRS: d = M.load(s)
        else: scan.DATA = DATA; d = scan.load(s)
        H = pd.DataFrame(dict(o=d["o"], h=d["h"], l=d["l"], c=d["c"]), index=pd.DatetimeIndex(d["t"]))
        t = pd.DatetimeIndex(d["t"]); rec = t.year >= 2021
        dsp = np.asarray(d["duka_spread"] if "duka_spread" in d else d["spread"], float)
        duka_h = pd.Series(dsp[rec]).groupby(t.hour[rec]).median().reindex(range(24)).ffill().bfill().values
        commv = float(d["commv"])
        swp = max(-d["swap_lv"], -d["swap_sv"], 0.0)
        H = H[H.index < "2026-01-01"]
        if s == "XAUUSD": H = H[H.index >= "2008-01-01"]
        H = H[~H.index.duplicated()].sort_index()
        return H, duka_h, commv, swp, ("GOLD" if s == "XAUUSD" else "FX")
    z = np.load(CRY / f"{s}.npz")
    H = pd.DataFrame(dict(o=z["o"], h=z["h"], l=z["l"], c=z["c"]), index=pd.DatetimeIndex(z["t"]))
    H = H[H.index < "2026-11-07"]
    return H[~H.index.duplicated()].sort_index(), None, 0.0, 0.0, "CRYPTO"


@njit(cache=True)
def events(c, ph, pl, atr, pid, stopk):
    n = len(c); J = np.empty(n, np.int64); S = np.empty(n, np.int64); ST = np.empty(n); m = 0
    cur = -1; dl = False; ds = False
    for j in range(1, n - 1):
        if pid[j] != cur:
            cur = pid[j]; dl = False; ds = False
        if np.isnan(ph[j]) or np.isnan(atr[j]): continue
        side = 0
        if not dl and c[j] > ph[j]:
            dl = True; side = 1; lvl = ph[j]
        elif not ds and c[j] < pl[j]:
            ds = True; side = -1; lvl = pl[j]
        if side == 0: continue
        J[m] = j + 1; S[m] = side; ST[m] = lvl - side * stopk * atr[j]; m += 1
    return J[:m], S[:m], ST[:m]


INST = {s: load(s) for s in FX + ["XAUUSD"] + sorted(p.stem for p in CRY.glob("*.npz"))}
PRE = {}
for s, (H, duka_h, commv, swp, cls) in INST.items():
    ti = H.index
    if cls == "CRYPTO":
        cost_px = H.o.values * 0.002; sfrac = np.ones(len(H))
    else:
        tot = duka_h[ti.hour.values] + commv
        cost_px = tot * pipof(s); sfrac = duka_h[ti.hour.values] / np.maximum(tot, 1e-12)
    day = ti.values.astype("datetime64[D]").astype(np.int64); dow = ti.dayofweek.values.astype(np.int64)
    PRE[s] = dict(cost_px=cost_px, sfrac=sfrac, day=day, dow=dow, swc=swp * pipof(s), lv={})
    for tf in ("D", "W"):
        ph, pl, atr, pid = levels(H, tf)
        PRE[s]["lv"][tf] = (ph, pl, atr, pid, np.r_[np.nan, atr[:-1]])
print("loaded", f"{time.time()-T0:.0f}s", flush=True)
rng = np.random.default_rng(20261108)
HOLD0 = {"D": 24, "W": 120}


def run_variant(cls, tf, tgtR, holdm=1.0, stopk=0.5, be=0.0, trail=0.0, mode="orig"):
    fr = []
    for s, (H, _, _, _, c_) in INST.items():
        if c_ != cls: continue
        P = PRE[s]; ph, pl, atr, pid, atr_prev = P["lv"][tf]
        E, SD, ST = events(H.c.values, ph, pl, atr, pid, stopk)
        fl = np.zeros(len(E), np.int64) if mode == "orig" else (-SD if mode == "reverse" else rng.choice(np.array([-1, 1], np.int64), len(E)))
        out = execute(H.o.values, H.h.values, H.l.values, H.c.values, atr_prev, P["cost_px"], P["swc"], P["day"], P["dow"],
                      E, SD, ST, fl.astype(np.int64), tgtR, int(HOLD0[tf] * holdm), be, trail, 0.1, True)
        fr.append(trades_frame(H.index.values, s, *out, spread_frac=P["sfrac"]))
    return pd.concat(fr, ignore_index=True).sort_values("exit_time").reset_index(drop=True)


LEDGER = {("D", "time"): (-0.044, -0.067), ("D", "2R"): (-0.045, -0.065), ("W", "time"): (-0.059, -0.104), ("W", "2R"): (-0.056, -0.092)}
LEDGER_OTHER = {("D", "time"): (0.034, -0.035), ("D", "2R"): (0.006, -0.044), ("W", "time"): (0.106, 0.088), ("W", "2R"): (0.065, 0.034)}
rows, MO, BASE = [], {}, {}
rep = ["| cell | class | ledger R/trade (continuation.out) | rerun net | rerun gross | n |", "|---|---|---|---|---|---|"]
for (tf, ex), cls in itertools.product(LEDGER, ("FX", "GOLD", "CRYPTO")):
    tg = 2.0 if ex == "2R" else 0.0
    T = run_variant(cls, tf, tg); Tw = run_variant(cls, tf, tg, mode="twin"); BASE[(tf, ex, cls)] = (T, Tw)
    if cls == "FX":
        y = T.entry_time.dt.year
        a, b = T[(y >= 2007) & (y <= 2016)], T[(y >= 2017) & (y <= 2025)]
        rep.append(f"| {tf} {ex} | FX | 07-16 {LEDGER[(tf, ex)][0]:+.3f} / 17-25 {LEDGER[(tf, ex)][1]:+.3f} | {a.r_net.mean():+.3f} / {b.r_net.mean():+.3f} | "
                   f"{a.r_gross.mean():+.3f} / {b.r_gross.mean():+.3f} | {len(a)}/{len(b)} |")
    else:
        lv = LEDGER_OTHER[(tf, ex)][0 if cls == "GOLD" else 1]
        rep.append(f"| {tf} {ex} | {cls} | all {lv:+.3f} | {T.r_net.mean():+.3f} | {T.r_gross.mean():+.3f} | {len(T)} |")
    for md, TT in (("orig", T), ("twin", Tw)):
        d, mo = vrow(f"{cls}_{tf}_{ex}_stop0.5_be0_tr0_{md}", dict(cls=cls, tf=tf, tgtR=tg, holdm=1.0, stopk=0.5, be=0.0, trail=0.0,
                     mode=md, cost_mult=1.0, filt="none"), TT, "existing" if cls == "FX" else "existing (reported, not judged)")
        rows.append(d)
        if md == "orig": MO[d["variant"]] = mo
(HERE / "REPRODUCTION.md").write_text("# Continuation reproduction\n\nTolerance 0.005 R/trade. FX/gold costs differ by design "
                                      "(sealed h1f broker spread replaced by the source's Dukascopy fallback); crypto cut at 2026-11-07.\n\n" + "\n".join(rep) + "\n")
print("\n".join(rep), flush=True)

TGT, HM, SK, BES, MODES = [0.0, 1.0, 1.5, 2.0, 3.0], [0.5, 1.0, 2.0], [0.25, 0.5, 1.0], [0.0, 1.0], ["orig", "reverse"]
for cls, tf, tg, hm, sk, be, md in itertools.product(("FX", "GOLD", "CRYPTO"), ("D", "W"), TGT, HM, SK, BES, MODES):
    if hm == 1.0 and sk == 0.5 and be == 0.0 and md == "orig" and tg in (0.0, 2.0):
        continue
    T = run_variant(cls, tf, tg, hm, sk, be, 0.0, md)
    d, mo = vrow(f"{cls}_{tf}_t{tg}_hm{hm}_stop{sk}_be{be}_{md}", dict(cls=cls, tf=tf, tgtR=tg, holdm=hm, stopk=sk, be=be, trail=0.0,
                 mode=md, cost_mult=1.0, filt="none"), T, "new")
    rows.append(d); MO[d["variant"]] = mo
print("grid", len(rows), f"{time.time()-T0:.0f}s", flush=True)
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
for (tf, ex, cls), (T, _) in BASE.items():
    for cm in COSTM:
        if cm == 1.0: continue
        TT = T.assign(r_net=T.r_gross - cm * (T.cost_r + T.cost_swap_r))
        d, _ = vrow(f"{cls}_{tf}_{ex}_cost{cm}", dict(cls=cls, tf=tf, tgtR=2.0 if ex == "2R" else 0.0, holdm=1.0, stopk=0.5, be=0.0,
                    trail=0.0, mode="orig", cost_mult=cm, filt="none"), TT, "new")
        rows.append(d)
    if cls == "FX":
        T = BASE[(tf, ex, cls)][0]
        for s, g in T.groupby("pair"):
            d, _ = vrow(f"{cls}_{tf}_{ex}_pair_{s}", dict(cls=cls, tf=tf, tgtR=2.0 if ex == "2R" else 0.0, holdm=1.0, stopk=0.5, be=0.0,
                        trail=0.0, mode="orig", cost_mult=1.0, filt=f"pair {s}"), g, "new")
            rows.append(d)
V = pd.DataFrame(rows); N = len(V)
V.to_csv(ROOT / "metrics/continuation_variants_tmp.csv", index=False)
Mmat = pd.concat({k: v for k, v in MO.items() if k.startswith("FX_")}, axis=1).fillna(0.0)
tsr = V.loc[(V["mode"] == "orig") & (V.cost_mult == 1.0) & (V.cls == "FX"), "sharpe_ann_monthly"].dropna().to_numpy() / np.sqrt(12)
src = f"4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: {N} rows total, FX columns in PBO {Mmat.shape[1]}"
for (tf, ex, cls) in [("D", "time", "FX"), ("D", "2R", "FX"), ("W", "time", "FX"), ("W", "2R", "FX"), ("W", "time", "CRYPTO"), ("W", "time", "GOLD")]:
    T, Tw = BASE[(tf, ex, cls)]
    st, en = ("2007-01-01", "2025-12-31") if cls == "FX" else ((T.entry_time.min(), T.exit_time.max()))
    m = B.run_battery(T, risk_pct=0.01, n_trials=N, n_trials_source=src, trial_sharpes=tsr,
                      grid_matrix=Mmat.to_numpy() if cls == "FX" else None, pbo_max_combos=2000, null_trades=Tw,
                      label=f"Continuation {tf} {ex} {cls}, NET", start=st, end=en)
    m["notes"].append("risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)")
    if cls == "GOLD": m["notes"].append("gold H1 file holds DAILY bars before 2016 (RUNS.md #4): pre-2016 gold rows are not H1")
    g = B.run_battery(T.assign(r_net=T.r_gross), risk_pct=0.01, label=f"Continuation {tf} {ex} {cls}, GROSS", start=st, end=en)
    write_edge(f"continuation/{tf}_{ex}_{cls}", m, T, gross_metrics=g, extra={
        "ledger headline": f"FX {tf} {ex}: 07-16 {LEDGER[(tf, ex)][0]:+.3f}, 17-25 {LEDGER[(tf, ex)][1]:+.3f} R/trade (continuation.out; RUNS.md #56)",
        "label": ("pre-registered FX cell = confirmatory FAIL" if cls == "FX" else "reported, not judged in source") + "; variants EXPLORATORY"})
    print(tf, ex, cls, "E", m["expectancy_R"], "sh", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)
V.to_csv(ROOT / "metrics/continuation/variants.csv", index=False)
os.remove(ROOT / "metrics/continuation_variants_tmp.csv")

# 3D
for cls in ("FX", "CRYPTO"):
    b = V[(V.cls == cls) & (V.tf == "W") & (V.be == 0) & (V["mode"] == "orig") & (V.cost_mult == 1.0) & (V.filt == "none") & (V.holdm == 1.0)]
    Z = np.array([[b[(b.tgtR == tg) & (b.stopk == sk)].sharpe_ann_monthly.mean() for tg in TGT] for sk in SK])
    surface("continuation", f"{cls}_W_surface_target_x_stop_sharpe", [str(t) if t else "time" for t in TGT], SK, Z,
            "target (R; time = no target)", "stop beyond level (x ATR)", "net Sharpe (ann., 1% risk)",
            f"Continuation weekly {cls}: {describe_surface(Z, (1, 0), 'Sharpe')}", mark=("time", 0.5), x_is_cat=True,
            subtitle="EXPLORATORY (seen data). hold 120 h, no BE, cost 1x")
for cls in ("FX", "CRYPTO"):
    rws = []
    for cm in COSTM:
        rr = []
        for tf, ex in LEDGER:
            vv = V[(V.cls == cls) & (V.tf == tf) & (V.cost_mult == cm) & (V.variant.str.contains(f"_{tf}_{ex}_cost") | V.variant.str.contains(f"_{tf}_{ex}_stop0.5_be0_tr0_orig"))]
            rr.append(vv.expectancy_R.iloc[0])
        rws.append(rr)
    surface("continuation", f"{cls}_cost_x_cell_meanR", [f"{a} {b}" for a, b in LEDGER], COSTM, np.array(rws), "cell (period, exit)",
            "cost multiplier", "net mean R/trade",
            f"Continuation {cls}: " + ("gross is already negative - no cost level helps" if cls == "FX" else "daily cells die at 0.5x fees; weekly time-exit stays positive to 3x (reported cell, never confirmed)"),
            mark=("W time", 1.0), x_is_cat=True, subtitle="Zero plane drawn")
yrs = list(range(2007, 2026))
Zt = np.array([[BASE[(tf, ex, "FX")][0].pipe(lambda T: T[T.exit_time.dt.year == y].r_net.sum()) for tf, ex in LEDGER] for y in yrs])
surface("continuation", "FX_time_year_x_cell_netR", [f"{a} {b}" for a, b in LEDGER], yrs, Zt, "pre-registered cell", "year",
        "net R (sum, 19 pairs)", "Continuation FX by year: losses in almost every year, all four cells", mark=("D time", 2007), x_is_cat=True,
        subtitle="Pre-registered cells (confirmatory FAIL)")
print("done", N, f"{time.time()-T0:.0f}s")
