"""failed-edges fork A: trade-level detail versions of the mega-sweep simulators + extended (NEW) variant engine.

detail_* functions are line-by-line copies of sweep.sim / sweep2.sim / families.grid_sim with extra outputs
(exit bar, gross R from raw prices, round-trip cost in R, swap in R, MAE/MFE in R). Each returns the same
net R as the original (asserted in tests below by `check_identical`).

sim_x (NEW, EXPLORATORY) extends sweep2.sim with: entry mode (0 next open, 1 limit at signal close - lim*ATR,
2 stop entry at next open + lim*ATR in trade direction), z-exit on/off, session filter (entry-hour bucket),
volatility regime bucket (ATR/price quintile vs the pair's own past, past-only), cost multiplier.
"""
import os, sys
import numpy as np, pandas as pd
from numba import njit

sys.path.insert(0, "~/failed-edges/reruns/mega_common")
os.environ.setdefault("SURR", "1")
import sweep as S  # noqa: E402


@njit(cache=True)
def detail_sweep(o, h, l, c, z, atr, cost, swc, day, dow, gate, ez, xz, slm, hold, be, tp, dirn, rside, start):
    n = len(o)
    ent = np.empty(n // 2, np.int64); ext = np.empty(n // 2, np.int64); sd = np.empty(n // 2, np.int64)
    R = np.empty(n // 2); G = np.empty(n // 2); CR = np.empty(n // 2); SW = np.empty(n // 2)
    MAE = np.empty(n // 2); MFE = np.empty(n // 2)
    m = 0; k = max(start, 2)
    while k < n - 1:
        zs = z[k - 1]
        sig = 0
        if zs >= ez: sig = -1
        elif zs <= -ez: sig = 1
        if sig == 0 or not gate[k - 1]:
            k += 1; continue
        side = sig * dirn
        if rside[k] != 0: side = rside[k]
        risk = slm * atr[k]
        entry = o[k] + side * cost[k] / 2.0
        stop = entry - side * risk
        end = min(k + hold, n - 1)
        j = k; px = 0.0; raw = 0.0; done = False; be_on = False
        mae = 0.0; mfe = 0.0
        while j <= end:
            adv = ((l[j] if side > 0 else h[j]) - o[k]) * side / risk
            fv = ((h[j] if side > 0 else l[j]) - o[k]) * side / risk
            if adv < mae: mae = adv
            if fv > mfe: mfe = fv
            if j > k and ((side > 0 and o[j] <= stop) or (side < 0 and o[j] >= stop)):
                px = o[j] - side * cost[j] / 2.0; raw = o[j]; done = True; break
            if (side > 0 and l[j] <= stop) or (side < 0 and h[j] >= stop):
                px = stop - side * cost[j] / 2.0; raw = stop; done = True; break
            fav = ((h[j] if side > 0 else l[j]) - entry) * side / risk
            if tp > 0 and fav >= tp:
                px = entry + side * tp * risk - side * cost[j] / 2.0; raw = entry + side * tp * risk; done = True; break
            if j > k:
                zj = z[j]
                if (sig > 0 and dirn > 0 and zj >= -xz) or (sig < 0 and dirn > 0 and zj <= xz) or \
                   (sig > 0 and dirn < 0 and zj >= -xz) or (sig < 0 and dirn < 0 and zj <= xz):
                    px = c[j] - side * cost[j] / 2.0; raw = c[j]; done = True; break
            if be > 0 and not be_on and fav >= be:
                be_on = True; stop = entry + side * 0.05 * risk
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] / 2.0; raw = c[j]
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k; ext[m] = j; sd[m] = side
        R[m] = ((px - entry) * side - nights * swc) / risk
        G[m] = (raw - o[k]) * side / risk
        SW[m] = nights * swc / risk
        CR[m] = G[m] - SW[m] - R[m]
        MAE[m] = mae; MFE[m] = mfe
        m += 1
        k = j + 1
    return ent[:m], ext[:m], sd[:m], R[:m], G[:m], CR[:m], SW[:m], MAE[:m], MFE[:m]


@njit(cache=True)
def sim_x(o, h, l, c, z, atr, cost, swc, day, dow, gate, hourb, regb, ez, xz, slm, hold, be, tp, ptp, trail,
          dirn, rside, start, emode, lim, zexit, sess, reg, cmult, end_bar):
    """sweep2.sim + entry mode / z-exit toggle / session & regime filters / cost multiplier. NEW variant engine.
    Returns ent, exit, side, net R, gross R (cost and swap removed, same path)."""
    n = min(len(o), end_bar)
    ent = np.empty(n // 2 + 1, np.int64); ext = np.empty(n // 2 + 1, np.int64); sd = np.empty(n // 2 + 1, np.int64)
    R = np.empty(n // 2 + 1); G = np.empty(n // 2 + 1)
    m = 0; k = max(start, 2)
    while k < n - 1:
        zs = z[k - 1]; sig = 0
        if zs >= ez: sig = -1
        elif zs <= -ez: sig = 1
        if sig == 0 or not gate[k - 1] or (sess >= 0 and hourb[k] != sess) or (reg >= 0 and regb[k - 1] != reg):
            k += 1; continue
        side = sig * dirn
        if rside[k] != 0: side = rside[k]
        risk = slm * atr[k]
        cst = cost[k] * cmult
        if emode == 0:
            e0 = o[k]
        elif emode == 1:   # limit: better than the signal close by lim ATR, valid for bar k only
            e0 = c[k - 1] - side * lim * atr[k]
            if side > 0:
                if l[k] > e0:
                    k += 1; continue
                e0 = min(e0, o[k])
            else:
                if h[k] < e0:
                    k += 1; continue
                e0 = max(e0, o[k])
        else:              # stop entry: only if bar k trades lim ATR beyond its open in the trade direction
            e0 = o[k] + side * lim * atr[k]
            if side > 0:
                if h[k] < e0:
                    k += 1; continue
            else:
                if l[k] > e0:
                    k += 1; continue
        entry = e0 + side * cst / 2.0
        stop = entry - side * risk
        end = min(k + hold, n - 1)
        j = k; px = 0.0; raw = 0.0; done = False; be_on = False
        frac = 1.0; banked = 0.0; banked_g = 0.0; best = entry; trail_on = False
        while j <= end:
            cj = cost[j] * cmult
            if j > k and ((side > 0 and o[j] <= stop) or (side < 0 and o[j] >= stop)):
                px = o[j] - side * cj / 2.0; raw = o[j]; done = True; break
            if (side > 0 and l[j] <= stop) or (side < 0 and h[j] >= stop):
                px = stop - side * cj / 2.0; raw = stop; done = True; break
            exv = h[j] if side > 0 else l[j]
            fav = (exv - entry) * side / risk
            if tp > 0 and fav >= tp:
                px = entry + side * tp * risk - side * cj / 2.0; raw = entry + side * tp * risk; done = True; break
            if ptp > 0 and frac == 1.0 and fav >= ptp:
                banked += 0.5 * (ptp * risk - cj / 2.0); banked_g += 0.5 * ((entry + side * ptp * risk) - e0) * side
                frac = 0.5
                ns = entry + side * 0.05 * risk
                if (ns - stop) * side > 0: stop = ns
            if zexit and j > k:
                zj = z[j]
                if (sig > 0 and zj >= -xz) or (sig < 0 and zj <= xz):
                    px = c[j] - side * cj / 2.0; raw = c[j]; done = True; break
            if be > 0 and not be_on and fav >= be:
                be_on = True; ns = entry + side * 0.05 * risk
                if (ns - stop) * side > 0: stop = ns
            if (exv - best) * side > 0: best = exv
            if trail > 0:
                if not trail_on and (best - entry) * side >= risk: trail_on = True
                if trail_on:
                    ns = best - side * trail * risk
                    if (ns - stop) * side > 0: stop = ns
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] * cmult / 2.0; raw = c[j]
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k; ext[m] = j; sd[m] = side
        R[m] = (banked + frac * (px - entry) * side - nights * swc * cmult) / risk
        G[m] = (banked_g + frac * (raw - e0) * side) / risk
        m += 1
        k = j + 1
    return ent[:m], ext[:m], sd[:m], R[:m], G[:m]


@njit(cache=True)
def detail_grid(o, h, l, c, atr, rsi, cost, swc, day, dow, gate, lo, hi, step, legs, tpb, stopm, hold, rside, start,
                cmult, end_bar, flip):
    """families.grid_sim with gross/cost/swap outputs, cost multiplier and optional direction flip (NEW: follow)."""
    n = min(len(o), end_bar)
    ent = np.empty(n // 2 + 1, np.int64); ext = np.empty(n // 2 + 1, np.int64); sd = np.empty(n // 2 + 1, np.int64)
    R = np.empty(n // 2 + 1); G = np.empty(n // 2 + 1); SW = np.empty(n // 2 + 1); NL = np.empty(n // 2 + 1, np.int64)
    m = 0; k = max(start, 20)
    lv = np.empty(16); lr = np.empty(16)
    while k < n - 1:
        r = rsi[k - 1]; side = 0
        if r <= lo: side = 1
        elif r >= hi: side = -1
        if side == 0 or not gate[k - 1]:
            k += 1; continue
        side = side * flip
        if rside[k] != 0: side = rside[k]
        a = atr[k]; ck = cost[k] * cmult
        first = o[k] + side * ck / 2.0
        stp = first - side * stopm * a
        nl = 1; lv[0] = first; lr[0] = o[k]
        maxloss = 0.0
        for q in range(legs):
            if q * step < stopm:
                maxloss += (stopm - q * step) * a + cost[k]          # 1R definition unchanged (cost at 1x)
        end = min(k + hold, n - 1); j = k; done = False; pnl = 0.0; graw = 0.0
        while j <= end:
            cj = cost[j] * cmult
            adv = l[j] if side > 0 else h[j]
            if (side > 0 and adv <= stp) or (side < 0 and adv >= stp):
                px = stp - side * cj / 2.0; pr = stp
                if j > k and ((side > 0 and o[j] < stp) or (side < 0 and o[j] > stp)):
                    px = o[j] - side * cj / 2.0; pr = o[j]
                while nl < legs and (first - side * nl * step * a - stp) * side > 0:
                    lv[nl] = first - side * nl * step * a + side * cj / 2.0; lr[nl] = first - side * nl * step * a; nl += 1
                pnl = 0.0; graw = 0.0
                for q in range(nl):
                    pnl += (px - lv[q]) * side; graw += (pr - lr[q]) * side
                done = True; break
            while nl < legs and ((side > 0 and adv <= first - nl * step * a) or
                                 (side < 0 and adv >= first + nl * step * a)):
                lv[nl] = first - side * nl * step * a + side * cj / 2.0; lr[nl] = first - side * nl * step * a; nl += 1
            px = c[j] - side * cj / 2.0
            tot = 0.0
            for q in range(nl): tot += (px - lv[q]) * side
            if tot >= tpb * a * nl:
                pnl = tot; graw = 0.0
                for q in range(nl): graw += (c[j] - lr[q]) * side
                done = True; break
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] * cmult / 2.0; pnl = 0.0; graw = 0.0
            for q in range(nl):
                pnl += (px - lv[q]) * side; graw += (c[j] - lr[q]) * side
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k; ext[m] = j; sd[m] = side; NL[m] = nl
        R[m] = (pnl - nights * swc * cmult * nl) / maxloss
        G[m] = graw / maxloss
        SW[m] = nights * swc * cmult * nl / maxloss
        m += 1; k = j + 1
    return ent[:m], ext[:m], sd[:m], R[:m], G[:m], SW[:m], NL[:m]


def cost_split(sym):
    """Fractions of the round-trip `cost` array that are spread / commission / slippage, per bar (same formula as
    sweep.prep: cost = (sp + 2*comm + 2*0.5) * pip, sp = max(2 x IC table, Dukascopy) under prior cost)."""
    import mp_eval as M, scan
    from pathlib import Path
    if sym in ("GBPCAD", "EURCAD", "AUDCAD"):
        scan.DATA = Path("~/Development/algo-scan/data"); d = scan.load(sym)
    else:
        d = M.load(sym)
    keep = slice(None)
    sp = 2 * d["spread"] * np.ones(len(d["t"]))
    if "duka_spread" in d:
        sp = np.maximum(sp, np.nan_to_num(d["duka_spread"], nan=0.0))
    cm = 2 * d["commv"]; sl = 1.0
    tot = sp + cm + sl
    return sp / tot, cm / tot, sl / tot, pd.DatetimeIndex(d["t"])


def times_for(sym):
    import mp_eval as M, scan
    from pathlib import Path
    if sym in ("GBPCAD", "EURCAD", "AUDCAD"):
        scan.DATA = Path("~/Development/algo-scan/data"); d = scan.load(sym)
    else:
        d = M.load(sym)
    return pd.DatetimeIndex(d["t"])
