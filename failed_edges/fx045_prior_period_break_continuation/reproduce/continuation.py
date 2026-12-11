"""Frozen scoring for PREREGISTERED_continuation.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && SURR=1 python3 continuation.py | tee continuation.out
"""
import os, sys, math
os.environ["SURR"] = "1"
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
from scipy import stats as SS
sys.path.insert(0, "~/Development/algo-scan/holdout_mp"); sys.path.insert(0, "~/Development/algo-scan/code")
cwd = os.getcwd(); os.chdir("~/Development/algo-scan/holdout_mp")
import mp_eval as M, scan
os.chdir(cwd)

DATA = Path("~/Development/algo-scan/data"); CRY = Path("~/Development/algo-scan/data_crypto_h1")
FX = sorted(M.PAIRS + ["GBPCAD", "EURCAD", "AUDCAD"])
SEALED = ["AUDNZD", "AUDUSD", "EURCAD", "EURCHF", "EURGBP", "EURUSD", "GBPAUD", "GBPCAD", "GBPUSD", "NZDCAD"]
CELLS = [("D", "time"), ("D", "2R"), ("W", "time"), ("W", "2R")]
RULE = {"D": "D", "W": "W-SUN"}; HOLD = {"D": 24, "W": 120}
BAR = SS.norm.ppf(1 - 0.05 / 4)
rng = np.random.default_rng(20261108)


def pipof(s): return 0.01 if s.endswith("JPY") else (0.1 if s == "XAUUSD" else 1e-4)


def fx_costs(s, d):
    """(cost24 in pips, swap per night in pips); broker h1f where available."""
    t = pd.DatetimeIndex(d["t"]); rec = t.year >= 2021
    dsp = np.asarray(d["duka_spread"] if "duka_spread" in d else d["spread"], float)
    duka_h = pd.Series(dsp[rec]).groupby(t.hour[rec]).median().reindex(range(24)).ffill().bfill().values
    f = DATA / f"h1f_{s}.npz"
    if f.exists():
        z = np.load(f)
        sp = pd.Series(np.asarray(z["spread"], float)).groupby(pd.DatetimeIndex(z["t"]).hour).median().reindex(range(24)).ffill().bfill().values
        c24 = sp + float(np.ravel(z["comm"])[0])
    else:
        c24 = duka_h + float(d["commv"])
    return c24, max(-d["swap_lv"], -d["swap_sv"], 0.0)


def load(s):
    if s in FX or s == "XAUUSD":
        if s in M.PAIRS: d = M.load(s)
        else: scan.DATA = DATA; d = scan.load(s)
        H = pd.DataFrame(dict(o=d["o"], h=d["h"], l=d["l"], c=d["c"]), index=pd.DatetimeIndex(d["t"]))
        c24, swp = fx_costs(s, d)
        H = H[H.index < "2026-01-01"]
        if s == "XAUUSD": H = H[H.index >= "2008-01-01"]
        return H[~H.index.duplicated()].sort_index(), c24, swp, ("GOLD" if s == "XAUUSD" else "FX")
    z = np.load(CRY / f"{s}.npz")
    H = pd.DataFrame(dict(o=z["o"], h=z["h"], l=z["l"], c=z["c"]), index=pd.DatetimeIndex(z["t"]))
    return H[~H.index.duplicated()].sort_index(), None, 0.0, "CRYPTO"


def levels(H, tf):
    """Previous period high/low and ATR14 over previous periods, mapped onto each H1 bar; period id per bar."""
    day = H.index.values.astype("datetime64[D]")
    key = day if tf == "D" else day - ((day.astype(np.int64) + 3) % 7).astype("timedelta64[D]")   # Monday of the week
    key = key.astype(np.int64)
    P = H.groupby(key).agg(h=("h", "max"), l=("l", "min"), c=("c", "last"))
    pc = P.c.shift(1)
    tr = np.maximum(P.h - P.l, np.maximum((P.h - pc).abs(), (P.l - pc).abs()))
    P["atr"] = tr.rolling(14, min_periods=5).mean()
    prev = P.shift(1).reindex(key)
    return prev.h.values, prev.l.values, prev.atr.values, key


@njit
def run(o, h, l, c, ph, pl, atr, pid, cost_px, swc_px, day, dow, hold, tgt_on, flip):
    n = len(c); R = np.empty(n); at = np.empty(n, np.int64); m = 0
    busy = -1; cur = -1; dl = False; ds = False; ev = 0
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
        ev += 1
        if j + 1 <= busy: continue
        k = j + 1; entry = o[k]
        stop = lvl - side * 0.5 * atr[j]
        risk = (entry - stop) * side
        if risk < 0.1 * atr[j]: continue
        if flip[ev % len(flip)] != 0:
            side = flip[ev % len(flip)]; stop = entry - side * risk
        tgt = entry + side * 2 * risk
        end = min(k + hold, n - 1); q = k; px = c[end]; done = False
        while q <= end:
            if q > k and ((side > 0 and o[q] <= stop) or (side < 0 and o[q] >= stop)):
                px = o[q]; done = True; break
            if (side > 0 and l[q] <= stop) or (side < 0 and h[q] >= stop):
                px = stop; done = True; break
            if tgt_on and ((side > 0 and h[q] >= tgt) or (side < 0 and l[q] <= tgt)):
                px = tgt; done = True; break
            q += 1
        if not done: q = end
        nights = 0
        for w in range(k, q):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        R[m] = ((px - entry) * side - cost_px[k] - nights * swc_px) / risk; at[m] = k; m += 1
        busy = q
    return R[:m], at[:m]


def cell(H, c24, swp, cls, tf, ex, twin, pip):
    ph, pl, atr, pid = levels(H, tf)
    ti = H.index
    if cls == "CRYPTO":
        cost_px = H.o.values * 0.002                       # 0.10% per side, round trip
    else:
        cost_px = c24[ti.hour.values] * pip
    day = ti.values.astype("datetime64[D]").astype(np.int64); dow = ti.dayofweek.values.astype(np.int64)
    flip = rng.choice(np.array([-1, 1], np.int64), 200000) if twin else np.zeros(1, np.int64)
    R, at = run(H.o.values, H.h.values, H.l.values, H.c.values, ph, pl, atr, pid, cost_px,
                swp * pip, day, dow, HOLD[tf], ex == "2R", flip)
    return R, ti.year.values[at], day[at]


def tday(R, D):
    s = pd.Series(R).groupby(D).sum()
    return s.mean() / (s.std(ddof=1) / math.sqrt(len(s))) if len(s) > 2 and s.std(ddof=1) > 0 else float("nan")


print("=== PRE-REGISTERED prior-period break continuation (PREREGISTERED_continuation.md) ===")
INST = {s: load(s) for s in FX + ["XAUUSD"] + sorted(p.stem for p in CRY.glob("*.npz"))}
surv = []
for tf, ex in CELLS:
    res = {}
    for cls in ("FX", "GOLD", "CRYPTO"):
        for twin in (False, True):
            Rs, Ys, Ds = [], [], []
            for s, (H, c24, swp, c_) in INST.items():
                if c_ != cls: continue
                R, y, d = cell(H, c24, swp, cls, tf, ex, twin, pipof(s)); Rs.append(R); Ys.append(y); Ds.append(d)
            res[(cls, twin)] = (np.concatenate(Rs), np.concatenate(Ys), np.concatenate(Ds))
    R, Y, Dd = res[("FX", False)]; Rt, Yt, _ = res[("FX", True)]
    a, b = (Y >= 2007) & (Y <= 2016), (Y >= 2017) & (Y <= 2025)
    t2 = tday(R[b], Dd[b]); tw = Rt[(Yt >= 2017) & (Yt <= 2025)].mean()
    ok = a.sum() >= 200 and b.sum() >= 200 and R[a].mean() > 0 and R[b].mean() > 0 and t2 > BAR and R[b].mean() > tw
    if ok: surv.append((tf, ex))
    print(f"\n{tf} {ex}: FX n {a.sum()}/{b.sum()}  R/trade 07-16 {R[a].mean():+.3f}  17-25 {R[b].mean():+.3f}  t {t2:+.2f}  "
          f"win {(R[b] > 0).mean():.2f}  | twin 17-25 {tw:+.3f}  => {'PASS' if ok else 'FAIL'}")
    for cls in ("GOLD", "CRYPTO"):
        R_, Y_, D_ = res[(cls, False)]; Rt_ = res[(cls, True)][0]
        print(f"     {cls:6} (reported) n {len(R_)}  R/trade {R_.mean():+.3f}  t {tday(R_, D_):+.2f}  twin {Rt_.mean():+.3f}")
print(f"\nFX survivors: {surv if surv else 'none'}")
if surv:
    hb = SS.norm.ppf(1 - 0.05 / len(surv))
    for tf, ex in surv:
        Rs, Ds = [], []
        for s in SEALED:
            H0, c24, swp, _ = INST[s]
            z = np.load(DATA / f"h1f_{s}.npz")
            H1 = pd.DataFrame(dict(o=z["o"], h=z["h"], l=z["l"], c=z["c"]), index=pd.DatetimeIndex(z["t"]))
            H = pd.concat([H0[H0.index >= "2025-01-01"], H1[H1.index >= "2026-01-01"]]).sort_index()
            H = H[~H.index.duplicated()]
            R, y, d = cell(H, c24, swp, "FX", tf, ex, False, pipof(s)); k = y >= 2026
            Rs.append(R[k]); Ds.append(d[k])
        R, Dd = np.concatenate(Rs), np.concatenate(Ds); t = tday(R, Dd)
        v = "INCONCLUSIVE (n<30)" if len(R) < 30 else ("PASS" if R.mean() > 0 and t > hb else "FAIL")
        print(f"  HOLDOUT 2026 {tf} {ex}: n {len(R)}  R/trade {R.mean():+.3f}  t {t:+.2f} (bar {hb:.2f})  -> {v}")
