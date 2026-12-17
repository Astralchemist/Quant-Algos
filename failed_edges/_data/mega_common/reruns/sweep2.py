"""Sweep 2: z-score family with the full exit toolbox. Same frozen costs/rules as sweep.py.
New exits: partial TP (bank 50% at +PTP R, move rest to breakeven +0.05R) and trailing
stop (activates at +1R, trails TRAIL R behind the best price, checked from the next bar).
Grid: L x ez x xz x sl x hold x BE x TP x PTP x TRAIL x gate x dir = 93,312, plus random-direction null.
"""
import sys, time
import multiprocessing as mp
import numpy as np
from numba import njit
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S

LOOK = [48, 168, 504, 720]; EZ = [2.0, 2.5, 3.0, 3.5]; XZ = [0.0, 0.5]; SL = [2.0, 3.5, 5.0]
HOLD = [72, 168]; BE = [0.0, 0.5, 1.0]; TP = [0.0, 1.0, 2.0]; PTP = [0.0, 0.5, 1.0]
TRAIL = [0.0, 0.5, 1.0]; GATE = [0, 1, 2]; DIRN = [1, -1]


@njit
def sim(o, h, l, c, z, atr, cost, swc, day, dow, gate, ez, xz, slm, hold, be, tp, ptp, trail,
        dirn, rside, start):
    n = len(o)
    ent = np.empty(n // 2, np.int64); R = np.empty(n // 2)
    m = 0; k = max(start, 2)
    while k < n - 1:
        zs = z[k - 1]; sig = 0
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
        j = k; px = 0.0; done = False; be_on = False
        frac = 1.0; banked = 0.0; best = entry; trail_on = False
        while j <= end:
            if j > k and ((side > 0 and o[j] <= stop) or (side < 0 and o[j] >= stop)):
                px = o[j] - side * cost[j] / 2.0; done = True; break
            if (side > 0 and l[j] <= stop) or (side < 0 and h[j] >= stop):
                px = stop - side * cost[j] / 2.0; done = True; break
            ext = h[j] if side > 0 else l[j]
            fav = (ext - entry) * side / risk
            if tp > 0 and fav >= tp:
                px = entry + side * tp * risk - side * cost[j] / 2.0; done = True; break
            if ptp > 0 and frac == 1.0 and fav >= ptp:
                banked += 0.5 * (ptp * risk - cost[j] / 2.0); frac = 0.5
                ns = entry + side * 0.05 * risk
                if (ns - stop) * side > 0: stop = ns
            if j > k:
                zj = z[j]
                if (sig > 0 and zj >= -xz) or (sig < 0 and zj <= xz):
                    px = c[j] - side * cost[j] / 2.0; done = True; break
            if be > 0 and not be_on and fav >= be:
                be_on = True; ns = entry + side * 0.05 * risk
                if (ns - stop) * side > 0: stop = ns
            if (ext - best) * side > 0: best = ext
            if trail > 0:
                if not trail_on and (best - entry) * side >= risk: trail_on = True
                if trail_on:
                    ns = best - side * trail * risk
                    if (ns - stop) * side > 0: stop = ns
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] / 2.0
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k
        R[m] = (banked + frac * (px - entry) * side - nights * swc) / risk
        m += 1
        k = j + 1
    return ent[:m], R[:m]


P = None; RS = None; ZERO = None


def run_cfg(args):
    cfg, null = args
    L, ez, xz, slm, hold, be, tp, ptp, tr, g, dirn = cfg
    mo = np.zeros(S.NMO); nm = np.zeros(S.NMO)
    for s, p in P.items():
        rs = RS[s] if null else ZERO[s]
        ent, R = sim(p["o"], p["h"], p["l"], p["c"], p["z"][L], p["atr"], p["cost"], p["swc"], p["day"],
                     p["dow"], p["gates"][g], ez, xz, slm, hold, be, tp, ptp, tr, dirn, rs, p["start"])
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < S.NMO)
        mo += np.bincount(mm[ok], R[ok], S.NMO); nm += np.bincount(mm[ok], None, S.NMO)
    return cfg, null, mo.astype(np.float32), nm.astype(np.int32)


def main():
    global P, RS, ZERO
    t0 = time.time()
    S.LOOK = LOOK
    P = S.prep()
    rng = np.random.default_rng(12345)
    ZERO = {s: np.zeros(len(p["o"]), np.int64) for s, p in P.items()}
    RS = {s: rng.choice(np.array([-1, 1], np.int64), len(p["o"])) for s, p in P.items()}
    run_cfg(((168, 2.5, 0.0, 3.5, 72, 0.0, 0.0, 0.5, 1.0, 0, 1), False))
    grid = [(L, ez, xz, sl, hd, be, tp, pt, tr, g, dn) for L in LOOK for ez in EZ for xz in XZ for sl in SL
            for hd in HOLD for be in BE for tp in TP for pt in PTP for tr in TRAIL for g in GATE for dn in DIRN]
    jobs = [(c, False) for c in grid] + [(c, True) for c in grid]
    print(f"{len(grid)} configs x 2 = {len(jobs)} runs", flush=True)
    res = {}
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1))) as pool:
        for i, (cfg, null, mo, nm) in enumerate(pool.imap_unordered(run_cfg, jobs, chunksize=64)):
            res[(cfg, null)] = (mo, nm)
            if i % 10000 == 0:
                print(f"  {i}/{len(jobs)}  {time.time()-t0:.0f}s", flush=True)
    keys = list(res)
    np.savez_compressed(S.OUT / "sweep2_raw.npz", MO=np.stack([res[k][0] for k in keys]),
                        NM=np.stack([res[k][1] for k in keys]),
                        cfg=np.array([k[0] for k in keys], np.float64), null=np.array([k[1] for k in keys]))
    print(f"done runs in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
