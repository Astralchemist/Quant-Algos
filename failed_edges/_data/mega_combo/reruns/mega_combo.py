"""Mega combo: weekly MR (19 pairs) + night range fade (4 pairs), with risk overlays.

Everything here is EXPLORATORY: all data was seen by earlier tests.
Overlay rules are fixed up front (no parameter search) and use only past data.
Units: R = amount risked at the stop on one trade. Daily P&L per stream in R.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd

MP = Path("~/Development/algo-scan/holdout_mp")
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
os.chdir(MP)
import mp_eval as M  # sets SURR, imports scan / mr_engine
import scan, mr_engine as E

Y0, Y1 = "2011-01-01", "2026-01-01"


def mr_stream(stress):
    D = {s: M.load(s) for s in M.PAIRS}
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = scan.load(s); d["sym"] = s; scan.prep_rolls(d); D[s] = d
    args = (2, 0.5, 2) if stress else (1, 0.15, 1)
    T = pd.concat([E.trades(D[s], *args) for s in D], ignore_index=True)
    T = T[(T.entry >= Y0) & (T.entry < Y1)]
    curve = E.mtm_curve(D, T)
    return curve.groupby(curve.index.normalize()).last().diff().fillna(0)


def fade_stream(stress):
    f = pd.read_csv("~/duka/night_conditions_full.csv", parse_dates=["night"])
    f = f[f.sym.isin(["GBPCAD", "EURAUD", "USDCAD", "AUDCAD"]) & f.pips.notna()]
    cost = 2.72 if stress else 1.3
    f["R"] = (f.pips - cost) / 45.0          # SL 44.9 pips = 1 R
    s = f.groupby(f.night.dt.normalize()).R.sum()
    return s[(s.index >= Y0) & (s.index < Y1)]


def metrics(d, risk=0.005):
    d = d[d.index >= Y0]
    eq = d.cumsum(); dd = (eq.cummax() - eq).max()
    mo = d.resample("ME").sum()
    yrs = (d.index[-1] - d.index[0]).days / 365.25
    sh = d.mean() / d.std() * np.sqrt(252) if d.std() > 0 else np.nan
    return dict(R_per_yr=eq.iloc[-1] / yrs, sharpe=sh, maxDD_R=dd,
                calmar=(eq.iloc[-1] / yrs) / dd if dd > 0 else np.nan,
                worst_mo_R=mo.min(), pos_months=(mo > 0).mean(),
                pct_yr=100 * risk * eq.iloc[-1] / yrs, maxDD_pct=100 * risk * dd,
                pos_years=(d.resample("YE").sum() > 0).mean())


# ---- overlays (fixed rules, past data only) ----
def vol_target(x, win=120):
    """Scale stream so trailing daily sd = its own long-run median sd; scale clipped to [0.25, 1.5]."""
    sd = x.rolling(win, min_periods=60).std().shift(1)
    tgt = sd.expanding(min_periods=60).median()
    return x * (tgt / sd).clip(0.25, 1.5).fillna(1.0)


def equity_filter(x, win=120):
    """Trade a stream only while its own trailing 120-day P&L (shadow, unfiltered) is > 0."""
    on = (x.rolling(win, min_periods=60).sum().shift(1) > 0).astype(float)
    return x * on


def dd_brake(p):
    """Portfolio-level: full risk under 8R drawdown, half to 16R, quarter beyond. Recovers with equity."""
    out, eq, peak = [], 0.0, 0.0
    for v in p.values:
        dd = peak - eq
        k = 1.0 if dd < 8 else 0.5 if dd < 16 else 0.25
        r = v * k; out.append(r); eq += r; peak = max(peak, eq)
    return pd.Series(out, index=p.index)


def combine(streams, how):
    df = pd.DataFrame(streams).fillna(0.0)
    if how == "equal":
        w = pd.Series(1.0, index=df.columns)
    else:  # inverse vol using expanding past sd, normalised to sum = n
        sd = df.expanding(min_periods=60).std().shift(1)
        w = (1 / sd).div((1 / sd).sum(axis=1), axis=0).mul(len(df.columns)).fillna(1.0)
        return (df * w).sum(axis=1)
    return (df * w).sum(axis=1)


def run(stress):
    mr, fd = mr_stream(stress), fade_stream(stress)
    raw = {"weekly_MR": mr, "night_fade": fd}
    rows = {}
    for k, v in raw.items():
        rows[f"{k} alone"] = v
    rows["combo equal-risk"] = combine(raw, "equal")
    rows["combo inverse-vol"] = combine(raw, "invvol")
    vt = {k: vol_target(v) for k, v in raw.items()}
    rows["+ vol targeting"] = combine(vt, "invvol")
    ef = {k: equity_filter(v) for k, v in vt.items()}
    rows["+ equity-curve filter"] = combine(ef, "invvol")
    rows["+ drawdown brake (full stack)"] = dd_brake(combine(ef, "invvol"))
    rows["dd brake only (on inv-vol)"] = dd_brake(combine(raw, "invvol"))
    pd.to_pickle(rows, f"~/failed-edges/reruns/mega_combo/combo_streams_{'stress' if stress else 'base'}.pkl")  # failed-edges dump
    corr = pd.DataFrame(raw).fillna(0).corr().iloc[0, 1]
    tab = pd.DataFrame({k: metrics(v) for k, v in rows.items()}).T
    halves = pd.DataFrame({k: {"2011-18 R/yr": metrics(v[v.index < "2019"])["R_per_yr"],
                               "2019-25 R/yr": metrics(v[v.index >= "2019"])["R_per_yr"]}
                           for k, v in rows.items()}).T
    return tab.join(halves), corr


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    for stress in (False, True):
        tab, corr = run(stress)
        print(f"\n=== {'STRESS costs' if stress else 'BASE costs'}  2011-2025  (pct columns at 0.5% risk per R)  "
              f"daily corr MR vs fade {corr:+.3f}")
        print(tab.round(3).to_string())
        tab.to_csv(f"~/failed-edges/reruns/mega_combo/combo_{'stress' if stress else 'base'}.csv")
