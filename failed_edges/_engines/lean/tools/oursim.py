"""Our simulators, re-run on exactly the bars LEAN sees, so the two engines can be compared trade by trade.

Run with:  PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=~/failed-edges/lean/.numba_cache python3 oursim.py <strategy> <out.csv> [k=v ...]
Read-only on ~/Development/algo-scan: scan.py / mr_engine.py are imported (definitions only; their module level loads
no data). scan.load() is NOT used because it appends the sealed h1f_* 2026 bars (scan.py:42-49); load() below is a
copy of scan.py:40-66 without that block, and with the protocol "data" cost mode: duka_spread when the file has it,
else spread (protocol_2026-11-08/sweep.py:113-114). Costs: that per-bar spread + the file's $7/lot commission (comm),
no slippage (slip=0) unless given; swap from the file as the source strategy uses it.
continuation and ICT kernels are copied verbatim from protocol_2026-11-08/continuation.py:69-108 and ict.py:69-193
(importing those files would execute their whole run, including the sealed h1f holdout step).
"""
import os, sys, math
os.environ.setdefault("NUMBA_CACHE_DIR", "~/failed-edges/lean/.numba_cache")
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit

sys.path.insert(0, "~/Development/algo-scan/code")
import scan                     # noqa: E402  (definitions only)
import mr_engine as E           # noqa: E402

AS = Path("~/Development/algo-scan")
HOLD = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "NZDUSD", "EURGBP", "EURJPY", "GBPJPY", "AUDJPY",
        "EURCHF", "AUDNZD", "GBPAUD", "NZDCAD", "EURNZD", "GBPCHF"]
SEEN = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]


def load(sym, spread_mult=1.0):
    p = AS / ("holdout_mp" if sym in HOLD else "data") / f"h1_{sym}.npz"
    assert "h1f_" not in str(p) and sym in HOLD + SEEN
    z = np.load(p)
    d = {k: z[k] for k in z.files}
    t = d["t"].astype("datetime64[m]")
    keep = t < np.datetime64("2026-01-01")
    for k in list(d):
        if np.ndim(d[k]) and len(d[k]) == len(keep):
            d[k] = d[k][keep]
    t = d["t"].astype("datetime64[m]")
    n = len(t)
    pc = np.r_[np.nan, d["c"][:-1]]
    tr = np.maximum(d["h"] - d["l"], np.maximum(np.abs(d["h"] - pc), np.abs(d["l"] - pc)))
    atr = pd.Series(tr).rolling(14).mean().shift(1).bfill().values
    atr = np.maximum(atr, 1e-9)
    d.update(t=t, atr=atr, n=n, sym=sym)
    d["pipv"] = float(np.ravel(d["pip"])[0]); d["commv"] = float(np.ravel(d["comm"])[0])
    d["swap_lv"] = float(np.ravel(d["swap_long"])[0]); d["swap_sv"] = float(np.ravel(d["swap_short"])[0])
    d["year"] = t.astype("datetime64[Y]").astype(np.int64) + 1970
    d["date"] = t.astype("datetime64[D]").astype(np.int64)
    d["spread_field"] = "duka_spread" if "duka_spread" in d else "spread"
    d["spread"] = np.asarray(d[d["spread_field"]], float) * spread_mult
    scan.prep_rolls(d)
    return d


def frame(d, ei, xi, R, side=None, extra=None):
    df = pd.DataFrame(dict(sym=d["sym"], entry=pd.DatetimeIndex(d["t"][ei]).floor("h"), exit=pd.DatetimeIndex(d["t"][xi]), R=R))
    if side is not None:
        df["side"] = side
    return df


# ---------------- weekly MR (mr_engine.trades with the V2 gate of mp_eval.gate_v2) ----------------
def gate_v2(d, atrpct=0.0012, zmax=3.2):           # copy of holdout_mp/mp_eval.py:89-95
    L = E.CFG[0]
    mu, sd = d["rolls"][("sma", L)], np.maximum(d["rolls"][("std", L)], 1e-12)
    zs = np.r_[np.nan, ((d["c"] - mu) / sd)[:-1]]
    atrp = np.r_[np.nan, (d["atr"] / d["c"])[:-1]]
    g = (atrp >= atrpct) & (np.abs(zs) <= zmax)
    return np.nan_to_num(g, nan=0).astype(bool)


def run_mr(pairs, v2=False, slip=0.0, t0="2007-01-01", spread_mult=1.0, comm_mult=1.0, swap=1.0, cfg=None,
           atrpct=0.0012, zmax=3.2):
    out = []
    for s in pairs:
        d = load(s, spread_mult)
        d["commv"] *= comm_mult
        if cfg is None or tuple(cfg) == tuple(E.CFG):
            # the exact source path: mr_engine.trades (mr_engine.py:34-56)
            T = E.trades(d, 1.0, slip, swap, gate_v2(d, atrpct, zmax) if v2 else None)
            T["entry"] = pd.DatetimeIndex(T.entry).floor("h")
            out.append(T[["sym", "entry", "exit", "side", "R"]])
            continue
        # generic config (sweeps): the same calls with cfg in place of mr_engine.CFG
        L, zth, ez, stop, hold = cfg
        idx, side = scan.make_candidates("mrz", cfg, d)
        if v2:
            mu, sd_ = d["rolls"][("sma", L)], np.maximum(d["rolls"][("std", L)], 1e-12)
            zs = np.r_[np.nan, ((d["c"] - mu) / sd_)[:-1]]; atrp = np.r_[np.nan, (d["atr"] / d["c"])[:-1]]
            g = np.nan_to_num((atrp >= atrpct) & ((zmax <= 0) | (np.abs(zs) <= zmax)), nan=0).astype(bool)
            keep = g[idx]; idx, side = idx[keep], side[keep]
        mu, sd_ = d["rolls"][("sma", L)], np.maximum(d["rolls"][("std", L)], 1e-12)
        zz = (d["c"] - mu) / sd_
        sl_ = d["swap_lv"] if swap == 1 else (d["swap_lv"] * swap if d["swap_lv"] < 0 else 0.0)
        ss_ = d["swap_sv"] if swap == 1 else (d["swap_sv"] * swap if d["swap_sv"] < 0 else 0.0)
        ei, xi, ret, _ = scan.simulate_z(idx, side, zz, d["o"], d["h"], d["l"], d["c"], d["spread"],
                                         d["commv"] + 2 * slip, sl_, ss_, d["dow"], d["atr"], ez, stop, hold,
                                         d["pipv"], d["date"])
        sdm = dict(zip(idx.tolist(), side.tolist()))
        out.append(frame(d, ei, xi, ret / stop, np.array([sdm[k] for k in ei], dtype=np.int64)))
    T = pd.concat(out, ignore_index=True)
    return T[(T.entry >= t0) & (T.entry < "2026-01-01")]


# ---------------- scan.simulate families: fade / brk / brkall ----------------
def run_scan(fam, cfg, pairs, slip=0.0, t0="2007-01-01", spread_mult=1.0, comm_mult=1.0, swap=1.0):
    if fam == "fade":
        tp, sl, hold = cfg[5], cfg[6], cfg[7]
    elif fam == "brk":
        tp, sl, hold = cfg[4], cfg[5], cfg[6]
    else:
        tp, sl, hold = 3.0, 1.5, 168                                   # scan.py:323-325
    out = []
    for s in pairs:
        d = load(s, spread_mult)
        idx, side = scan.make_candidates(fam, cfg, d)
        ei, xi, ret, _ = scan.simulate(idx, side, d["o"], d["h"], d["l"], d["c"], d["spread"],
                                       d["commv"] * comm_mult + 2 * slip, d["swap_lv"] * swap, d["swap_sv"] * swap, d["dow"],
                                       d["atr"], tp, sl, hold, -1, d["pipv"], d["date"])
        sd = dict(zip(idx.tolist(), side.tolist()))
        out.append(frame(d, ei, xi, ret / sl, np.array([sd[k] for k in ei])))   # R = ATR units / stop ATR
    T = pd.concat(out, ignore_index=True)
    return T[(T.entry >= t0) & (T.entry < "2026-01-01")]


# ---------------- continuation (verbatim kernel, continuation.py:56-108) ----------------
def levels(H, tf):
    day = H.index.values.astype("datetime64[D]")
    key = day if tf == "D" else day - ((day.astype(np.int64) + 3) % 7).astype("timedelta64[D]")
    key = key.astype(np.int64)
    P = H.groupby(key).agg(h=("h", "max"), l=("l", "min"), c=("c", "last"))
    pc = P.c.shift(1)
    tr = np.maximum(P.h - P.l, np.maximum((P.h - pc).abs(), (P.l - pc).abs()))
    P["atr"] = tr.rolling(14, min_periods=5).mean()
    prev = P.shift(1).reindex(key)
    return prev.h.values, prev.l.values, prev.atr.values, key


@njit
def cont_run(o, h, l, c, ph, pl, atr, pid, cost_px, swc_px, day, dow, hold, tgt_on, flip):
    n = len(c); R = np.empty(n); at = np.empty(n, np.int64); xt = np.empty(n, np.int64); sd = np.empty(n, np.int64); m = 0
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
        R[m] = ((px - entry) * side - cost_px[k] - nights * swc_px) / risk; at[m] = k; xt[m] = q; sd[m] = side; m += 1
        busy = q
    return R[:m], at[:m], xt[:m], sd[:m]


def cost24_duka(d, comm_mult=1.0, slip=0.0):
    """continuation.fx_costs / ict.cost24 fallback branch (no h1f): Dukascopy-or-spread hourly median 2021-25 + comm."""
    t = pd.DatetimeIndex(d["t"]); rec = t.year >= 2021
    duka_h = pd.Series(d["spread"][rec]).groupby(t.hour[rec]).median().reindex(range(24)).ffill().bfill().values
    return duka_h + float(d["commv"]) * comm_mult + 2 * slip


def run_cont(tf, ex, pairs, costmode="table", t0="2007-01-01", spread_mult=1.0, comm_mult=1.0, slip=0.0, swap=1.0):
    HOLDB = {"D": 24, "W": 120}
    out = []
    for s in pairs:
        d = load(s, spread_mult)
        H = pd.DataFrame(dict(o=d["o"], h=d["h"], l=d["l"], c=d["c"]), index=pd.DatetimeIndex(d["t"]))
        H = H[~H.index.duplicated()].sort_index()
        ph, pl, atr, pid = levels(H, tf)
        ti = H.index
        if costmode == "table":
            cost_px = cost24_duka(d, comm_mult, slip)[ti.hour.values] * d["pipv"]
        else:                                                         # per-bar: spread at entry bar + exit ~ entry
            cost_px = (d["spread"] + d["commv"] * comm_mult + 2 * slip) * d["pipv"]
        swp = max(-d["swap_lv"], -d["swap_sv"], 0.0) * swap
        day = ti.values.astype("datetime64[D]").astype(np.int64); dow = ti.dayofweek.values.astype(np.int64)
        R, at, xt, sd = cont_run(H.o.values, H.h.values, H.l.values, H.c.values, ph, pl, atr, pid, cost_px,
                                 swp * d["pipv"], day, dow, HOLDB[tf], ex == "2R", np.zeros(1, np.int64))
        out.append(pd.DataFrame(dict(sym=s, entry=ti[at].floor("h"), exit=ti[xt], R=R, side=sd)))
    T = pd.concat(out, ignore_index=True)
    return T[(T.entry >= t0) & (T.entry < "2026-01-01")]


# ---------------- ICT (verbatim kernels, ict.py:36-39, 69-193) ----------------
def atr14(h, l, c):
    pc = np.r_[np.nan, c[:-1]]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    return pd.Series(tr).rolling(14).mean().shift(1).bfill().values


@njit
def kz(x):
    return (x >= 540 and x < 720) or (x >= 840 and x < 1020)


@njit
def detect(o, h, l, c, atr, mod, day, bpm, cell):
    n = len(c); E_ = np.empty(n, np.int64); SD = np.empty(n, np.int64); ST = np.empty(n); m = 0
    if cell <= 3:
        for k in range(16, n - 2):
            for side in (1, -1):
                if side == 1:
                    if not (l[k] > h[k - 2] and l[k] - h[k - 2] >= 0.25 * atr[k]): continue
                    zb, zt = h[k - 2], l[k]
                else:
                    if not (h[k] < l[k - 2] and l[k - 2] - h[k] >= 0.25 * atr[k]): continue
                    zb, zt = h[k], l[k - 2]
                ce = (zb + zt) / 2
                if cell <= 1:
                    for j in range(k + 1, min(k + 25, n - 1)):
                        if side == 1:
                            if c[j] < zb: break
                            if l[j] <= ce:
                                if cell == 0 or kz(mod[j + 1]):
                                    E_[m] = j + 1; SD[m] = 1; ST[m] = l[k - 2]; m += 1
                                break
                        else:
                            if c[j] > zt: break
                            if h[j] >= ce:
                                if cell == 0 or kz(mod[j + 1]):
                                    E_[m] = j + 1; SD[m] = -1; ST[m] = h[k - 2]; m += 1
                                break
                else:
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
                                    E_[m] = j + 1; SD[m] = -1; ST[m] = ext; m += 1
                                break
                        else:
                            ext = min(ext, l[j])
                            if l[j] <= zt and c[j] >= zb:
                                if cell == 2 or kz(mod[j + 1]):
                                    E_[m] = j + 1; SD[m] = 1; ST[m] = ext; m += 1
                                break
        return E_[:m], SD[:m], ST[:m]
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
                E_[m] = j + 1; SD[m] = side; ST[m] = h[j] if side == -1 else l[j]; m += 1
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
                            E_[m] = q + 1; SD[m] = -1; ST[m] = ext; m += 1; break
                    else:
                        if c[q] < zb: break
                        if l[q] <= ce:
                            E_[m] = q + 1; SD[m] = 1; ST[m] = ext; m += 1; break
                found = True
                break
    return E_[:m], SD[:m], ST[:m]


@njit
def ict_trade(o, h, l, c, atr, cost_px, E_, SD, ST, flip):
    n = len(c); R = np.empty(len(E_)); at = np.empty(len(E_), np.int64); xt = np.empty(len(E_), np.int64)
    sd_ = np.empty(len(E_), np.int64); m = 0; busy = -1
    for e in range(len(E_)):
        k = E_[e]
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
        R[m] = ((px - entry) * side - cost_px[k]) / risk; at[m] = k; xt[m] = j; sd_[m] = side; m += 1
        busy = j
    return R[:m], at[:m], xt[:m], sd_[:m]


CELLS = ["FVG", "FVG_KZ", "IFVG", "IFVG_KZ", "SWEEP", "SWEEP_FVG"]


def run_ict(cell, pairs, costmode="table", t0="2007-01-01", spread_mult=1.0, comm_mult=1.0, slip=0.0):
    out = []
    for s in pairs:
        d = load(s, spread_mult)
        t = d["t"].astype("datetime64[m]"); ti = pd.DatetimeIndex(t)
        mod = (ti.hour * 60 + ti.minute).values.astype(np.int64)
        day = t.astype("datetime64[D]").astype(np.int64)
        atr = atr14(d["h"], d["l"], d["c"])
        E_, SD, ST = detect(d["o"], d["h"], d["l"], d["c"], atr, mod, day, 0, CELLS.index(cell))
        o_ = np.argsort(E_, kind="stable"); E_, SD, ST = E_[o_], SD[o_], ST[o_]
        if costmode == "table":
            cost_px = cost24_duka(d, comm_mult, slip)[ti.hour.values] * d["pipv"]
        else:
            cost_px = (d["spread"] + d["commv"] * comm_mult + 2 * slip) * d["pipv"]
        R, at, xt, sd = ict_trade(d["o"], d["h"], d["l"], d["c"], atr, cost_px, E_, SD, ST, np.zeros(len(E_), np.int64))
        out.append(pd.DataFrame(dict(sym=s, entry=ti[at].floor("h"), exit=ti[xt], R=R, side=sd)))
    T = pd.concat(out, ignore_index=True)
    return T[(T.entry >= t0) & (T.entry < "2026-01-01")]


def main():
    strat, out = sys.argv[1], sys.argv[2]
    kw = dict(a.split("=", 1) for a in sys.argv[3:])
    pairs = kw.get("pairs", ",".join(SEEN)).split(",")
    t0 = kw.get("t0", "2007-01-01")
    sm = float(kw.get("spread_mult", 1)); cm = float(kw.get("comm_mult", 1)); slip = float(kw.get("slip", 0))
    sw = float(kw.get("swap", 1))
    if strat == "mr":
        T = run_mr(pairs, kw.get("v2", "0") == "1", slip, t0, sm, cm, sw, eval(kw["cfg"]) if "cfg" in kw else None,
                   float(kw.get("atrpct", 0.0012)), float(kw.get("zmax", 3.2)))
    elif strat in ("fade", "brk", "brkall"):
        T = run_scan(strat, eval(kw["cfg"]), pairs, slip, t0, sm, cm, sw)
    elif strat == "cont":
        T = run_cont(kw["tf"], kw["ex"], pairs, kw.get("costmode", "table"), t0, sm, cm, slip, sw)
    elif strat == "ict":
        T = run_ict(kw["cell"], pairs, kw.get("costmode", "table"), t0, sm, cm, slip)
    else:
        raise SystemExit(strat)
    T.sort_values(["entry", "sym"]).to_csv(out, index=False)
    print(f"{strat} {kw}: trades {len(T)} mean R {T.R.mean():+.4f} sum R {T.R.sum():+.1f} win {(T.R > 0).mean():.3f}")


if __name__ == "__main__":
    main()
