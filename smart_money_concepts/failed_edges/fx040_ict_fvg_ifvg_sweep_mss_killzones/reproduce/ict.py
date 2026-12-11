"""Frozen scoring for PREREGISTERED_ict.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && SURR=1 python3 ict.py | tee ict.out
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

DATA = Path("~/Development/algo-scan/data"); DUKA = Path("~/duka/npz")
PAIRS = sorted(M.PAIRS + ["GBPCAD", "EURCAD", "AUDCAD"])
SEALED = ["AUDNZD", "AUDUSD", "EURCAD", "EURCHF", "EURGBP", "EURUSD", "GBPAUD", "GBPCAD", "GBPUSD", "NZDCAD"]
MPAIRS = ["USDCAD", "GBPCAD", "EURAUD", "AUDCAD", "EURCAD"]
CELLS = ["FVG", "FVG_KZ", "IFVG", "IFVG_KZ", "SWEEP", "SWEEP_FVG"]
BAR1 = SS.norm.ppf(1 - 0.05 / 6)
rng = np.random.default_rng(20261108)


def pipof(s): return 0.01 if s.endswith("JPY") else 1e-4


def cost24(s, duka_h=None, commv=None):
    f = DATA / f"h1f_{s}.npz"
    if f.exists():
        z = np.load(f)
        sp = pd.Series(np.asarray(z["spread"], float)).groupby(pd.DatetimeIndex(z["t"]).hour).median().reindex(range(24)).ffill().bfill().values
        return sp + float(np.ravel(z["comm"])[0])
    return duka_h + commv


def atr14(h, l, c):
    pc = np.r_[np.nan, c[:-1]]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    return pd.Series(tr).rolling(14).mean().shift(1).bfill().values


def bars_h1(s):
    if s in M.PAIRS:
        d = M.load(s); dsp = np.asarray(d["duka_spread"], float)
    else:
        scan.DATA = DATA; d = scan.load(s); dsp = np.asarray(d["spread"], float)
    t = pd.DatetimeIndex(d["t"]); rec = t.year >= 2021
    duka_h = pd.Series(dsp[rec]).groupby(t.hour[rec]).median().reindex(range(24)).ffill().bfill().values
    return dict(t=t.values, o=d["o"], h=d["h"], l=d["l"], c=d["c"], cost=cost24(s, duka_h, float(d["commv"])), pip=pipof(s))


def bars_h1_2026(s):
    z = np.load(DATA / f"h1f_{s}.npz"); t = z["t"].astype("datetime64[m]")
    return dict(t=t, o=z["o"], h=z["h"], l=z["l"], c=z["c"], cost=cost24(s), pip=pipof(s))


def bars_m5(s):
    z = np.load(DUKA / f"duka_{s}.npz")
    ok = (z["bid_c"] > 0) & (z["ask_c"] > z["bid_c"])
    t = pd.DatetimeIndex(z["t"][ok])
    mid = {k: (z[f"bid_{k}"][ok] + z[f"ask_{k}"][ok]) / 2 for k in ("o", "h", "l", "c")}
    df = pd.DataFrame(mid, index=t)
    g = df.resample("5min")
    b = pd.DataFrame(dict(o=g.o.first(), h=g.h.max(), l=g.l.min(), c=g.c.last())).dropna()
    return dict(t=b.index.values, o=b.o.values, h=b.h.values, l=b.l.values, c=b.c.values, cost=cost24(s), pip=1e-4)


# ---------------- setup detection (numba) ----------------
@njit
def kz(x):
    return (x >= 540 and x < 720) or (x >= 840 and x < 1020)


@njit
def detect(o, h, l, c, atr, mod, day, bpm, cell):
    """mod = minute of server day; bpm = minutes per bar. Returns entry bar (enter at its open), side, stop."""
    n = len(c); E = np.empty(n, np.int64); SD = np.empty(n, np.int64); ST = np.empty(n); m = 0
    if cell <= 3:                                   # FVG / IFVG families
        for k in range(16, n - 2):
            for side in (1, -1):
                if side == 1:
                    if not (l[k] > h[k - 2] and l[k] - h[k - 2] >= 0.25 * atr[k]): continue
                    zb, zt = h[k - 2], l[k]
                else:
                    if not (h[k] < l[k - 2] and l[k - 2] - h[k] >= 0.25 * atr[k]): continue
                    zb, zt = h[k], l[k - 2]
                ce = (zb + zt) / 2
                if cell <= 1:                       # FVG retrace
                    for j in range(k + 1, min(k + 25, n - 1)):
                        if side == 1:
                            if c[j] < zb: break
                            if l[j] <= ce:
                                if cell == 0 or kz(mod[j + 1]):
                                    E[m] = j + 1; SD[m] = 1; ST[m] = l[k - 2]; m += 1
                                break
                        else:
                            if c[j] > zt: break
                            if h[j] >= ce:
                                if cell == 0 or kz(mod[j + 1]):
                                    E[m] = j + 1; SD[m] = -1; ST[m] = h[k - 2]; m += 1
                                break
                else:                               # IFVG
                    v = -1
                    for j in range(k + 1, min(k + 49, n - 1)):
                        if (side == 1 and c[j] < zb) or (side == -1 and c[j] > zt):
                            v = j; break
                    if v < 0: continue
                    ext = h[v] if side == 1 else l[v]
                    for j in range(v + 1, min(v + 25, n - 1)):
                        if side == 1:
                            ext = max(ext, h[j])
                            if h[j] >= zb and c[j] <= zt:
                                if cell == 2 or kz(mod[j + 1]):
                                    E[m] = j + 1; SD[m] = -1; ST[m] = ext; m += 1
                                break
                        else:
                            ext = min(ext, l[j])
                            if l[j] <= zt and c[j] >= zb:
                                if cell == 2 or kz(mod[j + 1]):
                                    E[m] = j + 1; SD[m] = 1; ST[m] = ext; m += 1
                                break
        return E[:m], SD[:m], ST[:m]
    # SWEEP / SWEEP+FVG
    ah = -1e18; al = 1e18; cur = -1; done_s = False; done_l = False
    for j in range(1, n - 1):
        if day[j] != cur:
            cur = day[j]; ah = -1e18; al = 1e18; done_s = False; done_l = False
        if mod[j] >= 120 and mod[j] < 420:
            ah = max(ah, h[j]); al = min(al, l[j]); continue
        if mod[j] < 420 or not kz(mod[j]) or ah < -1e17: continue
        for side in (-1, 1):
            if side == -1 and not done_s and h[j] > ah and c[j] < ah:
                done_s = True
            elif side == 1 and not done_l and l[j] < al and c[j] > al:
                done_l = True
            else:
                continue
            if cell == 4:
                E[m] = j + 1; SD[m] = side; ST[m] = h[j] if side == -1 else l[j]; m += 1
                continue
            ext = h[j] if side == -1 else l[j]
            found = False
            for k in range(j + 2, min(j + 13, n - 2)):
                ext = max(ext, h[k]) if side == -1 else min(ext, l[k])
                if side == -1 and h[k] < l[k - 2] and l[k - 2] - h[k] >= 0.25 * atr[k]:
                    zb, zt = h[k], l[k - 2]
                elif side == 1 and l[k] > h[k - 2] and l[k] - h[k - 2] >= 0.25 * atr[k]:
                    zb, zt = h[k - 2], l[k]
                else:
                    continue
                ce = (zb + zt) / 2
                for q in range(k + 1, min(k + 25, n - 1)):
                    ext = max(ext, h[q]) if side == -1 else min(ext, l[q])
                    if side == -1:
                        if c[q] > zt: break
                        if h[q] >= ce:
                            E[m] = q + 1; SD[m] = -1; ST[m] = ext; m += 1; break
                    else:
                        if c[q] < zb: break
                        if l[q] <= ce:
                            E[m] = q + 1; SD[m] = 1; ST[m] = ext; m += 1; break
                found = True
                break
    return E[:m], SD[:m], ST[:m]


@njit
def trade(o, h, l, c, atr, cost_px, E, SD, ST, flip):
    n = len(c); R = np.empty(len(E)); at = np.empty(len(E), np.int64); m = 0; busy = -1
    for e in range(len(E)):
        k = E[e]
        if k <= busy or k >= n - 1: continue
        side = SD[e]; entry = o[k]; stop = ST[e]
        risk = (entry - stop) * side
        if risk < 0.25 * atr[k]: continue
        if flip[e] != 0:
            side = flip[e]; stop = entry - side * risk
        tgt = entry + side * 2 * risk
        px = 0.0; j = k
        end = min(k + 48, n - 1)
        while j <= end:
            if j > k and ((side > 0 and o[j] <= stop) or (side < 0 and o[j] >= stop)):
                px = o[j]; break
            if (side > 0 and l[j] <= stop) or (side < 0 and h[j] >= stop):
                px = stop; break
            if (side > 0 and h[j] >= tgt) or (side < 0 and l[j] <= tgt):
                px = tgt; break
            j += 1
        if j > end:
            j = end; px = c[j]
        R[m] = ((px - entry) * side - cost_px[k]) / risk; at[m] = k; m += 1
        busy = j
    return R[:m], at[:m]


def run_cell(B, cell, twin):
    t = B["t"].astype("datetime64[m]"); ti = pd.DatetimeIndex(t)
    mod = (ti.hour * 60 + ti.minute).values.astype(np.int64)
    day = t.astype("datetime64[D]").astype(np.int64)
    atr = atr14(B["h"], B["l"], B["c"])
    E, SD, ST = detect(B["o"], B["h"], B["l"], B["c"], atr, mod, day, 0, CELLS.index(cell))
    o_ = np.argsort(E, kind="stable"); E, SD, ST = E[o_], SD[o_], ST[o_]
    flip = rng.choice(np.array([-1, 1], np.int64), len(E)) if twin else np.zeros(len(E), np.int64)
    cost_px = B["cost"][ti.hour.values] * B["pip"]
    R, at = trade(B["o"], B["h"], B["l"], B["c"], atr, cost_px, E, SD, ST, flip)
    return R, ti.year.values[at], day[at]


def tstat(R, day):
    s = pd.Series(R).groupby(day).sum()
    return s.mean() / (s.std(ddof=1) / math.sqrt(len(s))) if len(s) > 1 and s.std(ddof=1) > 0 else float("nan")


def track(name, BARS, confirm):
    print(f"\n=== {name} ===")
    res = {}
    for cell in CELLS:
        out = {}
        for twin in (False, True):
            Rs, Ys, Ds = [], [], []
            for s, B in BARS.items():
                R, y, d = run_cell(B, cell, twin); Rs.append(R); Ys.append(y); Ds.append(d)
            R, Y, D = np.concatenate(Rs), np.concatenate(Ys), np.concatenate(Ds)
            dsc = (Y >= 2007) & (Y <= 2016); chk = (Y >= 2017) & (Y <= 2025)
            out[twin] = dict(n_d=int(dsc.sum()), n_c=int(chk.sum()), m_d=R[dsc].mean(), m_c=R[chk].mean(),
                             t_c=tstat(R[chk], D[chk]), win=(R[chk] > 0).mean())
        r, w = out[False], out[True]
        ok = r["n_d"] >= 100 and r["n_c"] >= 100 and r["m_d"] > 0 and r["m_c"] > 0 and r["t_c"] > BAR1 and r["m_c"] > w["m_c"]
        res[cell] = (r, ok)
        print(f"  {cell:10} n {r['n_d']:6d}/{r['n_c']:6d}  R/trade 07-16 {r['m_d']:+.3f}  17-25 {r['m_c']:+.3f}  t {r['t_c']:+.2f}  "
              f"win {r['win']:.2f} | twin 17-25 {w['m_c']:+.3f}  => {'PASS' if ok and confirm else ('pass-like' if ok else 'fail')}")
    return res


print("=== PRE-REGISTERED ICT rulebook (PREREGISTERED_ict.md) ===")
H1 = {s: bars_h1(s) for s in PAIRS}
res = track("TRACK 1 CONFIRMATORY: H1, 19 pairs (bar t 2.39)", H1, True)
surv = [c for c, (r, ok) in res.items() if ok]
print(f"\nTrack 1 survivors: {surv if surv else 'none'}")
if surv:
    hb = SS.norm.ppf(1 - 0.05 / len(surv))
    H26 = {s: bars_h1_2026(s) for s in SEALED}
    for cell in surv:
        Rs, Ds = [], []
        for s, B in H26.items():
            R, y, d = run_cell(B, cell, False); k = y >= 2026; Rs.append(R[k]); Ds.append(d[k])
        R, D = np.concatenate(Rs), np.concatenate(Ds); t = tstat(R, D)
        v = "INCONCLUSIVE (n<30)" if len(R) < 30 else ("PASS" if R.mean() > 0 and t > hb else "FAIL")
        print(f"  HOLDOUT 2026 {cell}: n {len(R)}  R/trade {R.mean():+.3f}  t {t:+.2f} (bar {hb:.2f})  -> {v}")
M5 = {s: bars_m5(s) for s in MPAIRS}
track("TRACK 2 EXPLORATORY: M5 from Dukascopy M1, 5 pairs", M5, False)
