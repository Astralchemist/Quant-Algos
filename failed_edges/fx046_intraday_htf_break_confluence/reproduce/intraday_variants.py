"""Intraday confluence (intraday.py, run #57): reproduction with trade dumps, battery, variants, 3D.

SEALED-DATA CHANGE: intraday.load() read the FX commission from data/h1f_<pair>.npz.  Here the commission comes from
data/h1_<pair>.npz (same field, pre-2026 file).  FX rows were 'reported' in the source (JUDGED = gold + crypto).
Data < 2026-01-01 as in the source (the 2026 crypto holdout block is not run: no survivors).  New variants EXPLORATORY."""
import sys, itertools, time, os
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
sys.path.insert(0, "~/failed-edges/reruns")
from _c_trades import *  # noqa
from lib3d import surface, describe_surface

HERE = Path(__file__).parent
T0 = time.time()
L = load_defs(HERE / "intraday.py", "def load(")
M15, DATA, FXP, CRYPTO, CELLS = L["M15"], L["DATA"], L["FXP"], L["CRYPTO"], L["CELLS"]
L2 = load_defs(HERE / "intraday.py", "@njit")      # levels()
levels = L2["levels"]
HOLD0, VAL0 = L["HOLD0"], L["VAL0"]


def load(s):
    z = np.load(M15 / f"{s}.npz")
    t = z["t"].astype("datetime64[m]")
    if s == "XAUUSD":
        comm_px = float(np.ravel(np.load(DATA / "h1_XAUUSD.npz")["comm"])[0]) * 0.1; cls = "GOLD"
    elif s in FXP:
        comm_px = float(np.ravel(np.load(DATA / f"h1_{s}.npz")["comm"])[0]) * 1e-4; cls = "FX"
    else:
        comm_px = 0.0; cls = "CRYPTO"
    return dict(t=t, o=z["o"], h=z["h"], l=z["l"], c=z["c"], sp=np.nan_to_num(z["spread"]), comm=comm_px, cls=cls)


@njit(cache=True)
def sim(o, h, l, c, sp, comm, fee, PDH, PDL, PWH, PWL, atr, dk, wk, last, cell, flip, tgtR, be, stopk, tol, revall):
    """intraday.sim + params (tgtR 0 = end-of-day exit, be, stop buffer, retest tolerance, reverse-all) and full outputs."""
    n = len(c); m = 0
    K = np.empty(n, np.int64); Q = np.empty(n, np.int64); S = np.empty(n, np.int64)
    G = np.empty(n); CS = np.empty(n); CC = np.empty(n); CF = np.empty(n); MAE = np.empty(n); MFE = np.empty(n)
    curd = -1; curw = -1; wb = 0; db = 0; usedL = False; usedS = False; busy = -1; ev = 0
    for k in range(1, n - 1):
        if wk[k] != curw:
            curw = wk[k]; wb = 0
        if dk[k] != curd:
            curd = dk[k]; db = 0; usedL = False; usedS = False
        a = atr[k]
        ok = not (np.isnan(a) or np.isnan(PDH[k]) or np.isnan(PWH[k]))
        side = 0; lvl = 0.0
        if ok and k > busy and not last[k] and dk[k + 1] == dk[k]:
            for sd in (1, -1):
                if (sd == 1 and usedL) or (sd == -1 and usedS): continue
                if cell == 0:
                    Lv = PWH[k] if sd == 1 else PWL[k]
                    if wb == sd and ((sd == 1 and l[k] <= Lv + tol * a and c[k] > Lv) or (sd == -1 and h[k] >= Lv - tol * a and c[k] < Lv)):
                        side = sd; lvl = Lv
                elif cell == 1 or cell == 3:
                    Lv = PDH[k] if sd == 1 else PDL[k]
                    if (cell == 3 or wb == sd) and ((sd == 1 and c[k] > Lv) or (sd == -1 and c[k] < Lv)):
                        side = sd; lvl = Lv
                else:
                    Lv = PDH[k] if sd == 1 else PDL[k]
                    if db == sd and ((sd == 1 and l[k] <= Lv + tol * a and c[k] > Lv) or (sd == -1 and h[k] >= Lv - tol * a and c[k] < Lv)):
                        side = sd; lvl = Lv
                if side != 0:
                    break
        if ok:
            if c[k] > PWH[k]: wb = 1
            elif c[k] < PWL[k]: wb = -1
            if c[k] > PDH[k]: db = 1
            elif c[k] < PDL[k]: db = -1
        if side == 0: continue
        if side == 1: usedL = True
        else: usedS = True
        ev += 1
        e = k + 1; entry = o[e]; stop = lvl - side * stopk * a
        risk = (entry - stop) * side
        if risk < 0.05 * a: continue
        if flip[ev % len(flip)] != 0:
            side = flip[ev % len(flip)]; stop = entry - side * risk
        if revall:
            side = -side; stop = entry - side * risk
        tgt = entry + side * tgtR * risk
        q = e; px = c[e]; best = 0.0; worst = 0.0; cur = stop
        while True:
            if q > e and ((side > 0 and o[q] <= cur) or (side < 0 and o[q] >= cur)):
                px = o[q]; break
            adv = ((l[q] if side > 0 else h[q]) - entry) * side / risk
            if adv < worst: worst = adv
            if (side > 0 and l[q] <= cur) or (side < 0 and h[q] >= cur):
                px = cur; break
            fav = ((h[q] if side > 0 else l[q]) - entry) * side / risk
            if tgtR > 0 and fav >= tgtR:
                px = tgt; best = tgtR; break
            if fav > best: best = fav
            if be > 0 and best >= be:
                if (side > 0 and entry > cur) or (side < 0 and entry < cur): cur = entry
            if last[q] or q >= n - 1:
                px = c[q]; break
            q += 1
        K[m] = e; Q[m] = q; S[m] = side; G[m] = (px - entry) * side / risk
        CS[m] = sp[k] / risk; CC[m] = comm / risk; CF[m] = fee * 2 * entry / risk
        MAE[m] = min(worst, G[m]); MFE[m] = max(best, G[m]); m += 1
        busy = q
    return K[:m], Q[:m], S[:m], G[:m], CS[:m], CC[:m], CF[:m], MAE[:m], MFE[:m]


INST = {s: load(s) for s in ["XAUUSD"] + CRYPTO + FXP}
IDX = {s: i for i, s in enumerate(INST)}
LV = {s: levels(B_) for s, B_ in INST.items()}
print("loaded", f"{time.time()-T0:.0f}s", flush=True)


def run(s, ci, fee, tw=None, tgtR=2.0, be=0.0, stopk=0.25, tol=0.1, revall=False):
    B_ = INST[s]
    r = np.random.default_rng(20261108 + IDX[s])
    lv = levels(B_, r) if tw == "level" else LV[s]
    flip = r.choice(np.array([-1, 1], np.int64), 400000) if tw == "dir" else np.zeros(1, np.int64)
    K, Q, S, G, CS, CC, CF, MAE, MFE = sim(B_["o"], B_["h"], B_["l"], B_["c"], B_["sp"], B_["comm"], fee, *lv, ci, flip,
                                           tgtR, be, stopk, tol, revall)
    t = B_["t"]
    df = pd.DataFrame({"pair": s, "cls": B_["cls"], "entry_time": pd.DatetimeIndex(t[K]), "exit_time": pd.DatetimeIndex(t[Q]),
                       "side": S, "r_gross": G, "cost_spread_r": CS, "cost_comm_r": CC + CF, "mae_r": MAE, "mfe_r": MFE})
    df["cost_r"] = CS + CC + CF
    df["r_net"] = G - df.cost_r
    return df[df.entry_time < pd.Timestamp(HOLD0)]


def group(ci, grp, tw=None, **kw):
    fr = []
    for s, B_ in INST.items():
        if grp == "JUDGED" and B_["cls"] == "FX": continue
        if grp in ("GOLD", "CRYPTO", "FX") and B_["cls"] != grp: continue
        if grp == "CRYPTO_fee10" and B_["cls"] != "CRYPTO": continue
        fee = 0.0 if B_["cls"] != "CRYPTO" else (0.0010 if grp == "CRYPTO_fee10" else 0.0005)
        fr.append(run(s, ci, fee, tw, **kw))
    return pd.concat(fr, ignore_index=True).sort_values("exit_time").reset_index(drop=True)


LEDGER = {0: (-0.008, -0.014), 1: (-0.034, 0.001), 2: (-0.071, -0.021), 3: (-0.052, -0.001)}
rows, MO, BASE = [], {}, {}
rep = ["| cell | JUDGED ledger disc / val (intraday.out) | rerun disc / val | n disc/val | FX ledger all | FX rerun |", "|---|---|---|---|---|---|"]
FXLED = {0: -0.162, 1: -0.151, 2: -0.158, 3: -0.171}
for ci, name in enumerate(CELLS):
    T = group(ci, "JUDGED"); Td = group(ci, "JUDGED", "dir"); Tl = group(ci, "JUDGED", "level")
    Tfx = group(ci, "FX")
    BASE[ci] = (T, Td, Tl)
    dsc = T.entry_time < pd.Timestamp(VAL0)
    rep.append(f"| {name} | {LEDGER[ci][0]:+.3f} / {LEDGER[ci][1]:+.3f} | {T.r_net[dsc].mean():+.3f} / {T.r_net[~dsc].mean():+.3f} | "
               f"{dsc.sum()}/{(~dsc).sum()} | {FXLED[ci]:+.3f} | {Tfx.r_net.mean():+.3f} |")
    for grp, TT in (("JUDGED", T), ("JUDGED_dirtwin", Td), ("JUDGED_leveltwin", Tl), ("FX", Tfx), ("GOLD", group(ci, "GOLD")),
                    ("CRYPTO", group(ci, "CRYPTO")), ("CRYPTO_fee10", group(ci, "CRYPTO_fee10"))):
        d, mo = vrow(f"C{ci+1}_{grp}_t2_be0_stop0.25_tol0.1", dict(cell=f"C{ci+1}", grp=grp, tgtR=2.0, be=0.0, stopk=0.25, tol=0.1,
                     mode="orig", cost_mult=1.0), TT, "existing")
        rows.append(d)
        if grp == "JUDGED": MO[d["variant"]] = mo
(HERE / "REPRODUCTION.md").write_text("# Intraday confluence reproduction\n\nTolerance 0.002 R/trade (JUDGED uses no h1f input, so it should match "
                                      "exactly; FX commission source changed h1f -> h1).\n\n" + "\n".join(rep) + "\n")
print("\n".join(rep), flush=True)

TGT, BES, SKS, TOLS = [1.0, 1.5, 2.0, 3.0, 0.0], [0.0, 1.0], [0.1, 0.25, 0.5, 1.0], [0.05, 0.1, 0.25]
for ci, tg, be, sk, tol, rev in itertools.product(range(4), TGT, BES, SKS, TOLS, (False, True)):
    if (tg, be, sk, tol, rev) == (2.0, 0.0, 0.25, 0.1, False):
        continue
    if ci in (1, 3) and tol != 0.1:      # tolerance only used by the retest cells C1, C3
        continue
    T = group(ci, "JUDGED", tgtR=tg, be=be, stopk=sk, tol=tol, revall=rev)
    d, mo = vrow(f"C{ci+1}_JUDGED_t{tg}_be{be}_stop{sk}_tol{tol}_{'rev' if rev else 'orig'}", dict(cell=f"C{ci+1}", grp="JUDGED", tgtR=tg,
                 be=be, stopk=sk, tol=tol, mode="reverse" if rev else "orig", cost_mult=1.0), T, "new")
    rows.append(d); MO[d["variant"]] = mo
print("grid", len(rows), f"{time.time()-T0:.0f}s", flush=True)
COSTM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
for ci in range(4):
    T = BASE[ci][0]
    for cm in COSTM:
        if cm == 1.0: continue
        d, _ = vrow(f"C{ci+1}_JUDGED_base_cost{cm}", dict(cell=f"C{ci+1}", grp="JUDGED", tgtR=2.0, be=0.0, stopk=0.25, tol=0.1, mode="orig",
                    cost_mult=cm), T.assign(r_net=T.r_gross - cm * T.cost_r), "new")
        rows.append(d)
    hr = T.entry_time.dt.hour
    for nm, msk in (("00-08", hr < 8), ("08-13", (hr >= 8) & (hr < 13)), ("13-18", (hr >= 13) & (hr < 18)), ("18-24", hr >= 18)):
        d, mo = vrow(f"C{ci+1}_JUDGED_base_sess{nm}", dict(cell=f"C{ci+1}", grp="JUDGED", tgtR=2.0, be=0.0, stopk=0.25, tol=0.1, mode="orig",
                     cost_mult=1.0, filt=f"entry hour {nm} (data clock)"), T[msk.values], "new")
        rows.append(d); MO[d["variant"]] = mo
    for s, g in T.groupby("pair"):
        d, _ = vrow(f"C{ci+1}_base_inst_{s}", dict(cell=f"C{ci+1}", grp=s, tgtR=2.0, be=0.0, stopk=0.25, tol=0.1, mode="orig", cost_mult=1.0), g, "new")
        rows.append(d)
V = pd.DataFrame(rows); N = len(V)
Mmat = pd.concat(MO, axis=1).fillna(0.0)
tsr = V.loc[(V["mode"] == "orig") & (V.cost_mult == 1.0) & (V.grp == "JUDGED"), "sharpe_ann_monthly"].dropna().to_numpy() / np.sqrt(12)
src = f"4 pre-registered cells (PREREGISTERED_intraday.md) + {N-4} variant rows here (incl. reported groups and twins)"
for ci, name in enumerate(CELLS):
    T, Td, Tl = BASE[ci]
    m = B.run_battery(T, risk_pct=0.01, n_trials=N, n_trials_source=src, trial_sharpes=tsr, grid_matrix=Mmat.to_numpy(),
                      pbo_max_combos=2000, null_trades=Td, label=f"Intraday {name} JUDGED (gold+crypto), NET", start=T.entry_time.min(),
                      end="2025-12-31")
    m["pseudo_level_twin_mean_R"] = float(Tl.r_net.mean())
    m["notes"].append("risk 1% per trade (PRIOR); null_twin = random direction; pseudo_level_twin = randomly shifted levels (both prereg nulls); "
                      "crypto fee 0.05%/side PRIOR in cost_comm_r")
    g = B.run_battery(T.assign(r_net=T.r_gross), risk_pct=0.01, label=f"Intraday {name} GROSS", start=T.entry_time.min(), end="2025-12-31")
    write_edge(f"intraday_confluence/C{ci+1}", m, T, gross_metrics=g, extra={
        "ledger headline": f"JUDGED R/trade disc {LEDGER[ci][0]:+.3f} val {LEDGER[ci][1]:+.3f} (intraday.out; RUNS.md #57)",
        "label": "pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data)"})
    print(name, "E", m["expectancy_R"], "sh", m["sharpe_ann_monthly"], "dsr", m.get("dsr"), "pbo", m.get("pbo"), "dd", m["max_dd_pct"], flush=True)
V.to_csv(ROOT / "metrics/intraday_confluence/variants.csv", index=False)

for ci in (0, 3):
    b = V[(V.cell == f"C{ci+1}") & (V.grp == "JUDGED") & (V.be == 0) & (V["mode"] == "orig") & (V.cost_mult == 1.0) & (V.tol == 0.1)
          & ~V.variant.str.contains("sess")]
    Z = np.array([[b[(b.tgtR == tg) & (b.stopk == sk)].sharpe_ann_monthly.mean() for tg in TGT] for sk in SKS])
    surface("intraday_confluence", f"C{ci+1}_surface_target_x_stop_sharpe", [str(t) if t else "EOD" for t in TGT], SKS, Z,
            "target (R; EOD = day-end exit)", "stop buffer (x daily ATR)", "net Sharpe (ann., 1% risk)",
            f"Intraday C{ci+1}: {describe_surface(Z, (1, 2), 'Sharpe')}", mark=("2.0", 0.25), x_is_cat=True,
            subtitle="EXPLORATORY (seen data). gold + crypto M15, no BE, cost 1x (crypto fee 0.05%)")
Zc = []
for cm in COSTM:
    Zc.append([V[(V.cell == f"C{ci+1}") & (V.cost_mult == cm) & (V.grp == "JUDGED") & (V.variant.str.contains("_base_cost") |
              V.variant.str.endswith("_JUDGED_t2_be0_stop0.25_tol0.1"))].expectancy_R.iloc[0] for ci in range(4)])
surface("intraday_confluence", "cost_x_cell_meanR", [f"C{i+1}" for i in range(4)], COSTM, np.array(Zc), "pre-registered cell",
        "cost multiplier", "net mean R/trade", "Intraday: gross only +0.00..+0.05 R/trade; at 1x cost every cell is negative",
        mark=("C1", 1.0), x_is_cat=True, subtitle="Zero plane drawn. JUDGED group (gold + crypto)")
yrs = list(range(2011, 2026))
Zt = np.array([[BASE[ci][0].pipe(lambda T: T[T.exit_time.dt.year == y].r_net.sum()) for ci in range(4)] for y in yrs])
surface("intraday_confluence", "time_year_x_cell_netR", [f"C{i+1}" for i in range(4)], yrs, Zt, "pre-registered cell", "year",
        "net R (sum)", "Intraday by year: no cell is positive in most years; C3/C4 lose most in 2021-23", mark=("C1", 2017),
        x_is_cat=True, subtitle="Pre-registered cells, JUDGED group")
print("done", N, f"{time.time()-T0:.0f}s")
