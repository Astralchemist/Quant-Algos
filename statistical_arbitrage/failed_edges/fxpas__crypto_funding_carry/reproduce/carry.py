"""Frozen scoring for PREREGISTERED_carry.md. Run once (after carry_daily.py):
    cd ~/Development/algo-scan/protocol_2026-11-08 && python3 carry.py | tee carry.out
"""
import pickle, numpy as np, pandas as pd
from pathlib import Path
D = pickle.load(open(Path("~/Development/algo-scan/protocol_2026-11-08/carry_daily.pkl"), "rb"))
FS, FP = 0.0010, 0.0005; CAP = 1.5; NNULL = 200; rng = np.random.default_rng(20261108)


def coin(df, fees, switch=None):
    rs, rp = df.spot.pct_change(), df.perp.pct_change()
    if switch is None:
        on = pd.Series(1.0, index=df.index)
    else:
        on = switch
    held = on.shift(1).fillna(0.0)                      # decided at close d, held from close d+1
    held = held.shift(1).fillna(0.0)                    # return of day i uses the position held at close i-1
    gross = held * (df.fund + rs - rp)
    turn = held.diff().abs().fillna(held.abs())
    me = df.index.to_period("M"); month_end = pd.Series(me != np.roll(me, -1), index=df.index)
    rel = ((1 + rs).fillna(1) / (1 + rp).fillna(1))
    drift = (rel.groupby(me).cumprod() - 1).abs()                      # notional mismatch built up since month start
    reb = held * month_end * drift
    cost = (turn + reb) * (FS + FP) * fees
    return (gross - cost).dropna()


def port(fees, switches=None):
    r = pd.concat({k: coin(df, fees, None if switches is None else switches[k]) for k, df in D.items()}, axis=1)
    daily = r.where(r.notna()).mean(1) / CAP
    return daily.dropna()


def nw_t(x, lag=4):
    x = np.asarray(x, float); n = len(x); e = x - x.mean(); v = (e * e).mean()
    for k in range(1, lag + 1):
        v += 2 * (1 - k / (lag + 1)) * (e[k:] * e[:-k]).mean() * (n - k) / n
    return x.mean() / np.sqrt(v / n)


def summ(d, tag):
    w = d.groupby(d.index.to_period("W")).sum()
    h1, h2 = w[w.index.start_time < "2023-07-01"], w[w.index.start_time >= "2023-07-01"]
    eq = d.cumsum(); dd = (eq.cummax() - eq).max()
    s = dict(ann=w.mean() * 52 * 100, t=nw_t(w), h1=h1.mean() * 5200, h2=h2.mean() * 5200, worst=d.min() * 100, dd=dd * 100)
    print(f"{tag}: {s['ann']:+.2f}%/yr on capital  NW t {s['t']:+.2f}  halves {s['h1']:+.2f} / {s['h2']:+.2f} %/yr  "
          f"worst day {s['worst']:+.2f}%  maxDD {s['dd']:.2f}%")
    print("   by year %: " + "  ".join(f"{y}:{v*100:+.1f}" for y, v in d.groupby(d.index.year).sum().items()))
    return s


print("=== PRE-REGISTERED crypto funding carry (PREREGISTERED_carry.md) ===")
for k, df in D.items():
    print(f"  {k:9} {df.index[0].date()} .. {df.index[-1].date()}  days {len(df)}")
SW = {k: (df.fund.rolling(7).mean() > 0).astype(float) for k, df in D.items()}
sA = summ(port(1.0), "\nA always-on, PRIOR fees")
summ(port(0.0), "A always-on, no fees  ")
sB = summ(port(1.0, SW), "\nB switched, PRIOR fees")
summ(port(0.0, SW), "B switched, no fees   ")
print("   B share of days on: " + "  ".join(f"{k[:-4]}:{v.mean():.2f}" for k, v in SW.items()))
print("\nper coin, A, PRIOR fees, %/yr on capital:")
for k, df in D.items():
    c = coin(df, 1.0) / CAP
    print(f"   {k:9} {c.mean()*365*100:+.2f}  funding part {(df.fund.mean()*365*100/CAP):+.2f}  basis part {((df.spot.pct_change()-df.perp.pct_change()).mean()*365*100/CAP):+.2f}")
nulls = []
for _ in range(NNULL):
    sh = {k: pd.Series(np.roll(v.values, int(rng.integers(30, len(v) - 30))), index=v.index) for k, v in SW.items()}
    d = port(1.0, sh); w = d.groupby(d.index.to_period("W")).sum(); nulls.append(w.mean() * 5200)
n95 = float(np.percentile(nulls, 95))
print(f"\nB timing null (200 shifts): median {np.median(nulls):+.2f}, 95th pct {n95:+.2f} %/yr -> B {'BEATS' if sB['ann'] > n95 else 'does NOT beat'} the null")
c1 = sA["ann"] > 0 and sA["t"] > 2; c2 = sA["h1"] > 0 and sA["h2"] > 0; c3 = sA["worst"] > -5
print(f"\nA: P1 mean>0 & t>2 {'PASS' if c1 else 'FAIL'} | P2 both halves >0 {'PASS' if c2 else 'FAIL'} | "
      f"P3 worst day > -5% {'PASS' if c3 else 'FAIL'}  => {'PASS' if c1 and c2 and c3 else 'FAIL'}")
print(f"reported: A >= 5%/yr on capital? {'yes' if sA['ann'] >= 5 else 'no'}")
