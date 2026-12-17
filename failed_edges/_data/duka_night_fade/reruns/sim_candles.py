"""Multi-year test of the night "fade the last move" rules on Dukascopy M1 candles.

Price path: Dukascopy mid ((bid+ask)/2) one-minute candles, 2017-2025, in IC
server time. Costs: IC Markets' own spread for each minute of the night (median
of 2026 IC ticks, ticks_<SYM>.csv), $7/lot commission, IC swap if held over
00:00 (x3 Wednesday). Dukascopy's own spread is ~10x IC's at 23:00, so it is
not used.

Within a minute the order of high and low is unknown: if both TP and SL are
inside one candle the stop is assumed first (conservative).

Reports per rule and pair: trades per month, win rate, net per year, and the
max drawdown when sized so the worst drawdown over the whole span is 3 % of
$10k. Also the A and B books from the forward test.

usage: python3 sim_candles.py <npz_dir> <ic_ticks_dir>
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

NPZ, ICT = Path(sys.argv[1]), Path(sys.argv[2])
# cost stress: multiply IC spreads and swap (e.g. by the worst month's Dukascopy spread ratio)
SPREAD_MULT = float(os.environ.get("SPREAD_MULT", "1"))
SWAP_MULT = float(os.environ.get("SWAP_MULT", "1"))
ACCOUNT, TARGET_DD, COMMISSION = 10_000.0, 0.03, 7.0
PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]

# rule: lookback min, min move, max move (0 off), tp, sl, exit hour after midnight, entry hour
RULES = {
    "A shared": (60, 3, 0, 4, 45, 4, 23),
    "B GBPCAD": (60, 5, 0, 6, 45, 4, 23),
    "B EURAUD": (60, 3, 20, 3, 45, 4, 23),
    "B USDCAD": (30, 3, 0, 6, 30, 2, 23),
    "ICM 23h": (15, 3, 0, 5, 250, 4, 23),
}


def ic_spread_profile(sym: str) -> dict[int, float] | None:
    """Median IC spread (price units) per server minute of the night, from 2026 ticks."""
    f = ICT / f"ticks_{sym}.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, usecols=["msc", "bid", "ask"])
    t = pd.to_datetime(df["msc"], unit="ms")
    mod = t.dt.hour * 60 + t.dt.minute
    return ((df["ask"] - df["bid"]).groupby(mod).median() * SPREAD_MULT).to_dict()


def load(sym: str):
    z = np.load(NPZ / f"duka_{sym}.npz")
    t = pd.DatetimeIndex(z["t"])
    mid = {k: (z[f"bid_{k}"] + z[f"ask_{k}"]) / 2 for k in "ohlc"}
    return t, mid


def specs():
    s = pd.read_csv(ICT / "tick_specs.csv").set_index("symbol")
    s["pip"] = np.where(s["digits"].isin([3, 5]), s["point"] * 10, s["point"])
    s["usd_pip_lot"] = s["tick_value"] / s["tick_size"] * s["pip"]
    s["usd_point_lot"] = s["tick_value"] / s["tick_size"] * s["point"]
    return s


def simulate(sym, t, mid, spr, spec, rule):
    lb, mn, mx, tp, sl, exit_h, entry_h = rule
    pip = spec["pip"]
    tv = t.values
    mod = (t.hour * 60 + t.minute).values
    o, h, l, c = mid["o"], mid["h"], mid["l"], mid["c"]
    entries = np.flatnonzero((mod == entry_h * 60) & (t.dayofweek <= 3))
    default = np.median(list(spr.values()))
    out = []
    for k in entries:
        j = int(np.searchsorted(tv, tv[k] - np.timedelta64(lb, "m")))
        if j >= k or tv[k] - tv[j] > np.timedelta64(lb + 5, "m"):
            continue
        move = (c[k - 1] - c[j]) / pip
        if abs(move) < mn or (mx and abs(move) > mx):
            continue
        side = -1 if move > 0 else 1
        half = spr.get(int(mod[k]), default) / 2
        entry = o[k] + side * half                       # buy at ask, sell at bid
        night = pd.Timestamp(tv[k]).normalize()
        end = int(np.searchsorted(tv, np.datetime64(night + pd.Timedelta(days=1, hours=exit_h))))
        if end <= k:
            continue
        seg = slice(k, end)
        half_seg = np.array([spr.get(int(m), default) / 2 for m in mod[seg]])
        if side > 0:   # long closes at bid
            fav = (h[seg] - half_seg - entry) / pip
            adv = (entry - (l[seg] - half_seg)) / pip
        else:          # short closes at ask
            fav = (entry - (l[seg] + half_seg)) / pip
            adv = ((h[seg] + half_seg) - entry) / pip
        i_sl = np.flatnonzero(adv >= sl)
        i_tp = np.flatnonzero(fav >= tp)
        a = i_sl[0] if len(i_sl) else 1 << 30
        b = i_tp[0] if len(i_tp) else 1 << 30
        if a == b == 1 << 30:
            last = end - 1
            px = c[last] - side * spr.get(int(mod[last]), default) / 2
            res, exit_i = (px - entry) * side / pip, last
        else:
            res, exit_i = (-sl, k + a) if a <= b else (tp, k + b)
        held = tv[exit_i] >= np.datetime64(night + pd.Timedelta(days=1))
        swap = 0.0
        if held:
            pts = spec["swap_long"] if side > 0 else spec["swap_short"]
            swap = pts * spec["usd_point_lot"] * (3 if night.dayofweek == 2 else 1)
            swap = swap * SWAP_MULT if swap < 0 else swap      # stress only the cost side
        out.append((night, side, res, res * spec["usd_pip_lot"] - COMMISSION + swap))
    return pd.DataFrame(out, columns=["night", "side", "pips", "usd"])


def summarise(name, sym, tr):
    if tr.empty:
        return None
    eq = tr["usd"].cumsum()
    dd = max((eq.cummax().clip(lower=0) - eq).max(), abs(tr["usd"].min()), 1.0)
    lots = TARGET_DD * ACCOUNT / dd
    months = max(tr["night"].dt.to_period("M").nunique(), 1)
    by_year = (tr.groupby(tr["night"].dt.year)["usd"].sum() * lots / ACCOUNT * 100).round(1)
    return dict(rule=name, sym=sym, trades=len(tr), per_month=round(len(tr) / months, 1),
                win=round((tr["usd"] > 0).mean(), 2), lots_3pct=round(lots, 2),
                ann_pct_at_3dd=round(tr["usd"].sum() * lots / ACCOUNT * 100 * 12 / months, 1),
                pos_years=f"{(by_year > 0).sum()}/{len(by_year)}",
                **{str(y): v for y, v in by_year.items()})


VENDOR = Path.home() / "myfxbook-algos/systems/Vendor-F1-EURAUD/trades.csv"


def vendor_compare(trades):
    """Vendor-F1-EURAUD's real trades vs our 'A shared' rule on its own pairs, per year."""
    if not VENDOR.exists():
        return
    v = pd.read_csv(VENDOR, parse_dates=["open_server"])
    v["night"] = (v["open_server"] - pd.Timedelta(hours=12)).dt.normalize()
    v["side_n"] = np.where(v["side"] == "Buy", 1, -1)
    print("\n== Vendor-F1-EURAUD vendor vs our 'A shared' rule (same pairs, same nights)")
    print(f"{'pair':7s} {'year':5s} {'vendor nights':>13s} {'our nights':>10s} {'both':>5s} {'same side':>9s} "
          f"{'vendor pips':>11s} {'our pips':>9s}")
    for sym in ("EURAUD", "AUDCAD"):
        ours = trades.get(("A shared", sym))
        if ours is None or ours.empty:
            print(f"{sym:7s} (no candle data yet)")
            continue
        vs = v[v["symbol"] == sym]
        for y in sorted(set(vs["night"].dt.year) & set(ours["night"].dt.year)):
            vy = vs[vs["night"].dt.year == y].groupby("night").agg(side=("side_n", "first"), pips=("pips", "sum"))
            oy = ours[ours["night"].dt.year == y].set_index("night")
            both = vy.index.intersection(oy.index)
            same = (vy.loc[both, "side"] == oy.loc[both, "side"]).mean() if len(both) else float("nan")
            print(f"{sym:7s} {y:<5d} {len(vy):13d} {len(oy):10d} {len(both):5d} {same:9.0%} "
                  f"{vy['pips'].sum():11.1f} {oy['pips'].sum():9.1f}")


def main():
    sp = specs()
    rows, trades = [], {}
    for sym in PAIRS:
        if not (NPZ / f"duka_{sym}.npz").exists():
            continue
        t, mid = load(sym)
        spr = ic_spread_profile(sym)
        if spr is None:
            print(f"{sym}: no IC spread profile, skipped")
            continue
        for name, rule in RULES.items():
            if name.startswith("B ") and not name.endswith(sym):
                continue
            tr = simulate(sym, t, mid, spr, sp.loc[sym], rule)
            trades[(name, sym)] = tr
            # [failed-edges] trade dump (added; no logic change)
            import os as _os
            _os.makedirs("trades_sim_candles", exist_ok=True)
            tr.to_csv(f"trades_sim_candles/{_os.environ.get('TAG','normal')}_{name.replace(' ','_')}_{sym}.csv", index=False)
            r = summarise(name, sym, tr)
            if r:
                rows.append(r)
    res = pd.DataFrame(rows)
    res.to_csv("candle_results.csv", index=False)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print("Return % per year at lots sized for a 3% max drawdown over the whole span:")
    print(res.to_string(index=False))
    vendor_compare(trades)
    # the forward-test books as portfolios
    for book, keys in {"A": [("A shared", s) for s in ("GBPCAD", "EURAUD", "USDCAD")],
                       "B": [(f"B {s}", s) for s in ("GBPCAD", "EURAUD", "USDCAD")]}.items():
        parts = [trades[k] for k in keys if k in trades]
        if len(parts) == 3:
            r = summarise(f"book {book}", "3 pairs", pd.concat(parts).groupby("night", as_index=False)["usd"].sum()
                          .assign(side=0, pips=0))
            print(f"\nbook {book} (GBPCAD+EURAUD+USDCAD):", r)


if __name__ == "__main__":
    main()
