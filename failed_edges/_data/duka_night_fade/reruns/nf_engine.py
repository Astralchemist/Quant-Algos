"""Fast numba re-implementation of the duka night-fade simulator (sim_candles.simulate / cost_eval.trades),
extended with variants. Semantics copied from ~/duka/sim_candles.py and cost_eval.py:
 * price path = Dukascopy M1 MID (bid+ask)/2; costs = IC 2026 median spread per server minute (ticks_<SYM>.csv),
   x SPREAD_MULT; entry at o[k] +/- half spread; TP/SL measured on the bid (long) / ask (short) path;
   stop assumed first when TP and SL are inside one candle; time exit at the close of the last bar before the
   exit time (bid/ask); commission USD/lot RT; IC swap (x3 Wednesday night) if open at 00:00.
 * limit entry (cost_eval): price o[k] +/- half - side*L pips, lives 15 minutes, fills on low ask <= limit (long).
 * NEW (EXPLORATORY): stop entry (fill when the bid/ask path moves L pips in the trade direction within 15 min),
   direction follow (side = sign of the move), break-even (stop to entry once fav >= BE pips),
   entry hour 22 or 23, any exit hour, max-move filter.
R = net pips / SL pips.  Gross = mid-to-mid pips (spread, commission and swap all added back).

usage: called from nf_grid.py
"""
import numpy as np
import pandas as pd
from numba import njit
from pathlib import Path

NPZ = Path("~/duka/npz")
ICT = Path("~/vendor-F1-research")
CACHE = Path("~/failed-edges/reruns/duka_night_fade/cache")


def specs():
    s = pd.read_csv(ICT / "tick_specs.csv").set_index("symbol")
    s["pip"] = np.where(s["digits"].isin([3, 5]), s["point"] * 10, s["point"])
    s["usd_pip_lot"] = s["tick_value"] / s["tick_size"] * s["pip"]
    s["usd_point_lot"] = s["tick_value"] / s["tick_size"] * s["point"]
    return s


def spread_profile(sym):
    """Median IC spread (price units) per server minute-of-day, from 2026 ticks (as sim_candles.ic_spread_profile)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / f"spr_{sym}.npy"
    if p.exists():
        return np.load(p)
    df = pd.read_csv(ICT / f"ticks_{sym}.csv", usecols=["msc", "bid", "ask"])
    t = pd.to_datetime(df["msc"], unit="ms")
    mod = t.dt.hour * 60 + t.dt.minute
    prof = (df["ask"] - df["bid"]).groupby(mod).median()
    default = float(np.median(prof.values))
    arr = np.full(1440, np.nan)
    arr[prof.index.values] = prof.values
    arr = np.where(np.isfinite(arr), arr, default)   # sim_candles uses the median for missing minutes
    np.save(p, arr)
    return arr


class Pair:
    def __init__(self, sym, sp):
        z = np.load(NPZ / f"duka_{sym}.npz")
        self.sym = sym
        t = pd.DatetimeIndex(z["t"])
        self.tv = z["t"].astype("datetime64[m]").astype(np.int64)  # minutes since epoch
        self.o = (z["bid_o"] + z["ask_o"]) / 2
        self.h = (z["bid_h"] + z["ask_h"]) / 2
        self.l = (z["bid_l"] + z["ask_l"]) / 2
        self.c = (z["bid_c"] + z["ask_c"]) / 2
        self.mod = (t.hour * 60 + t.minute).values.astype(np.int64)
        self.dow = t.dayofweek.values.astype(np.int64)
        spec = sp.loc[sym]
        self.pip = float(spec["pip"])
        self.usd_pip = float(spec["usd_pip_lot"])
        self.swap_long_usd = float(spec["swap_long"] * spec["usd_point_lot"])
        self.swap_short_usd = float(spec["swap_short"] * spec["usd_point_lot"])
        self.prof = spread_profile(sym)
        # prior-24h range / price at each 23:00 (vol bucket feature)
        del z


@njit(cache=True)
def sim(tv, o, h, l, c, mod, dow, prof, pip, entry_h, lb, mn, mx, tp, sl, exit_off, dirn, etype, elim,
        be, smult, out):
    """Simulate every Mon-Thu night. exit_off = minutes after the night's 00:00 (e.g. 23*60+58 same night,
    24*60+240 = 04:00 next day). Writes rows to out: [k_entry, k_exit, side, res_pips_net_spread,
    spread_pips, held_midnight, mae_pips, mfe_pips, night_day_index, dow]. Returns n rows."""
    n = len(o)
    m = 0
    for k in range(1, n):
        if mod[k] != entry_h * 60 or dow[k] > 3:
            continue
        night0 = tv[k] - mod[k]                 # minutes at this day's 00:00
        # lookback bar j: first bar with t >= t_k - lb
        target = tv[k] - lb
        j = k
        while j > 0 and tv[j - 1] >= target:
            j -= 1
        if j >= k or tv[k] - tv[j] > lb + 5:
            continue
        move = (c[k - 1] - c[j]) / pip
        if abs(move) < mn or (mx > 0 and abs(move) > mx):
            continue
        side = -1 if move > 0 else 1
        side *= dirn
        tend = night0 + exit_off
        e = k
        while e < n and tv[e] < tend:
            e += 1
        if e <= k:
            continue
        # entry
        f = k
        half_k = prof[mod[k]] * smult / 2
        entry = o[k] + side * half_k
        if etype != 0:
            px = o[k] + side * half_k - side * elim * pip * (1 if etype == 1 else -1)
            f = -1
            for i in range(k, min(k + 15, e)):
                hi = prof[mod[i]] * smult / 2
                if etype == 1:   # limit: better price
                    if (side > 0 and l[i] + hi <= px) or (side < 0 and h[i] - hi >= px):
                        f = i; break
                else:            # stop entry: price must move elim pips in the trade direction first
                    if (side > 0 and h[i] + hi >= px) or (side < 0 and l[i] - hi <= px):
                        f = i; break
            if f < 0:
                continue
            entry = px
        stop_lvl = sl
        res = 0.0
        xi = e - 1
        done = False
        mae = 0.0
        mfe = 0.0
        be_on = False
        for i in range(f, e):
            hs = prof[mod[i]] * smult / 2
            if side > 0:
                fav = (h[i] - hs - entry) / pip
                adv = (entry - (l[i] - hs)) / pip
            else:
                fav = (entry - (l[i] + hs)) / pip
                adv = ((h[i] + hs) - entry) / pip
            if adv > -mae:
                mae = -adv
            if fav > mfe:
                mfe = fav
            if adv >= stop_lvl:
                res = -stop_lvl; xi = i; done = True; break
            if fav >= tp:
                res = tp; xi = i; done = True; break
            if be > 0 and not be_on and fav >= be:
                be_on = True
                stop_lvl = 0.0
        if not done:
            last = e - 1
            res = (c[last] - side * prof[mod[last]] * smult / 2 - entry) * side / pip
            xi = last
        spread_p = (prof[mod[f]] + prof[mod[xi]]) * smult / 2 / pip
        held = 1.0 if tv[xi] >= night0 + 1440 else 0.0
        out[m, 0] = f; out[m, 1] = xi; out[m, 2] = side; out[m, 3] = res; out[m, 4] = spread_p
        out[m, 5] = held; out[m, 6] = mae; out[m, 7] = mfe; out[m, 8] = night0 // 1440; out[m, 9] = dow[k]
        m += 1
    return m


def run(P: Pair, entry_h=23, lb=60, mn=3, mx=0, tp=4, sl=45, exit_off=24 * 60 + 240, dirn=1, etype=0, elim=0.0,
        be=0.0, smult=1.0, comm=7.0, swap_mult=1.0):
    out = np.empty((6000, 10))
    nrow = sim(P.tv, P.o, P.h, P.l, P.c, P.mod, P.dow, P.prof, P.pip, entry_h, lb, mn, mx, tp, sl, exit_off,
               dirn, etype, elim, be, smult, out)
    a = out[:nrow]
    side = a[:, 2]
    swap_usd = np.where(side > 0, P.swap_long_usd, P.swap_short_usd) * np.where(a[:, 9] == 2, 3, 1) * a[:, 5]
    swap_usd = np.where(swap_usd < 0, swap_usd * swap_mult, swap_usd)
    df = pd.DataFrame({
        "night": pd.to_datetime(a[:, 8].astype(np.int64), unit="D"),
        "entry_time": pd.to_datetime(P.tv[a[:, 0].astype(np.int64)], unit="m"),
        "exit_time": pd.to_datetime(P.tv[a[:, 1].astype(np.int64)], unit="m"),
        "pair": P.sym, "side": side.astype(int),
        "pips_net_spread": a[:, 3], "spread_pips": a[:, 4],
        "comm_pips": comm / P.usd_pip, "swap_pips": swap_usd / P.usd_pip,
        "mae_pips": a[:, 6], "mfe_pips": a[:, 7],
    })
    df["gross_pips"] = df["pips_net_spread"] + df["spread_pips"]
    df["net_pips"] = df["pips_net_spread"] - df["comm_pips"] + df["swap_pips"]
    df["usd_per_lot"] = df["pips_net_spread"] * P.usd_pip - comm + swap_usd
    df["r_net"] = df["net_pips"] / sl
    df["r_gross"] = df["gross_pips"] / sl
    df["cost_spread_r"] = df["spread_pips"] / sl
    df["cost_comm_r"] = df["comm_pips"] / sl
    df["cost_swap_r"] = -df["swap_pips"] / sl
    df["mae_r"] = df["mae_pips"] / sl
    df["mfe_r"] = df["mfe_pips"] / sl
    return df
