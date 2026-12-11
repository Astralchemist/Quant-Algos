"""Score the frozen Vendor-G1 burst-breakout variants with the trailing exit (PREREGISTERED_Vendor-G1_trail.md).

usage: python3 gold_burst_eval.py <raw_tick_dir> <npz_dir> <ic_gold_npy_dir> <vendor trades.csv> \
                                  <from> <to> [spread_mult] [latency_ms]
"""
from __future__ import annotations

import itertools
import lzma
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

RAW, NPZ, ICD, VENDOR = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
START, END = pd.Timestamp(sys.argv[5]), pd.Timestamp(sys.argv[6])
SPREAD_MULT = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
LATENCY_MS = int(sys.argv[8]) if len(sys.argv) > 8 else 250
COMMISSION, OZ, ACCOUNT = 8.0, 100.0, 10_000.0
XS, PS = [1.5, 2.0, 2.5], [0, 15]
EXITS = {"E3": (None, 2.40, 1200)}   # trailing exit, see exit_e3()


def ic_half_spread():
    t = np.load(ICD / "gold_t.npy", mmap_mode="r")
    b = np.load(ICD / "gold_b.npy", mmap_mode="r")
    a = np.load(ICD / "gold_a.npy", mmap_mode="r")
    step = max(len(t) // 2_000_000, 1)                    # subsample for speed
    hrs = pd.DatetimeIndex(t[::step]).hour
    return (pd.Series(np.asarray(a[::step]) - np.asarray(b[::step])).groupby(hrs).median() / 2 * SPREAD_MULT).to_dict()


def to_server(utc_ms: np.ndarray) -> np.ndarray:
    idx = pd.DatetimeIndex(utc_ms.astype("datetime64[ms]")).tz_localize("UTC")
    return (idx.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta(hours=7)).values.astype("datetime64[ms]")


def load_ticks():
    """All downloaded hourly tick files -> (server time ms, mid) sorted."""
    ts, mids = [], []
    for f in sorted((RAW / "XAUUSD").glob("*/*.bi5")):
        raw = f.read_bytes()
        if not raw:
            continue
        d = np.frombuffer(lzma.decompress(raw), dtype=np.dtype([("ms", ">u4"), ("ask", ">u4"), ("bid", ">u4"),
                                                                ("av", ">f4"), ("bv", ">f4")]))
        base = np.datetime64(f"{f.parent.name}T{f.stem}:00:00", "ms").astype("int64")
        ts.append(base + d["ms"].astype("int64"))
        mids.append((d["ask"].astype(float) + d["bid"].astype(float)) / 2 / 1e3)
    t = to_server(np.concatenate(ts))
    m = np.concatenate(mids)
    o = np.argsort(t)
    return t[o], m[o]


def pre_range():
    z = np.load(NPZ / "duka_XAUUSD.npz")
    t = pd.DatetimeIndex(z["t"])
    df = pd.DataFrame({"h": z["bid_h"], "l": z["bid_l"]}, index=t)
    df = df[df.index.hour < 8]
    g = df.groupby(df.index.normalize())
    return g["h"].max().to_dict(), g["l"].min().to_dict()


def simulate(t, mid, half, pre_hi, pre_lo, X, P, exit_key):
    tp, sl, hold = EXITS[exit_key]
    out = []
    days = pd.DatetimeIndex(t).normalize()
    starts = np.flatnonzero(np.r_[True, days[1:] != days[:-1]])
    ends = np.r_[starts[1:], len(t)]
    for s, e in zip(starts, ends):
        day = days[s]
        if day < START or day > END or day.dayofweek > 3 or day not in pre_hi:
            continue
        w = np.flatnonzero((pd.DatetimeIndex(t[s:e]).hour >= 8) & (pd.DatetimeIndex(t[s:e]).hour < 18)) + s
        if len(w) < 100:
            continue
        tw, mw = t[w], mid[w]
        h = half.get(10, 0.05)
        bid = mw - h
        k10 = np.searchsorted(tw, tw - np.timedelta64(10, "s"))
        burst = mw - mw[k10]
        for side in (1, -1):
            ext0 = pre_hi[day] if side > 0 else pre_lo[day]
            px = bid if side > 0 else bid               # day extremes are measured on bid
            run = np.maximum.accumulate(np.r_[ext0, px[:-1]]) if side > 0 else np.minimum.accumulate(np.r_[ext0, px[:-1]])
            newext = (px > run) if side > 0 else (px < run)
            cond = newext & (burst * side >= X)
            if P > 0:
                raised = np.r_[False, (run[1:] != run[:-1])]
                last_raise = np.maximum.accumulate(np.where(raised, np.arange(len(run)), -1))
                since = np.where(last_raise >= 0, (tw - tw[np.clip(last_raise, 0, None)]).astype("timedelta64[s]").astype(float), 1e9)
                cond &= since >= P * 60
            hits = np.flatnonzero(cond)
            if not len(hits):
                continue
            i = hits[0]
            j = int(np.searchsorted(tw, tw[i] + np.timedelta64(LATENCY_MS, "ms")))
            if j >= len(tw):
                continue
            hh = half.get(int(pd.Timestamp(tw[j]).hour), h)
            entry = mw[j] + side * hh
            k_end = int(np.searchsorted(tw, tw[j] + np.timedelta64(hold, "s")))
            path = (mw[j:k_end] - side * hh - entry) * side if k_end > j else np.array([0.0])
            res = exit_e3(path, sl)
            out.append((day, side, tw[j], res * OZ - COMMISSION))
    return pd.DataFrame(out, columns=["day", "side", "time", "usd"])


def exit_e3(path, sl):
    """Stop -sl; break-even (+0.05) once the peak reaches +0.30; trail peak-0.40 once it reaches +0.60."""
    peak_prev = np.maximum.accumulate(np.r_[0.0, path[:-1]])
    stop = np.full(len(path), -sl)
    stop = np.where(peak_prev >= 0.30, np.maximum(stop, 0.05), stop)
    stop = np.where(peak_prev >= 0.60, np.maximum(stop, peak_prev - 0.40), stop)
    hit = np.flatnonzero(path <= stop)
    return path[hit[0]] if len(hit) else path[-1]


def holm(p):
    order = sorted(p, key=p.get)
    adj, run = {}, 0.0
    for i, k in enumerate(order):
        run = max(run, min(1.0, (len(order) - i) * p[k]))
        adj[k] = run
    return adj


def verdict(r, p_adj):
    ok = [r["net"] > 0,
          all(r["yearly"].get(y, 0) > 0 for y in (2023, 2024)),
          p_adj < 0.05,
          5 <= r["per_month"] <= 40]
    return "PASS(1,2,3,5)" if all(ok) else "FAIL " + "".join("." if o else "x" for o in ok)


def main():
    t, mid = load_ticks()
    half = ic_half_spread()
    pre_hi, pre_lo = pre_range()
    v = pd.read_csv(VENDOR, parse_dates=["open_server"])
    v = v[(v["open_server"] >= "2024-06-01") & (v["open_server"] <= END)]
    vset = {(r.open_server.normalize(), 1 if r.side == "Buy" else -1) for r in v.itertuples()}
    res, pv = {}, {}
    for X, P, ek in itertools.product(XS, PS, EXITS):
        name = f"X{X}-P{P}-{ek}"
        tr = simulate(t, mid, half, pre_hi, pre_lo, X, P, ek)
        if tr.empty:
            res[name] = None
            continue
        daily = tr.groupby("day")["usd"].sum()
        n = len(daily)
        tstat = daily.mean() / (daily.std(ddof=1) / math.sqrt(n)) if n > 2 and daily.std() > 0 else 0
        pv[name] = 0.5 * math.erfc(tstat / math.sqrt(2))     # one-sided, normal approx
        months = max(tr["day"].dt.to_period("M").nunique(), 1)
        yearly = tr.groupby(tr["day"].dt.year)["usd"].sum()
        eq = daily.cumsum()
        dd = max((eq.cummax().clip(lower=0) - eq).max(), 1e-9)
        ours = {(d, s) for d, s in zip(tr["day"], tr["side"]) if d >= pd.Timestamp("2024-06-01")}
        res[name] = dict(n=len(tr), per_month=len(tr) / months, win=(tr["usd"] > 0).mean(),
                         net=tr["usd"].sum(), per_trade=tr["usd"].mean(), yearly=yearly.round(0).to_dict(),
                         worst_year_pct=(yearly * 3.0 / dd * 100 / ACCOUNT * ACCOUNT / 100).min(),
                         vendor_recall=len(ours & vset) / max(len(vset), 1),
                         vendor_precision=len(ours & vset) / max(len(ours), 1))
    adj = holm(pv)
    print(f"Vendor-G1 burst breakout, {START.date()}..{END.date()}, spread x{SPREAD_MULT}, latency {LATENCY_MS} ms, $/lot")
    print(f"{'variant':14s} {'trades':>6s} {'/mo':>5s} {'win':>5s} {'net $/lot':>9s} {'$/trade':>8s} {'p_holm':>7s} "
          f"{'worst yr%':>9s} {'vend rec/prec':>13s}  per-year")
    for name, r in res.items():
        if r is None:
            print(f"{name:14s} no trades")
            continue
        print(f"{name:14s} {r['n']:6d} {r['per_month']:5.1f} {r['win']:5.0%} {r['net']:9.0f} {r['per_trade']:8.2f} "
              f"{adj.get(name, 1):7.3f} {r['worst_year_pct']:9.2f} {r['vendor_recall']:6.0%}/{r['vendor_precision']:<6.0%}  "
              f"{ {int(k): int(v) for k, v in r['yearly'].items()} }  {verdict(r, adj.get(name, 1))}")
    print("verdict = criteria 1,2,3,5 on this run; criterion 4 = net > 0 in the stress run (spread x2, latency 1000 ms)")


if __name__ == "__main__":
    main()
