"""Weekly ATR-z MR engine in TRUE stop-R, with hourly mark-to-market equity.

Written 2026-11-06 after the units bug (scan.simulate_z returns ATR units; the
stop is 3.5 ATR). Everything here is in R = multiples of the amount risked.

trades(d, ...)        -> per-trade frame with entry/exit index, side, R
mtm_curve(D, T)       -> hourly portfolio curve in R (closed + floating)
daily_stats(curve)    -> per-day open, intraday low, close (R)
prop_sim(curve, ...)  -> challenge pass/fail with 10% target, 10% max loss,
                         5% daily loss on MTM equity, rolling start dates
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan

CFG = (168, 2.5, 0.1, 3.5, 36)          # SMA/STD len, entry z, exit z, stop ATR, max bars


def zscore(d, L=CFG[0]):
    if "rolls" not in d:
        scan.prep_rolls(d)
    mu = d["rolls"][("sma", L)]
    sd = np.maximum(d["rolls"][("std", L)], 1e-12)
    return (d["c"] - mu) / sd


def trades(d, cost_mult=1.0, slip=0.15, swap_mult=1.0, gate=None):
    """gate: optional bool array over bars; entry bar k must have gate[k] True."""
    if "rolls" not in d:
        scan.prep_rolls(d)
    idx, side = scan.make_candidates("mrz", CFG, d)
    if gate is not None:
        keep = gate[idx]
        idx, side = idx[keep], side[keep]
    zz = zscore(d)
    sl_, ss_ = d["swap_lv"], d["swap_sv"]          # MT5 sign: positive = credit
    if swap_mult != 1:                             # stress: costs x mult, credits removed
        sl_ = sl_ * swap_mult if sl_ < 0 else 0.0
        ss_ = ss_ * swap_mult if ss_ < 0 else 0.0
    ei, xi, ret, _ = scan.simulate_z(idx, side, zz, d["o"], d["h"], d["l"], d["c"],
                                     d["spread"] * cost_mult, d["commv"] * cost_mult + 2 * slip,
                                     sl_, ss_,
                                     d["dow"], d["atr"], CFG[2], CFG[3], CFG[4],
                                     d["pipv"], d["date"])
    sd = dict(zip(idx.tolist(), side.tolist()))
    sides = np.array([sd[k] for k in ei], np.int64)
    half_in = (d["spread"][ei] * cost_mult + d["commv"] * cost_mult + 2 * slip) * d["pipv"] / 2
    entry_px = d["o"][ei] + sides * half_in
    return pd.DataFrame(dict(sym=d.get("sym", "?"), ei=ei, xi=xi, side=sides,
                             entry=d["t"][ei], exit=d["t"][xi], R=ret / CFG[3],
                             entry_px=entry_px, risk_px=CFG[3] * d["atr"][ei]))


def mtm_curve(D, T):
    """Hourly portfolio P&L in R. D: {sym: data}, T: trades frame (all syms).
    Floating P&L uses the bar close (mid) minus the exit half-cost; at exit the
    realised R replaces it. Returns a Series indexed by hour, cumulative R."""
    parts = []
    for s, g in T.groupby("sym"):
        d = D[s]
        n = d["n"]
        delta = np.zeros(n)                    # change in cumulative R at bar
        for k, j, side, epx, rpx, R in zip(g.ei, g.xi, g.side, g.entry_px, g.risk_px, g.R):
            float_r = (d["c"][k:j] - epx) * side / rpx      # floating at closes k..j-1
            path = np.r_[float_r, R]                         # bar j: realised
            inc = np.diff(np.r_[0.0, path])
            delta[k:j + 1] += inc
        parts.append(pd.Series(delta, index=pd.DatetimeIndex(d["t"])).groupby(level=0).sum())
    allp = pd.concat(parts, axis=1).fillna(0.0).sum(axis=1).sort_index()
    return allp.cumsum()


def daily_stats(curve):
    day = curve.index.normalize()
    g = curve.groupby(day)
    close = g.last()
    open_ = close.shift(1).fillna(0.0)
    low = g.min()
    return pd.DataFrame(dict(open=open_, low=np.minimum(low, open_), close=close))


def risk_stats(curve, risk):
    eq = 1 + risk * curve                       # linear (no compounding), % of start
    dd = (eq.cummax() - eq).max()
    ds = daily_stats(curve)
    worst_intraday = ((ds.open - ds.low) * risk)
    return dict(max_dd=float(dd), worst_day=float(worst_intraday.max()),
                p99_day=float(worst_intraday.quantile(.99)),
                days_over_5=int((worst_intraday >= 0.05).sum()),
                days_over_3=int((worst_intraday >= 0.03).sum()))


def prop_sim(curve, risk, days=30, target=0.10, max_loss=0.10, daily=0.05,
             step="7D", start=None, end=None):
    """Start an attempt every `step`; equity = 1 + risk*(R since start), hourly MTM.
    Fail on equity <= 1-max_loss or intraday drop from day-start equity >= daily
    (both as fractions of the starting balance). Pass when equity >= 1+target."""
    c = curve
    idx = c.index
    start = start or idx[0] + pd.Timedelta(days=30)
    end = end or idx[-1] - pd.Timedelta(days=days)
    res = []
    vals = c.values
    days_arr = idx.normalize().values
    for s in pd.date_range(start, end, freq=step):
        a = idx.searchsorted(s)
        b = idx.searchsorted(s + pd.Timedelta(days=days))
        if b - a < 10:
            continue
        base = vals[a - 1] if a > 0 else 0.0
        eq = 1 + risk * (vals[a:b] - base)
        dd_ = days_arr[a:b]
        out, t_out = 0, days
        day_open = 1.0
        cur = dd_[0]
        for i in range(len(eq)):
            if dd_[i] != cur:
                cur = dd_[i]
                day_open = eq[i - 1]
            if eq[i] <= 1 - max_loss or day_open - eq[i] >= daily:
                out = -1; t_out = (idx[a + i] - s).days; break
            if eq[i] >= 1 + target:
                out = 1; t_out = (idx[a + i] - s).days; break
        res.append((out, t_out))
    r = np.array(res)
    return dict(n=len(r), pass_=float((r[:, 0] == 1).mean()), fail=float((r[:, 0] == -1).mean()),
                open_=float((r[:, 0] == 0).mean()),
                med_days_to_pass=float(np.median(r[r[:, 0] == 1, 1])) if (r[:, 0] == 1).any() else np.nan)


def summary(T, curve, label, risks=(0.002, 0.005, 0.01, 0.02)):
    r = T.R.values
    mo = T.groupby(T.entry.dt.to_period("M")).R.sum()
    mo = mo.reindex(pd.period_range(mo.index.min(), mo.index.max(), freq="M"), fill_value=0)
    yrs = T.groupby(T.entry.dt.year).R.sum()
    t = r.mean() / r.std(ddof=1) * np.sqrt(len(r))
    print(f"\n=== {label} ===")
    print(f"trades {len(r)}  per month {len(r)/len(mo):.1f}  win {np.mean(r>0):.2f}  "
          f"mean R {r.mean():+.3f}  t {t:.2f}  avg win {r[r>0].mean():+.2f}  avg loss {r[r<=0].mean():+.2f}")
    print(f"monthly R: mean {mo.mean():+.2f}  sd {mo.std():.2f}  ratio {mo.mean()/mo.std():.2f}  "
          f"neg months {100*(mo<0).mean():.0f}%   positive years {(yrs>0).sum()}/{len(yrs)}")
    print("year R: " + " ".join(f"{y}:{v:+.0f}" for y, v in yrs.items()))
    for risk in risks:
        st = risk_stats(curve, risk)
        print(f"risk {100*risk:.1f}%: yearly ~{100*risk*mo.mean()*12:+.1f}% (simple)  maxDD {100*st['max_dd']:.1f}%  "
              f"worst day {100*st['worst_day']:.1f}%  99th pct day {100*st['p99_day']:.2f}%  "
              f"days >=3%: {st['days_over_3']}  days >=5%: {st['days_over_5']}")
    return mo
