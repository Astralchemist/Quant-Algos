"""Frozen scoring for PREREGISTERED_fxcarry_indextrend.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && SURR=1 python3 fxcarry_indextrend.py | tee fxcarry_indextrend.out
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
LB = (21, 63, 252); VOLW = 60; TV = 0.10; CAP = 4.0; NNULL = 200; TBAR = 2.24; START = "2008-01-01"
rng = np.random.default_rng(20261108)
RATE = {"USD": "IR3TIB01USM156N", "EUR": "IR3TIB01DEM156N", "GBP": "IR3TIB01GBM156N", "JPY": "IR3TIB01JPM156N",
        "AUD": "IR3TIB01AUM156N", "CHF": "IR3TIB01CHM156N", "NZD": "IR3TIB01NZM156N", "CAD": "IR3TIB01CAM156N"}


def fred(i):
    d = pd.read_csv(FRED / f"{i}.csv"); d.columns = ["date", "v"]
    d["v"] = pd.to_numeric(d["v"], errors="coerce")
    return d.set_index(pd.to_datetime(d["date"]))["v"].dropna()


def daily_from_h1(d):
    s = pd.Series(d["c"], index=pd.DatetimeIndex(d["t"]))
    return s.groupby(s.index.normalize()).last()


def fx():
    out = {}
    for s in M.PAIRS:
        d = M.load(s); out[s] = (daily_from_h1(d), float(np.nanmedian(d["duka_spread"])) * d["pipv"])
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = scan.load(s); dd = daily_from_h1(d); out[s] = (dd[dd.index < "2026-01-01"], float(np.nanmedian(d["spread"])) * d["pipv"])
    return out


def weekly_last(idx):
    wk = idx.to_period("W")
    return pd.Series(idx, index=idx).groupby(wk).transform("max") == idx


def trend_w(close):
    pos = close[close > 0]
    lr = np.log(pos).diff()
    s = sum(np.sign(np.log(pos / pos.shift(k))) for k in LB) / len(LB)
    sig = lr.rolling(VOLW).std() * np.sqrt(252)
    w = (s * TV / sig).clip(-CAP, CAP).reindex(close.index).ffill()
    return w.where(weekly_last(close.index)).dropna()


def run_asset(close, wreb, cost_frac, accrual=None):
    """cost_frac: Series or float, cost per unit turnover as a fraction of price. accrual: daily carry per unit w."""
    close = close[close > 0]
    w = pd.Series(np.nan, index=close.index); wr = wreb.reindex(close.index).dropna(); w.loc[wr.index] = wr.values
    held = w.ffill().shift(1)
    r = close.pct_change()
    pos = held.shift(1)
    gross = pos * r
    if accrual is not None:
        gross = gross + pos * accrual.reindex(close.index).ffill()
    turn = held.diff().abs().fillna(held.abs())
    net = gross - (turn * cost_frac).fillna(0.0)
    net = net[net.index >= START].dropna()
    return net


def weekly(x): return x.groupby(x.index.to_period("W")).sum()


def nw_t(x, lag=4):
    x = np.asarray(x, float); n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(v / n)


def summ(p, tag):
    eq = p.cumsum(); dd = (eq.cummax() - eq).max()
    h1, h2 = p[p.index.start_time < "2017-01-01"], p[p.index.start_time >= "2017-01-01"]
    s = dict(ann=p.mean() * 5200, t=nw_t(p), h1=h1.mean() * 5200, h2=h2.mean() * 5200, dd=dd * 100)
    print(f"{tag}: {s['ann']:+.2f}%/yr  NW t {s['t']:+.2f}  halves {s['h1']:+.2f} / {s['h2']:+.2f}  maxDD {s['dd']:.1f}%  weeks {len(p)}")
    return s


def shifted(wd):
    return {k: pd.Series(np.roll(v.values, int(rng.integers(26, max(27, len(v) - 26)))), index=v.index) for k, v in wd.items()}


def verdict(s, nulls, name):
    n95 = float(np.percentile(nulls, 95))
    c1 = s["ann"] > 0 and s["t"] > TBAR; c2 = s["ann"] > n95; c3 = s["h1"] > 0 and s["h2"] > 0
    print(f"  timing null: median {np.median(nulls):+.2f}, 95th {n95:+.2f} %/yr")
    print(f"  {name}: P1 t>{TBAR} {'PASS' if c1 else 'FAIL'} | P2 >null95 {'PASS' if c2 else 'FAIL'} | P3 halves {'PASS' if c3 else 'FAIL'}"
          f"  => {'PASS' if c1 and c2 and c3 else 'FAIL'}   (>=5%/yr: {'yes' if s['ann'] >= 5 else 'no'})")


print("=== PRE-REGISTERED FX carry + index/commodity trend (PREREGISTERED_fxcarry_indextrend.md) ===")
# ---------------- H1 FX carry ----------------
R = {c: fred(i) for c, i in RATE.items()}
FX = fx()
CW, ACC = {}, {}
for p, (close, sp) in FX.items():
    b, q = p[:3], p[3:]
    diff_m = (R[b] - R[q]).dropna()                                  # % per year, monthly, indexed by month start
    diff_m.index = diff_m.index.to_period("M") + 2                     # value of month m-2 used in month m (as-of)
    diff = pd.Series(diff_m.reindex(close.index.to_period("M")).values, index=close.index)
    s = np.sign(diff).where(diff.abs() >= 0.25, 0.0)
    sig = np.log(close).diff().rolling(VOLW).std() * np.sqrt(252)
    w = (s * TV / sig).clip(-CAP, CAP)
    CW[p] = w.where(weekly_last(close.index)).dropna()
    ACC[p] = diff / 100 / 252


def fx_port(wd, part="all"):
    cols = []
    for p, (close, sp) in FX.items():
        acc = ACC[p] if part in ("all", "accrual") else None
        if part == "accrual":
            net = run_asset(close, wd[p], 0.0, acc) - run_asset(close, wd[p], 0.0, None)
        else:
            net = run_asset(close, wd[p], sp / close, acc)
        cols.append(weekly(net).rename(p))
    return pd.concat(cols, axis=1, sort=True).mean(axis=1).dropna()


print("\n--- H1 FX carry, 19 pairs ---")
cov = {p: f"{CW[p].index[0].date()}..{CW[p].index[-1].date()}" for p in list(CW)[:3]}
print(f"  signal coverage sample: {cov}; share of weeks long base: "
      + " ".join(f"{p}:{(CW[p] > 0).mean():.2f}" for p in CW))
sC = summ(fx_port(CW), "  CARRY total (price + rate accrual - spread)")
summ(fx_port(CW, "price"), "  price part only (- spread)              ")
summ(fx_port(CW, "accrual"), "  rate accrual part only                   ")
yrs = fx_port(CW); print("  by year %: " + "  ".join(f"{y}:{v*100:+.1f}" for y, v in yrs.groupby(yrs.index.year).sum().items()))
verdict(sC, [fx_port(shifted(CW)).mean() * 5200 for _ in range(NNULL)], "H1 FX carry")

# ---------------- H2 index / commodity trend ----------------
IDX = {"NASDAQCOM": "INDEX", "NIKKEI225": "INDEX", "SP500": "INDEX", "DJIA": "INDEX",
       "DCOILBRENTEU": "COMMODITY", "DCOILWTICO": "COMMODITY", "DHHNGSP": "COMMODITY"}
CST = {"INDEX": 0.0002, "COMMODITY": 0.0005}
S = {k: fred(k) for k in IDX}
TW = {k: trend_w(v) for k, v in S.items()}


def it_port(wd, costs=True):
    by = {}
    for k, cls in IDX.items():
        net = run_asset(S[k], wd[k], CST[cls] if costs else 0.0)
        by.setdefault(cls, []).append(weekly(net).rename(k))
    cm = {c: pd.concat(v, axis=1, sort=True).mean(axis=1) for c, v in by.items()}
    return pd.concat(cm, axis=1, sort=True).mean(axis=1).dropna(), cm


print("\n--- H2 index + commodity trend (FRED daily closes) ---")
for k, v in S.items():
    print(f"  {IDX[k]:9} {k:13} {v.index[0].date()} .. {v.index[-1].date()}  obs {len(v)}  non-positive {int((v <= 0).sum())}")
pI, cm = it_port(TW)
sI = summ(pI, "  TREND portfolio (PRIOR costs)")
summ(it_port(TW, False)[0], "  TREND portfolio (no costs)   ")
for c, v in cm.items():
    summ(v.dropna(), f"    class {c:9}")
for k in IDX:
    summ(weekly(run_asset(S[k], TW[k], CST[IDX[k]])), f"      {k:13}")
print("  by year %: " + "  ".join(f"{y}:{v*100:+.1f}" for y, v in pI.groupby(pI.index.year).sum().items()))
verdict(sI, [it_port(shifted(TW))[0].mean() * 5200 for _ in range(NNULL)], "H2 index/commodity trend")
