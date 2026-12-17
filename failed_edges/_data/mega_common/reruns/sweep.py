"""Mega parameter sweep, worst-case costs, worst-regime baseline.

FROZEN RULES (written before the run, 2026-11-08):
Costs (worst case): spread = max(2 x IC table, Dukascopy raw) per bar (2 x table where no raw),
  commission x2, slippage 0.5 pip per side, swap = 2 x the worse side's cost charged on BOTH
  sides every night (no credits), triple on Wednesday.
Universe: 19 FX pairs, H1, 2007-2025 (GBPCAD/EURCAD/AUDCAD from 2006/2011 as available).
Grid: lookback x entry z x exit z x stop ATR x max hold x breakeven x TP x gate x direction.
Discovery = 2007-2016, check = 2017-2025.
A config SURVIVES only if, with worst-case costs:
  S1 mean R/trade > 0 in discovery
  S2 net R > 0 in each stress window: GFC 2008-09..2009-03, 2015 SNB/CNY 2015-01-15..2015-09-30,
     COVID 2020-02-15..2020-06-30, rate shock 2022-01..2022-12
  S3 net R > 0 over the top-20% volatility months (whole period)
  S4 >= 60% positive years (whole period), >= 100 trades in discovery
Then it is graded on the check period (2017-2025): mean R > 0 and monthly t.
Null: identical grid with trade direction randomised (fixed seed). Survivor counts and
check-period results are compared real vs null; only a real excess over null means anything.
"""
import os, sys, time
from pathlib import Path
import multiprocessing as mp
import numpy as np, pandas as pd
from numba import njit

MP = Path("~/Development/algo-scan/holdout_mp")
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
os.chdir(MP)
import mp_eval as M
import scan

COSTMODE = os.environ.get("COSTMODE", "prior")   # prior | data | gross  (protocol rerun 2026-11-08)
OUT = Path(os.environ.get("FE_OUT", "~/failed-edges/reruns/mega_common/out")) / COSTMODE  # failed-edges copy
OUT.mkdir(parents=True, exist_ok=True)
LOOK = [24, 48, 96, 168, 336, 504, 720]
EZ = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
XZ = [0.0, 0.5, 1.0]
SL = [2.0, 3.5, 5.0]
HOLD = [24, 72, 168]
BE = [0.0, 0.5, 1.0]          # 0 = off; else move stop to +0.05R once +BE R seen
TP = [0.0, 1.0, 2.0]          # 0 = off
GATE = [0, 1, 2]              # none, ranging (ER < 1y median), no vol spike (ATR < 1y p80)
DIRN = [1, -1]                # 1 = fade (mean reversion), -1 = follow (momentum)
WIN = [("2008-09-01", "2009-04-01"), ("2015-01-15", "2015-10-01"),
       ("2020-02-15", "2020-07-01"), ("2022-01-01", "2023-01-01")]
M0 = np.datetime64("2007-01", "M")
NMO = (np.datetime64("2026-01", "M") - M0).astype(int)


@njit
def sim(o, h, l, c, z, atr, cost, swc, day, dow, gate, ez, xz, slm, hold, be, tp, dirn, rside, start):
    n = len(o)
    ent = np.empty(n // 2, np.int64); R = np.empty(n // 2)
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
        j = k; px = 0.0; done = False; be_on = False
        while j <= end:
            if j > k and ((side > 0 and o[j] <= stop) or (side < 0 and o[j] >= stop)):
                px = o[j] - side * cost[j] / 2.0; done = True; break
            if (side > 0 and l[j] <= stop) or (side < 0 and h[j] >= stop):
                px = stop - side * cost[j] / 2.0; done = True; break
            fav = ((h[j] if side > 0 else l[j]) - entry) * side / risk
            if tp > 0 and fav >= tp:
                px = entry + side * tp * risk - side * cost[j] / 2.0; done = True; break
            if j > k:
                zj = z[j]
                if (sig > 0 and dirn > 0 and zj >= -xz) or (sig < 0 and dirn > 0 and zj <= xz) or \
                   (sig > 0 and dirn < 0 and zj >= -xz) or (sig < 0 and dirn < 0 and zj <= xz):
                    px = c[j] - side * cost[j] / 2.0; done = True; break
            if be > 0 and not be_on and fav >= be:
                be_on = True; stop = entry + side * 0.05 * risk
            j += 1
        if not done:
            j = end; px = c[j] - side * cost[j] / 2.0
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        ent[m] = k
        R[m] = ((px - entry) * side - nights * swc) / risk
        m += 1
        k = j + 1
    return ent[:m], R[:m]


def prep():
    D = {s: M.load(s) for s in M.PAIRS}
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = scan.load(s); d["sym"] = s; D[s] = d
    P = {}
    for s, d in D.items():
        t = d["t"]; c = pd.Series(d["c"])
        keep_from = int(np.searchsorted(t, np.datetime64("2007-01-01")))
        sp = 2 * d["spread"]
        if "duka_spread" in d:
            sp = np.maximum(sp, np.nan_to_num(d["duka_spread"], nan=0.0))
        pip = d["pipv"]
        cost = (sp + 2 * d["commv"] + 2 * 0.5) * pip                    # round-trip in price
        swc = 2 * max(-d["swap_lv"], -d["swap_sv"], abs(d["swap_lv"]), abs(d["swap_sv"])) * pip
        if COSTMODE == "data":    # observed quoted spread only (Dukascopy bid/ask, else measured spread); no priors
            dsp = d["duka_spread"] if "duka_spread" in d else d["spread"]
            cost = np.nan_to_num(np.asarray(dsp, float) * np.ones(len(t)), nan=0.0) * pip; swc = 0.0
        elif COSTMODE == "gross":
            cost = np.zeros(len(t)); swc = 0.0
        zz = {}
        for L in LOOK:
            mu = c.rolling(L).mean(); sd = c.rolling(L).std()
            zz[L] = ((c - mu) / sd.where(sd > 0)).fillna(0).values
        er = (c - c.shift(168)).abs() / c.diff().abs().rolling(168).sum()
        er_ok = (er < er.rolling(24 * 260, min_periods=24 * 60).median()).values
        a = pd.Series(d["atr"])
        atr_ok = (a < a.rolling(24 * 260, min_periods=24 * 60).quantile(0.8)).values
        mon = (t.astype("datetime64[M]") - M0).astype(np.int64)
        P[s] = dict(o=d["o"], h=d["h"], l=d["l"], c=d["c"], atr=d["atr"], cost=cost, swc=swc,
                    day=d["date"], dow=d["dow"].astype(np.int64), z=zz,
                    gates=[np.ones(len(t), np.bool_), er_ok, atr_ok], mon=mon, start=keep_from,
                    atrp=d["atr"] / d["c"])
    return P


P = None
RSIDE = {}


def vol_months():
    """Top-20% volatility months: mean ATR% across pairs per month."""
    acc = np.zeros(NMO); cnt = np.zeros(NMO)
    for p in P.values():
        mm = p["mon"]; ok = (mm >= 0) & (mm < NMO)
        acc += np.bincount(mm[ok], p["atrp"][ok], NMO); cnt += np.bincount(mm[ok], None, NMO)
    v = acc / np.maximum(cnt, 1)
    return v >= np.quantile(v[cnt > 0], 0.8)


def mon_idx(a, b):
    return (np.datetime64(a, "M") - M0).astype(int), (np.datetime64(b, "M") - M0).astype(int)


def run_cfg(args):
    cfg, null = args
    L, ez, xz, slm, hold, be, tp, g, dirn = cfg
    mo = np.zeros(NMO, np.float64); n_mo = np.zeros(NMO); disc_sum = disc_n = 0.0
    for s, p in P.items():
        rs = RSIDE[s] if null else RSIDE["_zero"][s]
        ent, R = sim(p["o"], p["h"], p["l"], p["c"], p["z"][L], p["atr"], p["cost"], p["swc"],
                     p["day"], p["dow"], p["gates"][g], ez, xz, slm, hold, be, tp, dirn, rs, p["start"])
        mm = p["mon"][ent]; ok = (mm >= 0) & (mm < NMO)
        mo += np.bincount(mm[ok], R[ok], NMO); n_mo += np.bincount(mm[ok], None, NMO)
    return cfg, null, mo.astype(np.float32), n_mo.astype(np.int32)


def init(seed_null):
    pass


def main():
    global P
    t0 = time.time()
    P = prep()
    rng = np.random.default_rng(12345)
    RSIDE["_zero"] = {s: np.zeros(len(p["o"]), np.int64) for s, p in P.items()}
    for s, p in P.items():
        RSIDE[s] = rng.choice(np.array([-1, 1], np.int64), len(p["o"]))
    print(f"prepped {len(P)} pairs in {time.time()-t0:.0f}s", flush=True)
    # warm-up compile
    run_cfg(((168, 2.5, 0.0, 3.5, 36, 0.0, 0.0, 0, 1), False))
    grid = [(L, ez, xz, sl, hd, be, tp, g, dn) for L in LOOK for ez in EZ for xz in XZ for sl in SL
            for hd in HOLD for be in BE for tp in TP for g in GATE for dn in DIRN]
    jobs = [(c, False) for c in grid] + [(c, True) for c in grid]
    print(f"{len(grid)} configs x 2 (real + null) = {len(jobs)} runs", flush=True)
    res = {}
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1))) as pool:
        for i, (cfg, null, mo, nm) in enumerate(pool.imap_unordered(run_cfg, jobs, chunksize=64)):
            res[(cfg, null)] = (mo, nm)
            if i % 5000 == 0:
                print(f"  {i}/{len(jobs)}  {time.time()-t0:.0f}s", flush=True)
    keys = list(res)
    MO = np.stack([res[k][0] for k in keys]); NM = np.stack([res[k][1] for k in keys])
    np.savez_compressed(OUT / "sweep_raw.npz", MO=MO, NM=NM,
                        cfg=np.array([k[0] for k in keys], np.float64), null=np.array([k[1] for k in keys]))
    print(f"done runs in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
