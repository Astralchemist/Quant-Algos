"""Frozen scoring for PREREGISTERED_leadlag.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && SURR=1 python3 leadlag.py | tee leadlag.out
"""
import os, sys
os.environ["SURR"] = "1"
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/Development/algo-scan/holdout_mp"); sys.path.insert(0, "~/Development/algo-scan/code")
cwd = os.getcwd(); os.chdir("~/Development/algo-scan/holdout_mp")
import mp_eval as M, scan
os.chdir(cwd)

FRED = Path("~/Development/algo-scan/data_fred")
TV = 0.10; CAP = 4.0; NNULL = 200; TBAR = 2.24
rng = np.random.default_rng(20261108)
HYP = {"H1 oil->CAD": ("DCOILBRENTEU", -1, ["GBPCAD", "EURCAD", "AUDCAD", "NZDCAD", "USDCAD"]),
       "H2 equities->risk FX": ("NASDAQCOM", +1, ["AUDJPY", "EURJPY", "GBPJPY", "AUDUSD", "NZDUSD"])}


def fred(i):
    d = pd.read_csv(FRED / f"{i}.csv"); d.columns = ["date", "v"]
    d["v"] = pd.to_numeric(d["v"], errors="coerce")
    return d.set_index(pd.to_datetime(d["date"]))["v"].dropna()


def fx_daily(sym):
    if sym in M.PAIRS:
        d = M.load(sym); sp = float(np.nanmedian(d["duka_spread"])) * d["pipv"]
    else:
        scan.DATA = Path("~/Development/algo-scan/data"); d = scan.load(sym); sp = float(np.nanmedian(d["spread"])) * d["pipv"]
    s = pd.Series(d["c"], index=pd.DatetimeIndex(d["t"]))
    c = s.groupby(s.index.normalize()).last()
    c = c[(c.index >= "2007-06-01") & (c.index < "2026-01-01")]
    return c, sp


def nw_t(x, lag=5):
    x = np.asarray(x, float); n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(v / n)


def pair_returns(c, sp, sig_sign):
    """sig_sign: Series indexed by FX server date d (sign of the signal on day d), NaN = no signal."""
    r = c.pct_change()
    sigma = np.log(c).diff().rolling(60).std() * np.sqrt(252)
    w = (sig_sign.reindex(c.index) * TV / sigma).clip(-CAP, CAP).fillna(0.0)   # set at the close of day d
    gross = w.shift(1) * r                                                       # earned close d -> close d+1
    cost = w.diff().abs().fillna(w.abs()) * sp / c
    net = gross - cost
    keep = (c.index >= "2008-01-01")
    return net[keep].dropna(), gross[keep].dropna()


def run(signal, direction, pairs, FXD, shift=None):
    s = np.sign(np.log(signal).diff()) * direction
    if shift is not None:
        s = pd.Series(np.roll(s.values, shift), index=s.index)
    nets, grs = [], []
    for p in pairs:
        c, sp = FXD[p]
        n, g = pair_returns(c, sp, s)
        nets.append(n.rename(p)); grs.append(g.rename(p))
    return pd.concat(nets, axis=1).mean(axis=1), pd.concat(grs, axis=1).mean(axis=1), nets


def summ(x, tag):
    eq = x.cumsum(); dd = (eq.cummax() - eq).max()
    h1, h2 = x[x.index < "2017-01-01"], x[x.index >= "2017-01-01"]
    s = dict(ann=x.mean() * 252 * 100, t=nw_t(x), h1=h1.mean() * 25200, h2=h2.mean() * 25200, dd=dd * 100)
    print(f"{tag}: {s['ann']:+.2f}%/yr  NW t {s['t']:+.2f}  halves {s['h1']:+.2f} / {s['h2']:+.2f}  maxDD {s['dd']:.1f}%  days {len(x)}")
    return s


print("=== PRE-REGISTERED cross-market lead-lag (PREREGISTERED_leadlag.md) ===")
for name, (sid, direction, pairs) in HYP.items():
    sig = fred(sid); sig = sig[sig > 0]
    FXD = {p: fx_daily(p) for p in pairs}
    print(f"\n--- {name}: signal {sid} ({sig.index[0].date()}..{sig.index[-1].date()}), pairs {pairs} ---")
    lr = np.log(sig).diff()
    same = np.mean([lr.corr(np.log(FXD[p][0]).diff()) * direction for p in pairs])
    print(f"  same-day link (reported): mean corr(signal day d, FX day d) in the trade direction {same:+.3f}")
    net, gross, per = run(sig, direction, pairs, FXD)
    s = summ(net, "  NEXT-DAY rule, with spread")
    summ(gross, "  NEXT-DAY rule, gross      ")
    for x in per:
        print(f"     {x.name}: {x.mean()*25200:+.2f}%/yr  t {nw_t(x):+.2f}")
    print("  by year %: " + "  ".join(f"{y}:{v*100:+.1f}" for y, v in net.groupby(net.index.year).sum().items()))
    nulls = [run(sig, direction, pairs, FXD, int(rng.integers(60, len(sig) - 60)))[0].mean() * 25200 for _ in range(NNULL)]
    n95 = float(np.percentile(nulls, 95))
    c1 = s["t"] > TBAR; c2 = s["ann"] > n95; c3 = s["h1"] > 0 and s["h2"] > 0
    print(f"  timing null: median {np.median(nulls):+.2f}, 95th {n95:+.2f} %/yr")
    print(f"  {name}: P1 t>{TBAR} {'PASS' if c1 else 'FAIL'} | P2 >null95 {'PASS' if c2 else 'FAIL'} | P3 halves {'PASS' if c3 else 'FAIL'}"
          f"  => {'PASS' if c1 and c2 and c3 else 'FAIL'}   (>=5%/yr: {'yes' if s['ann'] >= 5 else 'no'})")
