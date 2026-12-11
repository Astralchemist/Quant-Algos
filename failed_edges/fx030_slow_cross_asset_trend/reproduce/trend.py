"""Frozen scoring for PREREGISTERED_trend.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && SURR=1 PYTHONPATH=../holdout_mp:../code \
        python3 trend.py   (after: ~/market-data/.venv/bin/python crypto_daily.py) | tee trend.out
"""
import os, sys, glob
os.environ["SURR"] = "1"
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/Development/algo-scan/holdout_mp"); sys.path.insert(0, "~/Development/algo-scan/code")
cwd = os.getcwd(); os.chdir("~/Development/algo-scan/holdout_mp")
import mp_eval as M, scan
os.chdir(cwd)

CR = Path("~/market-data/data/crypto")
LB = (21, 63, 252); VOLW = 60; TV = 0.10; CAP = 4.0; NNULL = 200; SEED = 20261108
rng = np.random.default_rng(SEED)


# ---------------- data ----------------
def daily_from_h1(d):
    s = pd.Series(d["c"], index=pd.DatetimeIndex(d["t"]))
    return s.groupby(s.index.normalize()).last()


def load_fx_gold():
    out = {}
    for s in M.PAIRS:
        d = M.load(s)
        sp = float(np.nanmedian(d["duka_spread"])) * d["pipv"]
        out[s] = ("FX", daily_from_h1(d), sp, None)
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD", "XAUUSD"):
        d = scan.load(s)
        sp = float(np.nanmedian(d["spread"])) * d["pipv"]
        cls = "GOLD" if s == "XAUUSD" else "FX"
        dd = daily_from_h1(d)
        if cls == "FX": dd = dd[dd.index < "2026-01-01"]
        out[s] = (cls, dd[dd.index >= "2008-01-01"] if cls == "GOLD" else dd, sp, None)
    return out


def load_crypto():
    """crypto_daily.pkl is built by crypto_daily.py from the Binance M1 + funding parquet files."""
    import pickle
    d = pickle.load(open(Path("~/Development/algo-scan/protocol_2026-11-08/crypto_daily.pkl"), "rb"))
    return {k: ("CRYPTO", dc, 0.0, fd) for k, (dc, fd) in d.items()}


# ---------------- strategy ----------------
def signals(close, annf):
    lr = np.log(close).diff()
    s = sum(np.sign(np.log(close / close.shift(k))) for k in LB) / len(LB)
    sig = lr.rolling(VOLW).std() * np.sqrt(annf)
    w = (s * TV / sig).clip(-CAP, CAP)
    wk = close.index.to_period("W")
    reb = pd.Series(close.index, index=close.index).groupby(wk).transform("max") == close.index   # last day of week
    return w.where(reb).dropna(), reb


def asset_daily(close, wreb, spread, funding, fee):
    """Daily net return with a one-day execution lag. wreb: weights at rebalance closes (index = dates)."""
    w = pd.Series(np.nan, index=close.index); w.loc[wreb.index] = wreb.values
    held = w.ffill().shift(1)                     # position held from the close AFTER the rebalance day
    r = close.pct_change()
    gross = held.shift(1) * r                     # return of day i uses the position held at close i-1
    turn = held.diff().abs().fillna(held.abs())
    cost = turn * (spread / close + fee)          # full spread per unit turnover (half on each side)
    net = gross - cost.fillna(0.0)
    if funding is not None:
        net = net - held.shift(1) * funding       # long pays positive funding
    return net.dropna(), gross.dropna()


def weekly(daily):
    return daily.groupby(daily.index.to_period("W")).sum()


def portfolio(assets, fee, wover=None):
    by = {}
    for name, (cls, close, sp, fu) in assets.items():
        wr = wover[name] if wover is not None else W0[name]
        net, _ = asset_daily(close, wr, sp, fu, fee if cls == "CRYPTO" else 0.0)
        net = net[net.index >= "2008-01-01"]          # pre-2008 bars are signal warm-up only
        by.setdefault(cls, []).append(weekly(net).rename(name))
    cls_ret = {c: pd.concat(v, axis=1).mean(1) for c, v in by.items()}
    port = pd.concat(cls_ret, axis=1).mean(1)
    return port.sort_index(), cls_ret


def nw_t(x, lag=4):
    x = np.asarray(x, float); n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(v / n)


def summ(p):
    eq = p.cumsum(); dd = (eq.cummax() - eq).max()
    return dict(ann=p.mean() * 52 * 100, t=nw_t(p), dd=dd * 100, n=len(p))


# ---------------- run ----------------
A_ = load_fx_gold(); A_.update(load_crypto())
W0 = {}
for k, (cls, close, sp, fu) in A_.items():
    W0[k], _ = signals(close, 365 if cls == "CRYPTO" else 252)
print("=== PRE-REGISTERED trend test (PREREGISTERED_trend.md) ===")
for k, (cls, close, sp, fu) in A_.items():
    print(f"  {cls:6} {k:9} {close.index[0].date()} .. {close.index[-1].date()}  days {len(close):5d}  spread/price {np.median(sp / close):.6f}")

res = {}
for fee in (0.0005, 0.0):
    p, cr = portfolio(A_, fee)
    s = summ(p); res[fee] = (p, s)
    h1, h2 = p[p.index.start_time < "2017-01-01"], p[p.index.start_time >= "2017-01-01"]
    print(f"\nPORTFOLIO (crypto fee {fee*100:.2f}%/side{' = PRIOR' if fee else ' = none'}): {s['ann']:+.2f}%/yr  NW t {s['t']:+.2f}  "
          f"maxDD {s['dd']:.1f}%  weeks {s['n']}  | 2008-16 {h1.mean()*5200:+.2f}%/yr  2017-26 {h2.mean()*5200:+.2f}%/yr")
    for c, v in cr.items():
        sv = summ(v); print(f"   class {c:6}: {sv['ann']:+.2f}%/yr  t {sv['t']:+.2f}  maxDD {sv['dd']:.1f}%  weeks {sv['n']}")
    yrs = p.groupby(p.index.year).sum() * 100
    print("   by year %: " + "  ".join(f"{y}:{v:+.1f}" for y, v in yrs.items()))

# sign flip
pf, _ = portfolio(A_, 0.0005, {k: -v for k, v in W0.items()})
print(f"\nSIGN-FLIP (fee 0.05%): {summ(pf)['ann']:+.2f}%/yr  t {summ(pf)['t']:+.2f}")

# timing null
nulls = []
for i in range(NNULL):
    wo = {}
    for k, v in W0.items():
        n = len(v); sh = int(rng.integers(26, max(27, n - 26)))
        wo[k] = pd.Series(np.roll(v.values, sh), index=v.index)
    nulls.append(summ(portfolio(A_, 0.0005, wo)[0])["ann"])
n95 = float(np.percentile(nulls, 95))
print(f"TIMING NULL ({NNULL} circular shifts): median {np.median(nulls):+.2f}%/yr, 95th pct {n95:+.2f}%/yr")

p, s = res[0.0005]
h1, h2 = p[p.index.start_time < "2017-01-01"], p[p.index.start_time >= "2017-01-01"]
c1 = s["ann"] > 0 and s["t"] > 2.0; c2 = s["ann"] > n95; c3 = h1.mean() > 0 and h2.mean() > 0
print(f"\nP1 mean>0 & NW t>2: {'PASS' if c1 else 'FAIL'} | P2 > null 95th: {'PASS' if c2 else 'FAIL'} | "
      f"P3 both halves >0: {'PASS' if c3 else 'FAIL'}  => {'PASS' if c1 and c2 and c3 else 'FAIL'}")
print(f"reported: >= 5%/yr at this sizing? {'yes' if s['ann'] >= 5 else 'no'}  (FX swap omitted: no data)")
