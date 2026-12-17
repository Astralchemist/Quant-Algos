"""Part C: high-frequency families, same worst-case philosophy and frozen survival rules as sweep.py.

1) Night range fade, M1 bid/ask (IC server time), GBPCAD EURAUD USDCAD AUDCAD EURCAD, 2007/2011-2025.
   Range = prior server-day high-low. p = (mid - low)/range. In window [start, 23:59]: p<=band -> BUY,
   p>=1-band -> SELL. TP/SL in pips, optional BE (stop -> +0.3 pip once +BE*TP seen), forced close at
   `close` next morning. Re-entry: after an exit, may enter again inside the window.
   Costs: real bid/ask at each minute with the spread DOUBLED, + 2 x 0.7 pip commission, + 0.5 pip
   slippage per side. 1R = SL pips.
2) Grid basket, H1, 19 pairs (data and worst-case costs from sweep.prep). RSI(14) trigger, add a leg every
   STEP x ATR against, up to LEGS, close basket when net P&L >= TPB x ATR x legs, hard stop at
   STOP x ATR from the first entry, time stop HOLD bars. Conservative bar order: stop, then adds, then TP
   only on the close. 1R = loss if every leg fills and the stop is hit.
Both with a random-direction null.
"""
import sys, time
import multiprocessing as mp
import numpy as np, pandas as pd
from numba import njit
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S
FX = 1.0 if S.COSTMODE == "prior" else 0.0   # fade: prior extras (commission, slippage, spread doubling)

NPZ = "~/duka/npz"
FADE_PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "AUDCAD", "EURCAD"]
PIP = {"GBPCAD": 1e-4, "EURAUD": 1e-4, "USDCAD": 1e-4, "AUDCAD": 1e-4, "EURCAD": 1e-4}
F_BAND = [0.2, 0.25, 0.3, 0.35]; F_TP = [3, 4, 6, 8, 12]; F_SL = [15, 25, 35, 45, 60]
F_START = [22 * 60, 22 * 60 + 55, 23 * 60 + 30]; F_CLOSE = [60, 240, 360]
F_BE = [0.0, 0.5]; F_DAYS = [3, 4]; F_RE = [0, 1]
G_RSI = [(30, 70), (25, 75), (20, 80)]; G_STEP = [0.5, 1.0, 1.5]; G_LEGS = [3, 5, 8]
G_TPB = [0.3, 0.5, 1.0]; G_STOP = [3.0, 5.0, 8.0]; G_GATE = [0, 1, 2]; G_HOLD = [72, 240]


# ---------------- night fade ----------------
@njit
def fade_sim(bo, bh, bl, bc, ao, ah, al, ac, mod, dow, nid, plo, prng, band, tp, sl, start, close,
             be, maxdow, reent, pip, rside):
    n = len(bo)
    ent = np.empty(n // 60, np.int64); R = np.empty(n // 60)
    m = 0; i = 0; extra = FX * 2.0 * 0.7 * pip; slip = FX * 0.5 * pip
    while i < n - 1:
        if dow[i] > maxdow or mod[i] < start or prng[i] <= 0:
            i += 1; continue
        mid = (bc[i] + ac[i]) / 2.0
        p = (mid - plo[i]) / prng[i]
        side = 0
        if p <= band: side = 1
        elif p >= 1 - band: side = -1
        if side == 0:
            i += 1; continue
        if rside[i] != 0: side = rside[i]
        k = i + 1                       # enter next minute open, spread doubled
        if k >= n: break
        sp = FX * (ao[k] - bo[k])
        entry = (ao[k] + sp + slip) if side > 0 else (bo[k] - sp - slip)
        tpp = entry + side * tp * pip; stp = entry - side * sl * pip
        night = nid[i]; j = k; px = 0.0; be_on = False; done = False
        while j < n:
            # forced close: next-morning `close` minute (nid changes when the server day rolls)
            if nid[j] != night and mod[j] >= close:
                s2 = FX * (ao[j] - bo[j])
                px = (bo[j] - s2 - slip) if side > 0 else (ao[j] + s2 + slip); done = True; break
            s2 = ah[j] - bh[j] if side > 0 else ah[j] - bh[j]
            if side > 0:
                if bl[j] <= stp:
                    px = min(stp, bo[j]) - FX * (ao[j] - bo[j]) - slip; done = True; break
                if bh[j] - FX * (ao[j] - bo[j]) >= tpp:
                    px = tpp; done = True; break
                if be > 0 and not be_on and bh[j] - FX * (ao[j] - bo[j]) >= entry + be * tp * pip:
                    be_on = True; stp = entry + 0.3 * pip
            else:
                if ah[j] >= stp:
                    px = max(stp, ao[j]) + FX * (ao[j] - bo[j]) + slip; done = True; break
                if al[j] + FX * (ao[j] - bo[j]) <= tpp:
                    px = tpp; done = True; break
                if be > 0 and not be_on and al[j] + FX * (ao[j] - bo[j]) <= entry - be * tp * pip:
                    be_on = True; stp = entry - 0.3 * pip
            j += 1
        if not done:
            break
        ent[m] = k
        R[m] = ((px - entry) * side - extra) / (sl * pip)
        m += 1
        # next entry: same night only if re-entry allowed and still inside window, else skip to next night
        i = j + 1
        if not (reent == 1 and nid[min(i, n - 1)] == night):
            while i < n and nid[i] == night:
                i += 1
    return ent[:m], R[:m]


def fade_prep():
    out = {}
    for s in FADE_PAIRS:
        z = np.load(f"{NPZ}/duka_{s}.npz")
        t = z["t"]; keep = t >= np.datetime64("2007-01-01")
        d = {k: z[k][keep] for k in ("bid_o", "bid_h", "bid_l", "bid_c", "ask_o", "ask_h", "ask_l", "ask_c")}
        t = t[keep]
        ti = pd.DatetimeIndex(t)
        mod = (ti.hour * 60 + ti.minute).values.astype(np.int64)
        dow = ti.dayofweek.values.astype(np.int64)
        day = t.astype("datetime64[D]")
        mid_h = (d["bid_h"] + d["ask_h"]) / 2; mid_l = (d["bid_l"] + d["ask_l"]) / 2
        dfh = pd.Series(mid_h).groupby(day).max(); dfl = pd.Series(mid_l).groupby(day).min()
        ph = dfh.shift(1).reindex(day).values; pl = dfl.shift(1).reindex(day).values
        nid = day.astype(np.int64)
        out[s] = dict(**d, mod=mod, dow=dow, nid=nid, plo=np.nan_to_num(pl), prng=np.nan_to_num(ph - pl),
                      mon=(t.astype("datetime64[M]") - S.M0).astype(np.int64), pip=PIP[s])
    return out


# ---------------- grid basket ----------------
@njit
def grid_sim(o, h, l, c, atr, rsi, cost, swc, day, dow, gate, lo, hi, step, legs, tpb, stopm, hold,
             rside, start):
    n = len(o)
    ent = np.empty(n // 2, np.int64); R = np.empty(n // 2)
    m = 0; k = max(start, 20)
    lv = np.empty(16)
    while k < n - 1:
        r = rsi[k - 1]; side = 0
        if r <= lo: side = 1
        elif r >= hi: side = -1
        if side == 0 or not gate[k - 1]:
            k += 1; continue
        if rside[k] != 0: side = rside[k]
        a = atr[k]; first = o[k] + side * cost[k] / 2.0
        stp = first - side * stopm * a
        nl = 1; lv[0] = first
        # 1R = loss if every leg that CAN fill (strictly before the stop) fills and the stop is hit.
        # (Bug fix 2026-11-08: legs at/beyond the stop never fill but were counted with negative
        #  loss, making maxloss <= 0 and flipping losses into gains / blowing R up to 1e12.)
        maxloss = 0.0
        for q in range(legs):
            if q * step < stopm:
                maxloss += (stopm - q * step) * a + cost[k]
        end = min(k + hold, n - 1); j = k; done = False; pnl = 0.0
        while j <= end:
            adv = l[j] if side > 0 else h[j]
            if (side > 0 and adv <= stp) or (side < 0 and adv >= stp):
                px = stp - side * cost[j] / 2.0
                if j > k and ((side > 0 and o[j] < stp) or (side < 0 and o[j] > stp)):
                    px = o[j] - side * cost[j] / 2.0
                # legs between last and stop also fill on the way
                while nl < legs and (first - side * nl * step * a - stp) * side > 0:
                    lv[nl] = first - side * nl * step * a + side * cost[j] / 2.0; nl += 1
                pnl = 0.0
                for q in range(nl): pnl += (px - lv[q]) * side
                done = True; break
            while nl < legs and ((side > 0 and adv <= first - nl * step * a) or
                                 (side < 0 and adv >= first + nl * step * a)):
                lv[nl] = first - side * nl * step * a + side * cost[j] / 2.0; nl += 1
            px = c[j] - side * cost[j] / 2.0
            tot = 0.0
            for q in range(nl): tot += (px - lv[q]) * side
            if tot >= tpb * a * nl:
                pnl = tot; done = True; break
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] / 2.0; pnl = 0.0
            for q in range(nl): pnl += (px - lv[q]) * side
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k; R[m] = (pnl - nights * swc * nl) / maxloss
        m += 1; k = j + 1
    return ent[:m], R[:m]


FP = None; GP = None; FRS = None; GRS = None


def run_fade(args):
    cfg, null = args
    band, tp, sl, st, cl, be, dw, re = cfg
    mo = np.zeros(S.NMO); nm = np.zeros(S.NMO)
    for s, p in FP.items():
        rs = FRS[s] if null else FRS["_z"][s]
        ent, R = fade_sim(p["bid_o"], p["bid_h"], p["bid_l"], p["bid_c"], p["ask_o"], p["ask_h"], p["ask_l"],
                          p["ask_c"], p["mod"], p["dow"], p["nid"], p["plo"], p["prng"], band, tp, sl, st,
                          cl, be, dw, re, p["pip"], rs)
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < S.NMO)
        mo += np.bincount(mm[ok], R[ok], S.NMO); nm += np.bincount(mm[ok], None, S.NMO)
    return ("fade", cfg, null, mo.astype(np.float32), nm.astype(np.int32))


def run_grid(args):
    cfg, null = args
    ri, step, legs, tpb, stopm, g, hold = cfg
    lo, hi = G_RSI[int(ri)]
    mo = np.zeros(S.NMO); nm = np.zeros(S.NMO)
    for s, p in GP.items():
        rs = GRS[s] if null else GRS["_z"][s]
        ent, R = grid_sim(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p["cost"], p["swc"], p["day"],
                          p["dow"], p["gates"][int(g)], lo, hi, step, int(legs), tpb, stopm, int(hold), rs, p["start"])
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < S.NMO)
        mo += np.bincount(mm[ok], R[ok], S.NMO); nm += np.bincount(mm[ok], None, S.NMO)
    return ("grid", cfg, null, mo.astype(np.float32), nm.astype(np.int32))


def run_any(job):
    return run_fade(job[1:]) if job[0] == "fade" else run_grid(job[1:])


def main():
    global FP, GP, FRS, GRS
    t0 = time.time()
    rng = np.random.default_rng(777)
    FP = fade_prep() if "fade" in (sys.argv[1:] or ["fade"]) else {}
    FRS = {s: rng.choice(np.array([-1, 1], np.int64), len(p["bid_o"])) for s, p in FP.items()}
    FRS["_z"] = {s: np.zeros(len(p["bid_o"]), np.int64) for s, p in FP.items()}
    S.LOOK = [168]
    GP = S.prep()
    for p in GP.values():
        cs = pd.Series(p["c"]); dlt = cs.diff()
        up = dlt.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
        dn = (-dlt.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
        p["rsi"] = (100 - 100 / (1 + up / dn.replace(0, np.nan))).fillna(50).values
    GRS = {s: rng.choice(np.array([-1, 1], np.int64), len(p["o"])) for s, p in GP.items()}
    GRS["_z"] = {s: np.zeros(len(p["o"]), np.int64) for s, p in GP.items()}
    print(f"prepped in {time.time()-t0:.0f}s", flush=True)
    if FP: run_fade(((0.3, 4, 45, 22 * 60 + 55, 240, 0.0, 3, 0), False))
    run_grid(((0, 1.0, 5, 0.5, 5.0, 0, 72), False))
    fg = [(b, tp, sl, st, cl, be, dw, re) for b in F_BAND for tp in F_TP for sl in F_SL for st in F_START
          for cl in F_CLOSE for be in F_BE for dw in F_DAYS for re in F_RE]
    gg = [(ri, st, lg, tb, sp, g, hd) for ri in range(3) for st in G_STEP for lg in G_LEGS for tb in G_TPB
          for sp in G_STOP for g in G_GATE for hd in G_HOLD]
    fams = sys.argv[1:] or ["fade", "grid"]
    jobs = ([("fade", c, nl) for c in fg for nl in (False, True)] if "fade" in fams else []) + \
           ([("grid", c, nl) for c in gg for nl in (False, True)] if "grid" in fams else [])
    print(f"fade {len(fg)} + grid {len(gg)} configs, x2 null = {len(jobs)} runs", flush=True)
    res = []
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1))) as pool:
        for i, r in enumerate(pool.imap_unordered(run_any, jobs, chunksize=8)):
            res.append(r)
            if i % 2000 == 0:
                print(f"  {i}/{len(jobs)}  {time.time()-t0:.0f}s", flush=True)
    for fam in fams:
        rr = [r for r in res if r[0] == fam]
        np.savez_compressed(S.OUT / f"{fam}_raw.npz", MO=np.stack([r[3] for r in rr]), NM=np.stack([r[4] for r in rr]),
                            cfg=np.array([r[1] for r in rr], np.float64), null=np.array([r[2] for r in rr]))
    print(f"done in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
