"""FROZEN scoring for PREREGISTERED_weekly_mr_multipair.md. Run once.
usage: python3 mp_eval.py   (reads raw/<SYM>/<YYYY>-<MM>_<SIDE>.bi5, writes h1h_<SYM>.npz)"""
from __future__ import annotations

import lzma
import os
import struct
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path("~/Development/algo-scan/holdout_mp")  # failed-edges copy: data dir of the original
sys.path.insert(0, str(Path(__file__).parent))  # failed-edges copy: use copied scan/mr_engine
os.environ["SURR"] = "1"                       # scan.load: do not append 2026 forward bars
import scan
import mr_engine as E

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "NZDUSD", "EURGBP", "EURJPY",
         "GBPJPY", "AUDJPY", "EURCHF", "AUDNZD", "GBPAUD", "NZDCAD", "EURNZD", "GBPCHF"]
USD_PIP = {"USD": 10.0, "JPY": 6.7, "CHF": 12.5, "GBP": 13.4, "AUD": 6.5, "NZD": 5.8, "CAD": 7.2}
IC_SWAP = {"EURGBP": (-5.852, 0.171), "EURUSD": (-7.997, 1.323), "NZDCAD": (-1.034, -2.42)}  # points
# Fixed IC-Raw-style spread estimate in pips (frozen before data; not measured on holdout)
SPREAD = {"EURUSD": 0.2, "USDJPY": 0.3, "GBPUSD": 0.4, "AUDUSD": 0.3, "USDCHF": 0.4, "NZDUSD": 0.5,
          "EURGBP": 0.5, "EURJPY": 0.5, "EURCHF": 0.6, "AUDJPY": 0.6, "GBPJPY": 1.0, "AUDNZD": 1.0,
          "GBPAUD": 1.1, "NZDCAD": 1.0, "EURNZD": 1.5, "GBPCHF": 1.1}
Y0, Y1 = 2007, 2025
RISKS = (0.0025, 0.005, 0.0075, 0.01)


def decode(path: Path, scale: float, month_start: np.datetime64):
    raw = path.read_bytes()
    if not raw:
        return None
    b = lzma.decompress(raw)
    a = np.frombuffer(b, dtype=">u4,>u4,>u4,>u4,>u4,>f4")
    t = month_start + a["f0"].astype("timedelta64[s]")
    o, c, l, h = (a[f].astype(float) / scale for f in ("f1", "f2", "f3", "f4"))
    return pd.DataFrame(dict(o=o, h=h, l=l, c=c), index=pd.DatetimeIndex(t))


def build(sym: str):
    scale = 1e3 if sym.endswith("JPY") else 1e5
    pip = 0.01 if sym.endswith("JPY") else 0.0001
    sides = {}
    for side in ("BID", "ASK"):
        frames = []
        for y in range(Y0, Y1 + 1):
            for m in range(1, 13):
                f = HERE / "raw" / sym / f"{y}-{m:02d}_{side}.bi5"
                if f.exists():
                    df = decode(f, scale, np.datetime64(f"{y}-{m:02d}-01T00:00", "s"))
                    if df is not None and len(df):
                        frames.append(df)
        sides[side] = pd.concat(frames)
    bid, ask = sides["BID"], sides["ASK"]
    j = bid.join(ask, lsuffix="_b", rsuffix="_a", how="inner")
    j = j[(j.o_b > 0) & (j.o_a > 0)]
    j = j[~((j.h_b == j.l_b) & (j.o_b == j.c_b) & (j.h_a == j.l_a))]   # drop flat no-trade hours
    utc = j.index.tz_localize("UTC")
    server = utc.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta(hours=7)
    t = server.values.astype("datetime64[m]")
    o = ((j.o_b + j.o_a) / 2).values; h = ((j.h_b + j.h_a) / 2).values
    l = ((j.l_b + j.l_a) / 2).values; c = ((j.c_b + j.c_a) / 2).values
    duka_spread = np.maximum(((j.o_a - j.o_b) + (j.c_a - j.c_b)).values / 2 / pip, 0.1)
    spread = np.full(len(t), SPREAD[sym])
    comm = 7.0 / USD_PIP[sym[3:]]
    if sym in IC_SWAP:
        sl, ss = (v * 0.1 for v in IC_SWAP[sym])          # points -> pips (5-digit)
    else:
        sl = ss = -1.0                                     # MT5 sign: negative = cost
    dow = (t.astype("datetime64[D]").astype(np.int64) + 3) % 7
    minute = (t.astype("datetime64[m]").astype(np.int64) % 1440).astype(np.int64)
    raise RuntimeError("failed-edges copy: refusing to write into holdout_mp")
    np.savez_compressed(HERE / f"h1_{sym}.npz", t=t, o=o, h=h, l=l, c=c, spread=spread, duka_spread=duka_spread,
                        comm=comm, swap_long=sl, swap_short=ss,
                        dow=dow, minute=minute, pip=pip)


def load(sym):
    scan.DATA = HERE
    d = scan.load(sym)
    d["sym"] = sym
    scan.prep_rolls(d)
    return d


def gate_v2(d):
    L = E.CFG[0]
    mu, sd = d["rolls"][("sma", L)], np.maximum(d["rolls"][("std", L)], 1e-12)
    zs = np.r_[np.nan, ((d["c"] - mu) / sd)[:-1]]          # signal value at bar k-1
    atrp = np.r_[np.nan, (d["atr"] / d["c"])[:-1]]
    g = (atrp >= 0.0012) & (np.abs(zs) <= 3.2)
    return np.nan_to_num(g, nan=0).astype(bool)


def book(D, gate, cm=1, sl=0.15, sw=1):
    T = pd.concat([E.trades(D[s], cm, sl, sw, gate_v2(D[s]) if gate else None) for s in D],
                  ignore_index=True)
    T = T[(T.entry >= f"{Y0}-01-01") & (T.entry < f"{Y1+1}-01-01")]
    return T


def report(label, D, T, curve):
    mo = E.summary(T, curve, label, risks=RISKS)
    t, p2 = stats.ttest_1samp(mo.values, 0.0)
    p1 = p2 / 2 if t > 0 else 1 - p2 / 2
    yrs = T.groupby(T.entry.dt.year).R.sum()
    per = T.groupby("sym").R.agg(["count", "mean", "sum"]).round(3)
    print("per pair:\n" + per.to_string())
    # concurrency + correlation
    conc = np.zeros(len(curve))
    idx = curve.index
    for e, x in zip(T.entry, T.exit):
        a, b = idx.searchsorted(e), idx.searchsorted(x)
        conc[a:b] += 1
    dR = curve.groupby(curve.index.normalize()).last().diff()
    pair_daily = {s: E.mtm_curve(D, T[T.sym == s]).groupby(lambda x: x.normalize()).last().diff()
                  for s in T.sym.unique()}
    cm_ = pd.DataFrame(pair_daily).corr().values
    avg_corr = cm_[np.triu_indices_from(cm_, 1)].mean()
    print(f"max concurrent {int(conc.max())}  mean concurrent {conc.mean():.1f}  "
          f"avg pairwise daily corr {avg_corr:.3f}")
    print("prop 30d (10% target, 10% max loss, 5% daily MTM):")
    best = None
    for r in RISKS:
        p = E.prop_sim(curve, r, 30)
        print(f"  risk {100*r:.2f}%: pass {100*p['pass_']:.1f}%  fail {100*p['fail']:.1f}%  "
              f"unfinished {100*p['open_']:.1f}%  median days {p['med_days_to_pass']}")
        if p["pass_"] >= 0.5 and p["fail"] <= 0.2:
            best = r
    ratio = mo.mean() / mo.std()
    return dict(t=t, p1=p1, ratio=ratio, pos_years=(yrs > 0).mean(),
                pairs_pos=int((per["sum"] > 0).sum()), prop_ok=best is not None)


def main():
    if not all((HERE / f"h1_{s}.npz").exists() for s in PAIRS):
        for s in PAIRS:
            build(s)
            print("built", s, file=sys.stderr, flush=True)
    D = {s: load(s) for s in PAIRS}
    res = {}
    for v, gate in (("V1", False), ("V2", True)):
        T = book(D, gate)
        curve = E.mtm_curve(D, T)
        r = report(f"HOLDOUT {v} 16 pairs {Y0}-{Y1} base costs", D, T, curve)
        Ts = book(D, gate, 2, 0.5, 2)
        r["stress_mean"] = Ts.R.mean()
        print(f"{v} STRESS: trades {len(Ts)} mean R {Ts.R.mean():+.3f}")
        res[v] = r
    # Holm across 2
    order = sorted(res, key=lambda k: res[k]["p1"])
    print("\n=== VERDICT ===")
    for i, v in enumerate(order):
        r = res[v]
        p_holm = min(1.0, max(res[o]["p1"] * (2 - j) for j, o in enumerate(order[:i + 1])))
        c1 = p_holm < 0.05; c2 = r["stress_mean"] > 0; c3 = r["pos_years"] >= 0.6; c4 = r["pairs_pos"] >= 10
        edge = c1 and c2 and c3 and c4
        print(f"{v}: monthly t {r['t']:.2f} p {r['p1']:.4f} Holm {p_holm:.4f} [{'PASS' if c1 else 'FAIL'}]  "
              f"stress {r['stress_mean']:+.3f} [{'PASS' if c2 else 'FAIL'}]  "
              f"pos years {100*r['pos_years']:.0f}% [{'PASS' if c3 else 'FAIL'}]  "
              f"pairs positive {r['pairs_pos']}/16 [{'PASS' if c4 else 'FAIL'}]  "
              f"=> EDGE {'PASS' if edge else 'FAIL'}")
        print(f"    prop feasibility: monthly mean/sd {r['ratio']:.2f} (goal 0.5) "
              f"[{'MET' if r['ratio'] >= 0.5 else 'NOT MET'}]  30d pass>=50%/fail<=20% "
              f"[{'MET' if r['prop_ok'] else 'NOT MET'}]")
    # descriptive: Dukascopy raw spread instead of the table (harsh; that feed is wider)
    for v, gate in (("V1", False), ("V2", True)):
        DD = {}
        for s_, d in D.items():
            d2 = dict(d); d2["spread"] = d["duka_spread"]; DD[s_] = d2
        T = book(DD, gate)
        print(f"DESCRIPTIVE {v} with Dukascopy raw spread: trades {len(T)} mean R {T.R.mean():+.3f} "
              f"median spread {np.median(np.concatenate([d['duka_spread'] for d in D.values()])):.2f} pips")
    # exploratory 19-pair book
    print("\n--- EXPLORATORY (includes seen data): 16 holdout + GBPCAD/EURCAD/AUDCAD, 2011-2025 ---")
    scan.DATA = scan.Path("~/Development/algo-scan/data")
    D3 = {}
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = scan.load(s); d["sym"] = s; scan.prep_rolls(d); D3[s] = d
    DA = {**D, **D3}
    T = book(DA, False)
    T = T[T.entry >= "2011-01-01"]
    curve = E.mtm_curve(DA, T)
    curve = curve[curve.index >= "2011-01-01"]
    E.summary(T, curve, "EXPLORATORY 19 pairs V1", risks=RISKS)
    for r_ in RISKS:
        p = E.prop_sim(curve, r_, 30)
        print(f"  30d risk {100*r_:.2f}%: pass {100*p['pass_']:.1f}% fail {100*p['fail']:.1f}%")


if __name__ == "__main__":
    main()
