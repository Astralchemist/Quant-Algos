"""Frozen scoring for PREREGISTERED_intraday.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && python3 intraday.py | tee intraday.out
"""
import math
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
from scipy import stats as SS

M15 = Path("~/Development/algo-scan/data_m15"); DATA = Path("~/Development/algo-scan/data")
FXP = ["USDCAD", "GBPCAD", "EURAUD", "AUDCAD", "EURCAD"]
CRYPTO = sorted(p.stem for p in M15.glob("*USDT.npz"))
CELLS = ["C1 W-bias+PWH retest", "C2 W-bias+PDH break", "C3 D-bias+PDH retest", "C4 PDH break (no HTF)"]
BAR = SS.norm.ppf(1 - 0.05 / 4)
VAL0, HOLD0, HOLD1 = np.datetime64("2024-01-01"), np.datetime64("2026-01-01"), np.datetime64("2026-11-08")


def load(s):
    z = np.load(M15 / f"{s}.npz")
    t = z["t"].astype("datetime64[m]")
    if s == "XAUUSD":
        comm_px = float(np.ravel(np.load(DATA / "h1_XAUUSD.npz")["comm"])[0]) * 0.1; cls = "GOLD"
    elif s in FXP:
        comm_px = float(np.ravel(np.load(DATA / f"h1f_{s}.npz")["comm"])[0]) * 1e-4; cls = "FX"
    else:
        comm_px = 0.0; cls = "CRYPTO"
    return dict(t=t, o=z["o"], h=z["h"], l=z["l"], c=z["c"], sp=np.nan_to_num(z["spread"]), comm=comm_px, cls=cls)


def levels(B, rng_off=None):
    t = B["t"]; day = t.astype("datetime64[D]"); dk = day.astype(np.int64)
    wk = (day - ((dk + 3) % 7).astype("timedelta64[D]")).astype(np.int64)
    df = pd.DataFrame(dict(h=B["h"], l=B["l"], c=B["c"], d=dk, w=wk))
    Dg = df.groupby("d").agg(h=("h", "max"), l=("l", "min"), c=("c", "last"))
    pc = Dg.c.shift(1)
    tr = np.maximum(Dg.h - Dg.l, np.maximum((Dg.h - pc).abs(), (Dg.l - pc).abs()))
    Dg["atr"] = tr.rolling(14, min_periods=5).mean()
    Wg = df.groupby("w").agg(h=("h", "max"), l=("l", "min"))
    pD = Dg.shift(1).reindex(dk); pW = Wg.shift(1).reindex(wk)
    atr = pD.atr.values
    PDH, PDL, PWH, PWL = pD.h.values.copy(), pD.l.values.copy(), pW.h.values.copy(), pW.l.values.copy()
    if rng_off is not None:
        ud, inv_d = np.unique(dk, return_inverse=True); uw, inv_w = np.unique(wk, return_inverse=True)
        od = (rng_off.choice([-1, 1], len(ud)) * rng_off.uniform(0.5, 1.5, len(ud)))[inv_d] * atr
        ow = (rng_off.choice([-1, 1], len(uw)) * rng_off.uniform(0.5, 1.5, len(uw)))[inv_w] * atr
        PDH += od; PDL += od; PWH += ow; PWL += ow
    last = np.r_[dk[1:] != dk[:-1], True]
    return PDH, PDL, PWH, PWL, atr, dk, wk, last


@njit
def sim(o, h, l, c, sp, comm, fee, PDH, PDL, PWH, PWL, atr, dk, wk, last, cell, flip):
    n = len(c); R = np.empty(n); at = np.empty(n, np.int64); m = 0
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
                    L = PWH[k] if sd == 1 else PWL[k]
                    if wb == sd and ((sd == 1 and l[k] <= L + 0.1 * a and c[k] > L) or (sd == -1 and h[k] >= L - 0.1 * a and c[k] < L)):
                        side = sd; lvl = L
                elif cell == 1 or cell == 3:
                    L = PDH[k] if sd == 1 else PDL[k]
                    if (cell == 3 or wb == sd) and ((sd == 1 and c[k] > L) or (sd == -1 and c[k] < L)):
                        side = sd; lvl = L
                else:
                    L = PDH[k] if sd == 1 else PDL[k]
                    if db == sd and ((sd == 1 and l[k] <= L + 0.1 * a and c[k] > L) or (sd == -1 and h[k] >= L - 0.1 * a and c[k] < L)):
                        side = sd; lvl = L
                if side != 0:
                    break
        # update biases AFTER the signal check (bias uses bars before k)
        if ok:
            if c[k] > PWH[k]: wb = 1
            elif c[k] < PWL[k]: wb = -1
            if c[k] > PDH[k]: db = 1
            elif c[k] < PDL[k]: db = -1
        if side == 0: continue
        if side == 1: usedL = True
        else: usedS = True
        ev += 1
        e = k + 1; entry = o[e]; stop = lvl - side * 0.25 * a
        risk = (entry - stop) * side
        if risk < 0.05 * a: continue
        if flip[ev % len(flip)] != 0:
            side = flip[ev % len(flip)]; stop = entry - side * risk
        tgt = entry + side * 2 * risk
        q = e; px = c[e]
        while True:
            if q > e and ((side > 0 and o[q] <= stop) or (side < 0 and o[q] >= stop)):
                px = o[q]; break
            if (side > 0 and l[q] <= stop) or (side < 0 and h[q] >= stop):
                px = stop; break
            if (side > 0 and h[q] >= tgt) or (side < 0 and l[q] <= tgt):
                px = tgt; break
            if last[q] or q >= n - 1:
                px = c[q]; break
            q += 1
        cost = sp[k] + comm + fee * 2 * entry
        R[m] = ((px - entry) * side - cost) / risk; at[m] = e; m += 1
        busy = q
    return R[:m], at[:m]


def run(B, cell, fee, twin=None, seed=0):
    r = np.random.default_rng(20261108 + seed)
    lv = levels(B, r if twin == "level" else None)
    flip = r.choice(np.array([-1, 1], np.int64), 400000) if twin == "dir" else np.zeros(1, np.int64)
    R, at = sim(B["o"], B["h"], B["l"], B["c"], B["sp"], B["comm"], fee, *lv, cell, flip)
    return R, B["t"][at], lv[5][at]


def tday(R, D):
    s = pd.Series(R).groupby(D).sum()
    return s.mean() / (s.std(ddof=1) / math.sqrt(len(s))) if len(s) > 2 and s.std(ddof=1) > 0 else float("nan")


INST = {s: load(s) for s in ["XAUUSD"] + CRYPTO + FXP}
IDX = {s: i for i, s in enumerate(INST)}          # deterministic per-instrument seeds / day-cluster offsets
print("=== PRE-REGISTERED intraday confluence (PREREGISTERED_intraday.md) ===")
print("instruments: " + ", ".join(f"{s}({B['cls']}) {B['t'][0].astype('datetime64[D]')}..{B['t'][-1].astype('datetime64[D]')}" for s, B in INST.items()))
surv = []
for ci, name in enumerate(CELLS):
    out = {}
    for tw in (None, "dir", "level"):
        for grp in ("JUDGED", "GOLD", "CRYPTO", "FX", "CRYPTO_fee10"):
            Rs, Ts, Ds = [], [], []
            for s, B in INST.items():
                if grp == "JUDGED" and B["cls"] == "FX": continue
                if grp in ("GOLD", "CRYPTO", "FX") and B["cls"] != grp: continue
                if grp == "CRYPTO_fee10" and B["cls"] != "CRYPTO": continue
                fee = 0.0 if B["cls"] != "CRYPTO" else (0.0010 if grp == "CRYPTO_fee10" else 0.0005)
                R, T, D = run(B, ci, fee, tw, seed=IDX[s])
                k = T < HOLD0; Rs.append(R[k]); Ts.append(T[k]); Ds.append(D[k] + IDX[s] * 10**7)
            out[(tw, grp)] = (np.concatenate(Rs), np.concatenate(Ts), np.concatenate(Ds))
    R, T, D = out[(None, "JUDGED")]
    dsc, val = T < VAL0, T >= VAL0
    t_all = tday(R, D); rd = out[("dir", "JUDGED")][0].mean(); rl = out[("level", "JUDGED")][0].mean()
    ok = dsc.sum() >= 200 and val.sum() >= 100 and R[dsc].mean() > 0 and R[val].mean() > 0 and t_all > BAR and R.mean() > rd and R.mean() > rl
    if ok: surv.append(ci)
    print(f"\n{name}: JUDGED (gold+crypto) n {dsc.sum()}/{val.sum()}  R/trade disc {R[dsc].mean():+.3f}  val {R[val].mean():+.3f}  "
          f"t {t_all:+.2f}  win {(R > 0).mean():.2f} | random-dir {rd:+.3f}  pseudo-level {rl:+.3f}  => {'PASS' if ok else 'FAIL'}")
    for grp in ("GOLD", "CRYPTO", "CRYPTO_fee10", "FX"):
        Rg, Tg, Dg = out[(None, grp)]
        if len(Rg):
            print(f"     {grp:12} n {len(Rg):6d}  R/trade {Rg.mean():+.3f}  (disc {Rg[Tg < VAL0].mean():+.3f} / val {Rg[Tg >= VAL0].mean():+.3f})  t {tday(Rg, Dg):+.2f}  "
                  f"random-dir {out[('dir', grp)][0].mean():+.3f}  pseudo-level {out[('level', grp)][0].mean():+.3f}")
print(f"\nsurvivors: {[CELLS[i] for i in surv] if surv else 'none'}")
if surv:
    hb = SS.norm.ppf(1 - 0.05 / len(surv))
    for ci in surv:
        Rs, Ds = [], []
        for s in CRYPTO:
            R, T, D = run(INST[s], ci, 0.0005, None, seed=IDX[s])
            k = (T >= HOLD0) & (T < HOLD1); Rs.append(R[k]); Ds.append(D[k] + IDX[s] * 10**7)
        R, D = np.concatenate(Rs), np.concatenate(Ds); t = tday(R, D)
        v = "INCONCLUSIVE (n<30)" if len(R) < 30 else ("PASS" if R.mean() > 0 and t > hb else "FAIL")
        print(f"  HOLDOUT crypto 2026 {CELLS[ci]}: n {len(R)}  R/trade {R.mean():+.3f}  t {t:+.2f} (bar {hb:.2f})  -> {v}")
