"""What was out of band on the nights the fade rule lost?

For every Mon-Thu 23:00 entry of the 'A shared' rule, measures the conditions
before entry and compares:
  - the COVID window (15 Feb - 30 Apr 2020) against normal years (2021+)
  - stopped-out trades against winners (all years)
Conditions: last-hour move, last-hour range, day range, prior-24h range, night
range after entry, max continuation of the move, Dukascopy spread, and
Dukascopy quote volume: last-hour volume vs that pair's median at the same time
of night, and the ask/bid volume imbalance in the last hour.

usage: python3 night_conditions.py <npz_dir> <ic_ticks_dir> SYM [SYM...]
"""
import sys

import numpy as np
import pandas as pd

import sim_candles as S

FEATS = ["last_hour_move", "hour_range", "day_range", "prior24_range", "night_range",
         "max_continuation", "duka_spread", "rel_volume", "ask_bid_imbalance"]


def nights(sym, sp):
    t, mid = S.load(sym)
    spec = sp.loc[sym]
    pip = spec["pip"]
    z = np.load(S.NPZ / f"duka_{sym}.npz")
    dspr = (z["ask_c"] - z["bid_c"]) / pip
    vol = (z["bid_v"] + z["ask_v"]) if "bid_v" in z.files else None
    imb = (z["ask_v"] - z["bid_v"]) if vol is not None else None
    tv = t.values
    mod = (t.hour * 60 + t.minute).values
    c, h, l = mid["c"], mid["h"], mid["l"]
    tr = S.simulate(sym, t, mid, S.ic_spread_profile(sym), spec, S.RULES["A shared"]).set_index("night")
    rows = []
    for k in np.flatnonzero((mod == 23 * 60) & (t.dayofweek <= 3)):
        night = pd.Timestamp(tv[k]).normalize()
        j = int(np.searchsorted(tv, tv[k] - np.timedelta64(60, "m")))
        d0 = int(np.searchsorted(tv, np.datetime64(night)))
        e = int(np.searchsorted(tv, np.datetime64(night + pd.Timedelta(days=1, hours=4))))
        a24 = int(np.searchsorted(tv, tv[k] - np.timedelta64(24, "h")))
        if j >= k or e <= k or d0 >= k:
            continue
        mv = (c[k - 1] - c[j]) / pip
        d = np.sign(mv) or 1
        path = (c[k:e] - c[k - 1]) * d / pip
        r = dict(sym=sym, night=night, last_hour_move=abs(mv),
                 hour_range=(h[j:k].max() - l[j:k].min()) / pip,
                 day_range=(h[d0:k].max() - l[d0:k].min()) / pip,
                 prior24_range=(h[a24:k].max() - l[a24:k].min()) / pip,
                 night_range=(h[k:e].max() - l[k:e].min()) / pip,
                 max_continuation=path.max(),
                 duka_spread=np.median(dspr[max(k - 30, 0):k + 30]),
                 pips=tr["pips"].get(night, np.nan))
        if vol is not None:
            v = vol[j:k].sum()
            r["hour_volume"] = v
            # + means more ask-side volume; signed by the move so + = flow in the move's direction
            r["ask_bid_imbalance"] = d * imb[j:k].sum() / v if v > 0 else np.nan
        rows.append(r)
    f = pd.DataFrame(rows)
    if "hour_volume" in f:
        # volume relative to the trailing 60-night median, so feed-wide growth over the years cancels out
        f["rel_volume"] = f["hour_volume"] / f["hour_volume"].rolling(60, min_periods=20).median()
    return f


def compare(a, b, la, lb):
    print(f"{'condition':18s} {la:>10s} {lb:>10s}  ratio  {lb} median at {la} percentile")
    for col in FEATS:
        if col not in a or a[col].isna().all():
            continue
        am, bm = a[col].median(), b[col].median()
        pct = (a[col] < bm).mean() * 100
        ratio = bm / am if am else np.nan
        print(f"{col:18s} {am:10.2f} {bm:10.2f}  x{ratio:4.1f}  p{pct:.0f}")


def main():
    sp = S.specs()
    f = pd.concat([nights(s, sp) for s in sys.argv[3:]], ignore_index=True)
    f.to_csv("night_conditions.csv", index=False)
    covid = f[(f.night >= "2020-02-15") & (f.night < "2020-05-01")]
    normal = f[f.night >= "2021-01-01"]
    print(f"== COVID window ({len(covid)} nights) vs normal 2021+ ({len(normal)} nights), medians")
    compare(normal, covid, "normal", "covid")
    traded = f.dropna(subset=["pips"])
    stops = traded[traded.pips <= -S.RULES["A shared"][4] + 0.1]
    wins = traded[traded.pips > 0]
    print(f"\n== stop-outs ({len(stops)}) vs winners ({len(wins)}), all years, medians")
    compare(wins, stops, "winners", "stopouts")


if __name__ == "__main__":
    main()
