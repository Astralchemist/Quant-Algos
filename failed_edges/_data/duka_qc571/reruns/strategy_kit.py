"""Strategy kit: a core signal + pluggable adapters, run on hourly or minute bars with IC costs.

A strategy = one CORE (its own entry rule, nothing else) + ADAPTERS:
  sizing   : how big each position is (mini fixed lots, or fixed leverage)
  filters  : extra conditions an entry must pass (session, no-Friday, burst, pause, trend, ...)
  exits    : how a position is managed and closed (core ATR bracket, same-day close,
             overnight only past break-even, vendor-style stop -> break-even -> trail)

Bars: DataFrame indexed by NY time at bar END, columns o/h/l/c (mid prices), plus 'daily'
(a Series of daily closes, NY 17:00) for daily-trend adapters. Everything is in price units
of the instrument; P&L is converted to account % through the sizing adapter.

The first core is QC #571 (Gold NY Session Trend Breakout). run(core=Core571(), adapters=[])
must reproduce systems/qc-571-gold-ny/sim_571.py.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd


# ----------------------------------------------------------------------------- context
@dataclass
class Ctx:
    """Per-bar state shared by the core and the adapters."""
    i: int
    t: pd.Timestamp
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray
    atr: np.ndarray
    e50: np.ndarray
    e200: np.ndarray
    entries_today: int = 0


@dataclass
class Position:
    side: int
    entry: float
    t0: pd.Timestamp
    size: float                      # account leverage (notional / equity) of the first unit
    sl: float
    tp: float
    units: list = field(default_factory=list)   # (price, leverage)
    flags: dict = field(default_factory=dict)


# ----------------------------------------------------------------------------- core
class Core571:
    """QC #571 entry: break of an adaptive 48-96 bar range, with ATR expansion, daily EMA50/200
    alignment and a 0.2 ATR close-to-close push. One entry per day inside 07-13 NY, none Fri >= 12."""
    name = "571"

    def signal(self, x: Ctx) -> int:
        i, t = x.i, x.t
        if not (7 <= t.hour <= 13) or (t.weekday() == 4 and t.hour >= 12):
            return 0
        if i < 121 or np.isnan(x.atr[i]) or np.isnan(x.e200[i]):
            return 0
        avg = np.mean(x.atr[i - 23:i + 1])
        if x.atr[i] < avg:
            return 0
        lb = int(max(48, min(96, 72 / (x.atr[i] / avg))))
        hh, ll = x.h[i - lb:i].max(), x.l[i - lb:i].min()
        c, last, a = x.c[i], x.c[i - 1], x.atr[i]
        if c > hh and c > x.e50[i] > x.e200[i] and c - last >= a * 0.2:
            return 1
        if c < ll and c < x.e50[i] < x.e200[i] and last - c >= a * 0.2:
            return -1
        return 0

    # QC #571 blocks a new entry when self.time.day equals the day-of-month of its LAST entry
    # (not the same date: an entry on the 5th also blocks the 5th of a later month if nothing traded since).
    max_entries_per_day = 99
    last_dom = -1

    def blocked(self, x: Ctx) -> bool:
        return x.t.day == self.last_dom

    def entered(self, x: Ctx):
        self.last_dom = x.t.day


# ----------------------------------------------------------------------------- sizing adapters
class FixedLeverage:
    """571 native: leverage = min(0.032 * price / (2.5 ATR), 1.35)."""
    def size(self, x: Ctx) -> float:
        return min(0.032 * x.c[x.i] / (max(x.atr[x.i], 1e-9) * 2.5), 1.35)


class MiniLots:
    """Fixed small lots per $1,000 of starting equity (vf1 style), not compounding.
    lots_per_1k * contract * price / 1000 = leverage at entry."""
    def __init__(self, lots_per_1k: float, contract: float):
        self.lots, self.contract = lots_per_1k, contract

    def size(self, x: Ctx) -> float:
        return self.lots * self.contract * x.c[x.i] / 1000.0


# ----------------------------------------------------------------------------- entry filter adapters
class NoFriday:
    def ok(self, x: Ctx, side: int) -> bool:
        return x.t.weekday() != 4


class Session:
    def __init__(self, h0: int, h1: int):
        self.h0, self.h1 = h0, h1

    def ok(self, x: Ctx, side: int) -> bool:
        return self.h0 <= x.t.hour <= self.h1


class LongOnly:
    def ok(self, x: Ctx, side: int) -> bool:
        return side > 0


class BurstConfirm:
    """Vendor-G1 style: the entry bar must move at least k ATR in the trade direction (open->close)."""
    def __init__(self, k: float):
        self.k = k

    def ok(self, x: Ctx, side: int) -> bool:
        return (x.c[x.i] - x.o[x.i]) * side >= self.k * x.atr[x.i]


class Pause:
    """Vendor-G1 style: the broken extreme had not been touched for at least n bars before the break."""
    def __init__(self, n: int):
        self.n = n

    def ok(self, x: Ctx, side: int) -> bool:
        i = x.i
        if i < 100:
            return False
        win = x.h[i - 100:i] if side > 0 else x.l[i - 100:i]
        k = int(np.argmax(win)) if side > 0 else int(np.argmin(win))
        return (100 - k) >= self.n


class TrendStrength:
    """Stay out of flat gold: price at least m ATR(daily-ish) above (below) the daily EMA200 and EMA50 rising (falling)."""
    def __init__(self, min_gap_pct: float):
        self.gap = min_gap_pct

    def ok(self, x: Ctx, side: int) -> bool:
        i = x.i
        gap = (x.c[i] - x.e200[i]) / x.e200[i] * side
        slope = (x.e50[i] - x.e50[max(i - 24 * 5, 0)]) * side
        return gap >= self.gap and slope > 0


# ----------------------------------------------------------------------------- exit adapters
class Bracket571:
    """571 native management on bar closes: SL 2.5 ATR, TP 9.5 ATR, BE+0.5 ATR at 2.2 ATR,
    1.5x add at 3.5 ATR (SL to +1.5 ATR), trail at the 48-bar extreme beyond 5 ATR."""
    allow_add = True

    def open(self, x: Ctx, side: int, size: float) -> Position:
        c, a = x.c[x.i], x.atr[x.i]
        return Position(side, c, x.t, size, c - side * a * 2.5, c + side * a * 9.5, [(c, size)],
                        dict(be=False, sc=False, tr=False))

    def manage(self, x: Ctx, p: Position) -> bool:
        i, c, a, s = x.i, x.c[x.i], max(x.atr[x.i], 1e-9), p.side
        gain = (c - p.entry) * s
        if not p.flags["be"] and gain >= a * 2.2:
            p.sl, p.flags["be"] = p.entry + s * a * 0.5, True
        if self.allow_add and not p.flags["sc"] and gain >= a * 3.5:
            p.units.append((c, p.size * 0.5))
            p.sl, p.flags["sc"] = p.entry + s * a * 1.5, True
        if not p.flags["tr"] and gain >= a * 5.0:
            p.flags["tr"] = True
        if p.flags["tr"] and i >= 49:
            ext = x.l[i - 48:i].min() if s > 0 else x.h[i - 48:i].max()
            p.sl = max(p.sl, ext) if s > 0 else min(p.sl, ext)
        return (c <= p.sl or c >= p.tp) if s > 0 else (c >= p.sl or c <= p.tp)


class VendorTrail:
    """Vendor-G1 style management, scaled to ATR: fixed stop, early move to break-even, then a trail
    that follows the best close; no fixed target, no add-on, max hold in bars."""
    def __init__(self, sl_atr=2.5, be_at=1.0, be_lock=0.1, trail_from=2.0, trail_dist=1.5, max_bars=48):
        self.sl, self.be_at, self.lock, self.tf, self.td, self.mb = sl_atr, be_at, be_lock, trail_from, trail_dist, max_bars

    def open(self, x: Ctx, side: int, size: float) -> Position:
        c, a = x.c[x.i], x.atr[x.i]
        return Position(side, c, x.t, size, c - side * a * self.sl, float("inf") * side, [(c, size)],
                        dict(be=False, peak=0.0, a0=a, n=0))

    def manage(self, x: Ctx, p: Position) -> bool:
        c, s, a0 = x.c[x.i], p.side, p.flags["a0"]
        p.flags["n"] += 1
        gain = (c - p.entry) * s
        p.flags["peak"] = max(p.flags["peak"], gain)
        if not p.flags["be"] and p.flags["peak"] >= a0 * self.be_at:
            p.sl, p.flags["be"] = p.entry + s * a0 * self.lock, True
        if p.flags["peak"] >= a0 * self.tf:
            trail = p.entry + s * (p.flags["peak"] - a0 * self.td)
            p.sl = max(p.sl, trail) if s > 0 else min(p.sl, trail)
        hit = (c <= p.sl) if s > 0 else (c >= p.sl)
        return hit or p.flags["n"] >= self.mb


class NoAdd(Bracket571):
    """571 bracket without the 1.5x pyramid add."""
    allow_add = False


class SameDayClose:
    """Wraps an exit: also close at or after `hour` NY, or on a new NY day.
    keep_if_be=True: positions past their break-even trigger may stay overnight (runners only)."""
    def __init__(self, inner, hour: int = 16, keep_if_be: bool = False):
        self.inner, self.hour, self.keep = inner, hour, keep_if_be

    def open(self, x, side, size):
        return self.inner.open(x, side, size)

    def manage(self, x: Ctx, p: Position) -> bool:
        if self.inner.manage(x, p):
            return True
        late = x.t.hour >= self.hour or x.t.normalize() != p.t0.normalize()
        if late and not (self.keep and p.flags.get("be")):
            return True
        return False


# ----------------------------------------------------------------------------- engine
@dataclass
class Costs:
    spread: float = 0.0              # full spread, price units
    comm_frac: float = 0.0           # commission per side as a fraction of notional
    swap_long: float = 0.0           # price units per base unit per night (negative = cost)
    swap_short: float = 0.0


def run(bars: pd.DataFrame, daily: pd.Series, core, sizing, filters: list, exit_model,
        costs: Costs, start=None, end=None):
    h = bars
    pc = h["c"].shift(1)
    atr = pd.concat([h["h"] - h["l"], (h["h"] - pc).abs(), (h["l"] - pc).abs()], axis=1).max(axis=1).rolling(14).mean()
    e200 = daily.ewm(span=200, adjust=False).mean().reindex(h.index, method="ffill")
    e50 = daily.ewm(span=50, adjust=False).mean().reindex(h.index, method="ffill")
    first_ok = daily.index[min(200, len(daily) - 1)]
    # QC #571 returns before updating its windows on the 17:00 bar, but its ATR indicator still
    # sees that bar: compute ATR/EMAs on all bars, then drop the 17:00 bars from what the strategy sees.
    keep = h.index.hour != 17
    h, atr, e50, e200 = h[keep], atr[keep], e50[keep], e200[keep]
    x = Ctx(0, h.index[0], h["o"].values, h["h"].values, h["l"].values, h["c"].values,
            atr.values, e50.values, e200.values)
    equity, eq, trades, pos = 1.0, [], [], None
    day, n_today = None, 0
    for i, t in enumerate(h.index):
        x.i, x.t = i, t
        if t.hour == 17 or t < first_ok or (start is not None and t < start) or (end is not None and t > end):
            eq.append((t, equity))
            continue
        if t.normalize() != day:
            day, n_today = t.normalize(), 0
        if pos is not None:
            if exit_model.manage(x, pos):
                c = x.c[i]
                gross = net = 0.0
                nights = max((t.normalize() - pos.t0.normalize()).days, 0)
                for px, lev in pos.units:
                    r = lev * (c - px) / px * pos.side
                    fee = lev * (costs.spread / px + 2 * costs.comm_frac)
                    swap = lev * nights * (costs.swap_long if pos.side > 0 else costs.swap_short) / px
                    gross += r
                    net += r - fee + swap
                equity *= 1 + net
                trades.append(dict(entry=pos.t0, exit=t, side=pos.side, gross=gross, net=net,
                                   hours=(t - pos.t0).total_seconds() / 3600))
                pos = None
            eq.append((t, equity))
            continue
        if n_today >= core.max_entries_per_day:
            eq.append((t, equity))
            continue
        if getattr(core, "blocked", None) and core.blocked(x):
            eq.append((t, equity))
            continue
        side = core.signal(x)
        if side and all(f.ok(x, side) for f in filters):
            pos = exit_model.open(x, side, sizing.size(x))
            n_today += 1
            if getattr(core, "entered", None):
                core.entered(x)
        eq.append((t, equity))
    return pd.DataFrame(trades), pd.Series(dict(eq))


def report(tr: pd.DataFrame, eq: pd.Series, label: str, target_dd: float = 0.03) -> dict:
    if tr.empty:
        return dict(label=label, trades=0)
    eq = eq[~eq.index.duplicated()]
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    dd = (1 - eq / eq.cummax()).max()
    ye = eq.resample("YE").last()
    yearly = (ye / ye.shift(1).fillna(1.0) - 1)
    scale = target_dd / dd if dd > 0 else 0
    return dict(label=label, trades=len(tr), per_month=round(len(tr) / (yrs * 12), 2),
                win=round((tr.net > 0).mean(), 2), hold_h=round(tr.hours.median(), 1),
                cagr=round(100 * cagr, 2), max_dd=round(100 * dd, 2),
                cagr_at_3dd=round(100 * cagr * scale, 2),
                worst_year_at_3dd=round(100 * yearly.min() * scale, 2),
                pos_years=f"{(yearly > 0).sum()}/{len(yearly)}",
                years={int(k.year): round(100 * v, 1) for k, v in yearly.items()})


def load_h1(path: str, point: float) -> pd.DataFrame:
    """MT5 H1 export (server time, bar open) -> mid bars stamped at NY bar end."""
    b = pd.read_csv(path)
    b["time"] = pd.to_datetime(b["time"], format="%Y.%m.%d %H:%M")
    b = b.drop_duplicates("time").set_index("time").sort_index()
    half = b["spread"] * point / 2
    h = pd.DataFrame({"o": b["open"] + half, "h": b["high"] + half, "l": b["low"] + half, "c": b["close"] + half})
    h.index = b.index - pd.Timedelta(hours=6)
    return h


def daily_from(h: pd.DataFrame) -> pd.Series:
    return h["c"].resample("1D", offset="17h", label="right", closed="right").last().dropna()


# ----------------------------------------------------------------------------- validation tools
class RandomCore:
    """Null model: enters on random bars inside the same session with the same long share,
    at a rate tuned to match a reference trade count. Used to check a core beats luck."""
    max_entries_per_day = 1

    def __init__(self, p_enter: float, long_share: float, h0: int = 7, h1: int = 13, seed: int = 0):
        self.p, self.ls, self.h0, self.h1 = p_enter, long_share, h0, h1
        self.rng = np.random.default_rng(seed)

    def signal(self, x: Ctx) -> int:
        if not (self.h0 <= x.t.hour <= self.h1) or x.i < 121:
            return 0
        if self.rng.random() >= self.p:
            return 0
        return 1 if self.rng.random() < self.ls else -1


def random_null(bars, daily, ref_trades: pd.DataFrame, sizing, exit_factory, costs, n_sims=200,
                start=None, end=None, h0=7, h1=13):
    """Distribution of net total return for random-entry strategies matching the reference
    trade count and long share. Returns (array of totals, p-value of the reference)."""
    sess = bars[(bars.index.hour >= h0) & (bars.index.hour <= h1)]
    if start is not None:
        sess = sess[sess.index >= start]
    if end is not None:
        sess = sess[sess.index <= end]
    p = len(ref_trades) / max(len(sess), 1) * 1.6            # extra rate: open positions block entries
    ls = (ref_trades["side"] > 0).mean()
    ref_total = (1 + ref_trades["net"]).prod() - 1
    totals = []
    for k in range(n_sims):
        tr, _ = run(bars, daily, RandomCore(p, ls, h0, h1, seed=k), sizing, [], exit_factory(), costs, start, end)
        totals.append((1 + tr["net"]).prod() - 1 if len(tr) else 0.0)
    totals = np.array(totals)
    return totals, float((totals >= ref_total).mean())


def walk_forward(evaluate, configs: dict, years: list, min_train: int = 3):
    """Expanding-window walk-forward. evaluate(cfg, y0, y1) -> {year: return} for years y0..y1.
    For each test year, picks the config with the best summed return on all previous years
    (at least min_train of them), then records that config's return in the test year only.
    Returns a DataFrame: test_year, chosen config, out-of-sample return."""
    cache = {name: evaluate(cfg, years[0], years[-1]) for name, cfg in configs.items()}
    rows = []
    for k in range(min_train, len(years)):
        train, test = years[:k], years[k]
        score = {n: sum(r.get(y, 0.0) for y in train) for n, r in cache.items()}
        best = max(score, key=score.get)
        rows.append(dict(test_year=test, chosen=best, train_score=round(score[best], 2),
                         oos_return=round(cache[best].get(test, 0.0), 2)))
    return pd.DataFrame(rows)
