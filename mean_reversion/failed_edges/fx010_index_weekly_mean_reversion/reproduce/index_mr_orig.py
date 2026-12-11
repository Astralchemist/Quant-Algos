"""Daily index mean-reversion test: NAS100, US30, SPX from Yahoo daily bars."""
from __future__ import annotations

import itertools
import json
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import scan

SYMS = {"NAS100": "%5ENDX", "US30": "%5EDJI", "SPX": "%5EGSPC"}
CACHE = Path("~/Development/algo-scan/data")


def fetch(name, ticker):
    f = CACHE / f"idx_{name}.csv"
    if f.exists():
        return pd.read_csv(f, parse_dates=["date"])
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?period1=1136073600&period2=1794000000&interval=1d&events=div%2Csplit")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    j = json.loads(urllib.request.urlopen(req, timeout=60).read())
    r = j["chart"]["result"][0]
    t = pd.to_datetime(r["timestamp"], unit="s").normalize()
    q = r["indicators"]["quote"][0]
    df = pd.DataFrame(dict(date=t, open=q["open"], high=q["high"], low=q["low"], close=q["close"])).dropna()
    df = df.drop_duplicates("date").sort_values("date")
    df.to_csv(f, index=False)
    return df


def prep(df):
    t = df.date.values.astype("datetime64[D]").astype("datetime64[m]")
    d = dict(t=t, o=df.open.values, h=df.high.values, l=df.low.values, c=df.close.values,
             n=len(df), date=t.astype("datetime64[D]").astype(np.int64),
             dow=(t.astype("datetime64[D]").astype(np.int64) + 3) % 7)
    pc = np.r_[np.nan, d["c"][:-1]]
    tr = np.maximum(d["h"] - d["l"], np.maximum(np.abs(d["h"] - pc), np.abs(d["l"] - pc)))
    d["atr"] = np.maximum(pd.Series(tr).rolling(14).mean().shift(1).bfill().values, 1e-9)
    # 3 index points round trip, spread 2 pts + commission 1 pt, in ATR units
    d["spread"] = np.full(len(t), 2.0)
    d["comm"] = np.full(len(t), 1.0)
    d["swap_lv"] = d["swap_sv"] = np.zeros(len(t))
    for L in (10, 15, 20, 30, 40):
        d[("sma", L)] = pd.Series(d["c"]).rolling(L).mean().shift(1).values
        d[("std", L)] = pd.Series(d["c"]).rolling(L).std().shift(1).values
    return d


def main():
    D = {k: prep(fetch(k, v)) for k, v in SYMS.items()}
    rows = []
    for L, zth, stop, hold in itertools.product([10, 15, 20, 30, 40], [1.5, 2.0, 2.5, 3.0],
                                                 [2.0, 2.5, 3.5], [10, 20, 30]):
        allr, allyr, alld = [], [], []
        for s, d in D.items():
            mu, sd = d[("sma", L)], np.maximum(d[("std", L)], 1e-12)
            z = (d["c"] - mu) / sd
            idx = np.flatnonzero((np.arange(d["n"]) >= max(L, 50)) & (np.abs(z) >= zth))
            side = (-np.sign(z[idx])).astype(np.int64)
            ei, xi, r, g = scan.simulate_z(idx, side, z, d["o"], d["h"], d["l"], d["c"],
                                            d["spread"], 1.0, 0.0, 0.0,
                                            d["dow"], d["atr"], 0.1, stop, hold, 1.0, d["date"])
            if len(r) < 10:
                continue
            t = d["t"][ei]
            allr.append(r); allyr.append(t.astype("datetime64[Y]").astype(int) + 1970); alld.append(d["date"][ei])
        if not allr:
            continue
        r = np.concatenate(allr); yr = np.concatenate(allyr); dt = np.concatenate(alld)
        o = np.argsort(dt); r, yr, dt = r[o], yr[o], dt[o]
        st = scan.pstats(r, dt, yr, 2006, 2015); sv = scan.pstats(r, dt, yr, 2016, 2020)
        stt = scan.pstats(r, dt, yr, 2021, 2025)
        if not (st and sv and stt):
            continue
        rows.append(dict(L=L, z=zth, stop=stop, hold=hold, n=len(r), mean=st["mean"],
                         fit=st["t"], val=sv["t"], test=stt["t"], fwd=scan.pstats(r, dt, yr, 2026, 2026)["t"] if scan.pstats(r, dt, yr, 2026, 2026) else 0))
    x = pd.DataFrame(rows)
    x.to_csv(CACHE.parent / "results/index_scan.csv", index=False)
    print(x[(x.fit > 1.5) & (x.val > 0.3) & (x.test > 0.3)].sort_values("fit", ascending=False).to_string())
    print("maxfit", x.fit.max(), "rows", len(x))


if __name__ == "__main__":
    main()
