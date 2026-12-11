"""Grid search over candidate Vendor-F1-EURAUD entry rules on IC Markets M1 bars.

For each rule and symbol it simulates TP/SL/time-exit trades on M1 bars
(bid OHLC + per-bar spread, commission charged in pips) and, for EURAUD and
AUDCAD, scores how closely the rule reproduces the vendor's real 2026 trades.

Bars: bars_<SYMBOL>.csv exported by MQL5/Scripts/ExportBars.mq5.
Caveat: MT5 M1 spread is one sample per bar, not the worst spread inside it,
so results are screening only; finalists are re-run in the MT5 tester on
real ticks.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
SYMBOLS = ["EURAUD", "AUDCAD", "NZDCAD", "GBPCAD", "EURSGD", "EURCAD",
           "XAUUSD", "EURUSD", "USDCAD", "EURGBP"]
COMMISSION_PIPS = 0.7      # $7/lot round trip on Raw, ~0.7 pip on FX
TP, SL = 4.0, 45.0
FLAT = 4 * 60              # 04:00 server, next day


def point_pip(sym):
    if sym == "XAUUSD":
        return 0.01, 0.1
    return 0.00001, 0.0001


def load(sym):
    df = pd.read_csv(DATA / f"bars_{sym}.csv")
    df["time"] = pd.to_datetime(df["time"], format="%Y.%m.%d %H:%M")
    df = df.drop_duplicates("time").set_index("time").sort_index()
    pt, pip = point_pip(sym)
    df["spr"] = df["spread"] * pt
    df["day"] = df.index.normalize()
    df["mod"] = df.index.hour * 60 + df.index.minute
    return df, pip


def day_tables(df):
    """Per server day: full-day high/low and running high/low up to each minute."""
    g = df.groupby("day")
    full = g.agg(hi=("high", "max"), lo=("low", "min"), op=("open", "first"), cl=("close", "last"))
    run_hi = g["high"].cummax()
    run_lo = g["low"].cummin()
    return full, run_hi, run_lo


def simulate(df, pip, full, run_hi, run_lo, rule):
    entry_mod = rule["entry"]
    sel = df[(df["mod"] == entry_mod) & (df.index.dayofweek <= 3)]
    times = df.index.values
    hi_a, lo_a = df["high"].values, df["low"].values
    cl_a, spr_a = df["close"].values, df["spr"].values
    days = list(full.index)
    day_pos = {d: i for i, d in enumerate(days)}
    out = []
    for ts, row in sel.iterrows():
        d = row["day"]
        i = day_pos[d]
        if rule["range"] == "today":
            # range before the entry bar
            prev_ts = ts - pd.Timedelta(minutes=1)
            if prev_ts not in run_hi.index or df.at[prev_ts, "day"] != d:
                continue
            hi, lo = run_hi.at[prev_ts], run_lo.at[prev_ts]
        elif rule["range"] == "prev":
            if i == 0:
                continue
            p = full.iloc[i - 1]
            hi, lo = p.hi, p.lo
        else:  # roll24: 24 h before entry
            k0 = df.index.get_loc(ts)
            a = int(np.searchsorted(times, np.datetime64(ts - pd.Timedelta(hours=24))))
            if k0 - a < 600:
                continue
            hi, lo = hi_a[a:k0].max(), lo_a[a:k0].min()
        rng = hi - lo
        if rng <= 0:
            continue
        rng_pips = rng / pip
        if rule["min_range"] and rng_pips < rule["min_range"]:
            continue
        spr_pips = row["spr"] / pip
        if rule["max_spread"] and spr_pips > rule["max_spread"]:
            continue
        mid = row["close"] + row["spr"] / 2
        pos = (mid - lo) / rng
        side = 1 if pos <= rule["zone"] else -1 if pos >= 1 - rule["zone"] else 0
        if rule["dir"] == "follow":
            side = -side
        if side == 0:
            continue
        k = df.index.get_loc(ts)
        entry = row["close"] + row["spr"] if side > 0 else row["close"]
        tp = entry + side * TP * pip
        sl = entry - side * SL * pip
        flat_at = np.datetime64(d + pd.Timedelta(days=1, minutes=FLAT))
        end = int(np.searchsorted(times, flat_at))
        if end <= k + 1:
            continue
        sl_ = slice(k + 1, end)
        if side > 0:   # long exits on bid
            hit_sl = lo_a[sl_] <= sl
            hit_tp = hi_a[sl_] >= tp
        else:          # short exits on ask
            hit_sl = hi_a[sl_] + spr_a[sl_] >= sl
            hit_tp = lo_a[sl_] + spr_a[sl_] <= tp
        first_sl = hit_sl.argmax() if hit_sl.any() else 10**9
        first_tp = hit_tp.argmax() if hit_tp.any() else 10**9
        if first_sl == first_tp == 10**9:
            px = cl_a[end - 1] if side > 0 else cl_a[end - 1] + spr_a[end - 1]
            res = (px - entry) * side / pip
        else:
            # same-bar ties count as the stop (conservative)
            res = -SL if first_sl <= first_tp else TP
        out.append((ts, side, res - COMMISSION_PIPS, spr_pips))
    return pd.DataFrame(out, columns=["time", "side", "pips", "spr"])


def vendor_days(path):
    t = pd.read_csv(path, parse_dates=["open_server"])
    t = t[t["open_server"] >= "2026-01-01"].copy()
    # entries after midnight belong to the previous evening's session
    t["day"] = (t["open_server"] - pd.Timedelta(hours=12)).dt.normalize()
    t["side"] = np.where(t["side"] == "Buy", 1, -1)
    return t.groupby(["symbol", "day"])["side"].first()


_DUMP = []  # [failed-edges]


def main():
    vend = vendor_days(DATA / "vendor_trades.csv")
    grid = [dict(entry=e, range=r, zone=z, dir=dr, max_spread=ms, min_range=mr)
            for e, r, z, dr, ms, mr in itertools.product(
                [22 * 60, 22 * 60 + 55, 23 * 60],
                ["today", "prev", "roll24"],
                [0.2, 0.3, 0.4],
                ["fade", "follow"],
                [None, 1.5],
                [None, 40])]
    rows = []
    cache = {}
    for sym in SYMBOLS:
        try:
            df, pip = load(sym)
        except FileNotFoundError:
            continue
        cache[sym] = (df, pip, *day_tables(df))
        print(f"loaded {sym}: {len(df)} bars", file=sys.stderr)
    for n, rule in enumerate(grid):
        for sym, (df, pip, full, rh, rl) in cache.items():
            tr = simulate(df, pip, full, rh, rl, rule)
            if tr.empty:
                continue
            _DUMP.append(tr.assign(cfg=n, sym=sym, **{k: str(v) for k, v in rule.items()}))  # [failed-edges] trade dump
            tr26 = tr[tr["time"] >= "2026-01-01"]
            r = dict(rule, sym=sym, trades=len(tr), net_pips=tr["pips"].sum(),
                     win=(tr["pips"] > 0).mean(),
                     pips_2025=tr[tr["time"] < "2026-01-01"]["pips"].sum(),
                     pips_2026=tr26["pips"].sum(), trades_2026=len(tr26))
            if sym in ("EURAUD", "AUDCAD"):
                v = vend.loc[sym] if sym in vend.index.get_level_values(0) else pd.Series(dtype=int)
                ours = tr26.assign(day=tr26["time"].dt.normalize()).groupby("day")["side"].first()
                both = ours.index.intersection(v.index)
                r["vendor_days"] = len(v)
                r["recall"] = len(both) / max(len(v), 1)
                r["precision"] = len(both) / max(len(ours), 1)
                r["side_match"] = (ours.loc[both] == v.loc[both]).mean() if len(both) else np.nan
            rows.append(r)
        if n % 20 == 0:
            print(f"rule {n}/{len(grid)}", file=sys.stderr)
    res = pd.DataFrame(rows)
    res.to_csv("grid_results.csv", index=False)
    pd.concat(_DUMP).to_csv("trades_research.csv.gz", index=False)  # [failed-edges]
    print("saved grid_results.csv", len(res))


if __name__ == "__main__":
    main()
