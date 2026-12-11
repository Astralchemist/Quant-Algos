"""Environment study: which entry contexts have higher net R, consistently?"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan
import snr

OUT = Path("~/failed-edges/reruns/weekly_mr_base/out")
CFG = (168, 2.5, 0.1, 3.5, 36)


def build(s):
    d = scan.load(s); scan.prep_rolls(d)
    idx, side = scan.make_candidates("mrz", CFG, d)
    mu = d["rolls"][("sma", 168)]; sd = np.maximum(d["rolls"][("std", 168)], 1e-12)
    z = (d["c"] - mu) / sd
    ei, xi, r, g = scan.simulate_z(idx, side, z, d["o"], d["h"], d["l"], d["c"], d["spread"],
                                   d["commv"] + 0.3, d["swap_lv"], d["swap_sv"], d["dow"], d["atr"],
                                   0.1, 3.5, 36, d["pipv"], d["date"])
    # features must use the signal bar k-1; entries are k
    ema200 = pd.Series(d["c"]).ewm(span=200, adjust=False).mean().values
    atr30 = pd.Series(d["atr"]).rolling(720).median().values
    d1 = snr.d1(s); lev = snr.levels(d1, 3)
    daylev = {int(d1["date"][i]): lev[i] for i in range(d1["n"])}
    ddates = d1["date"]; datr = d1["atr"]
    rows = []
    for q, (k, sv) in enumerate(zip(ei, side)):
        p = k - 1
        levels = []
        j = np.searchsorted(ddates, d["date"][p]) - 1
        if j >= 0: levels = daylev.get(int(ddates[j]), [])
        dists = []
        for price, typ, conf in levels:
            dist = (price - d["c"][p]) * sv / d["atr"][p]
            if (sv > 0 and typ == 1) or (sv < 0 and typ == -1):
                dists.append(dist)
        # nearest matching level ahead (signed, positive = beyond price)
        snr_dist = min(dists) if dists else np.nan
        snr_n = len(dists)
        rows.append(dict(
            sym=s, t=d["t"][k], R=r[q], side=sv,
            z_abs=abs(z[p]), vol_ratio=d["atr"][p] / max(atr30[p], 1e-12),
            atr_pct=100 * d["atr"][p] / d["c"][p], cost_atr=(d["spread"][k] + d["commv"] + 0.3) / (d["atr"][k] / d["pipv"]),
            hour=pd.Timestamp(d["t"][k]).hour, dow=pd.Timestamp(d["t"][k]).dayofweek,
            ema_dist=(d["c"][p] - ema200[p]) / d["atr"][p],
            ema_slope=(ema200[p] - ema200[max(0, p - 48)]) / d["atr"][p],
            snr_dist=snr_dist, snr_n=snr_n,
            prior5=(d["c"][p] - d["c"][max(0, p - 5)]) / d["atr"][p],
            prior20=(d["c"][p] - d["c"][max(0, p - 20)]) / d["atr"][p],
            range20=(pd.Series(d["h"][max(0, p - 20):p]).max() - pd.Series(d["l"][max(0, p - 20):p]).min()) / d["atr"][p],
            month_day=pd.Timestamp(d["t"][k]).day,
        ))
    return pd.DataFrame(rows)


def main():
    df = pd.concat([build(s) for s in ["GBPCAD", "EURCAD", "AUDCAD"]], ignore_index=True)
    df["date"] = df.t.dt.normalize(); df["year"] = df.t.dt.year
    df.to_csv(OUT / "env_trades.csv", index=False)
    feats = ["z_abs", "vol_ratio", "atr_pct", "cost_atr", "hour", "dow", "ema_dist",
             "ema_slope", "snr_dist", "snr_n", "prior5", "prior20", "range20", "month_day"]
    rows = []
    for f in feats:
        if f in ("hour", "dow", "month_day"):
            bins = sorted(df[f].unique()) if f == "dow" else pd.qcut(df[f], 6, duplicates="drop").cat.categories
        else:
            bins = pd.qcut(df[f], 5, duplicates="drop").cat.categories
        for b in bins:
            if f == "dow":
                m = df[f] == b
            elif f in ("hour", "month_day"):
                m = df[f] == b
            else:
                m = pd.cut(df[f], pd.qcut(df[f], 5, duplicates="drop").cat.categories).astype(str) == str(b)
            x = df[m]
            if len(x) < 80: continue
            def t(y):
                sd = y.std()
                return y.mean() / sd * np.sqrt(len(y)) if sd > 0 and len(y) > 5 else 0
            rows.append(dict(feature=f, bucket=str(b), n=len(x), mean=x.R.mean(),
                             fit=x[x.year <= 2015].R.mean(), val=x[(x.year >= 2016) & (x.year <= 2020)].R.mean(),
                             test=x[x.year >= 2021].R.mean(),
                             t=t(x.R)))
    r = pd.DataFrame(rows).sort_values("mean", ascending=False)
    r.to_csv(OUT / "env_scan.csv", index=False)
    pd.set_option("display.width", 220)
    print(r[(r.n >= 100) & (r.fit > 0) & (r.val > 0) & (r.test > 0)].head(30).to_string(index=False))


if __name__ == "__main__":
    main()
