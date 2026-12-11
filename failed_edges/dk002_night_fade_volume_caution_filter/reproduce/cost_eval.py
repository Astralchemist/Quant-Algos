"""Score the pre-registered cost variants (PREREGISTERED_cost_variants.md).

usage: SPREAD_MULT=1 python3 cost_eval.py <npz_dir> <ic_ticks_dir> <from> <to> [label]
       e.g. cost_eval.py npz_full ~/vendor-F1-research 2006-01-01 2010-12-31 holdout
"""
from __future__ import annotations

import itertools
import sys

import numpy as np
import pandas as pd

import sim_candles as S

PAIRS = ["GBPCAD", "EURAUD", "USDCAD"]
LB, MIN_MOVE, TP, SL = 60, 3.0, 4.0, 45.0
EXITS = {"X4": (1, 4, 0), "XR": (0, 23, 58)}        # (days after the night, hour, minute)
ENTRIES = {"M": None, "L2": 0.2, "L5": 0.5}
COMMISSIONS = {"C7": 7.0, "C5": 5.0, "C3.5": 3.5}
LIMIT_LIFE = 15                                     # minutes


def trades(sym, t, mid, spr, spec, exit_key, limit, start, end):
    pip = spec["pip"]
    tv = t.values
    mod = (t.hour * 60 + t.minute).values
    o, h, l, c = mid["o"], mid["h"], mid["l"], mid["c"]
    default = np.median(list(spr.values()))
    half = lambda i: spr.get(int(mod[i]), default) / 2
    dd, hh, mm = EXITS[exit_key]
    out, offered = [], 0
    for k in np.flatnonzero((mod == 23 * 60) & (t.dayofweek <= 3)):
        night = pd.Timestamp(tv[k]).normalize()
        if not (start <= night <= end):
            continue
        j = int(np.searchsorted(tv, tv[k] - np.timedelta64(LB, "m")))
        if j >= k or tv[k] - tv[j] > np.timedelta64(LB + 5, "m"):
            continue
        move = (c[k - 1] - c[j]) / pip
        if abs(move) < MIN_MOVE:
            continue
        side = -1 if move > 0 else 1
        offered += 1
        stop_t = np.datetime64(night + pd.Timedelta(days=dd, hours=hh, minutes=mm))
        e_end = int(np.searchsorted(tv, stop_t))
        if e_end <= k:
            continue
        if limit is None:
            f, entry = k, o[k] + side * half(k)
        else:
            px = o[k] + side * half(k) - side * limit * pip
            f = None
            for i in range(k, min(k + LIMIT_LIFE, e_end)):
                if (side > 0 and l[i] + half(i) <= px) or (side < 0 and h[i] - half(i) >= px):
                    f = i
                    break
            if f is None:
                continue
            entry = px
        seg = np.arange(f, e_end)
        hs = np.array([half(i) for i in seg])
        if side > 0:
            fav, adv = (h[seg] - hs - entry) / pip, (entry - (l[seg] - hs)) / pip
        else:
            fav, adv = (entry - (l[seg] + hs)) / pip, ((h[seg] + hs) - entry) / pip
        a = np.flatnonzero(adv >= SL)
        b = np.flatnonzero(fav >= TP)
        a = a[0] if len(a) else 1 << 30
        b = b[0] if len(b) else 1 << 30
        if a == b == 1 << 30:
            last = e_end - 1
            res, xi = (c[last] - side * half(last) - entry) * side / pip, last
        else:
            res, xi = (-SL, f + a) if a <= b else (TP, f + b)
        held = tv[xi] >= np.datetime64(night + pd.Timedelta(days=1))
        swap = 0.0
        if held:
            pts = spec["swap_long"] if side > 0 else spec["swap_short"]
            swap = pts * spec["usd_point_lot"] * (3 if night.dayofweek == 2 else 1)
        out.append((night, res, swap))
    return pd.DataFrame(out, columns=["night", "pips", "swap_usd"]), offered


def main():
    npz, start, end = sys.argv[1], pd.Timestamp(sys.argv[3]), pd.Timestamp(sys.argv[4])
    label = sys.argv[5] if len(sys.argv) > 5 else ""
    sp = S.specs()
    data = {s: (S.load(s), S.ic_spread_profile(s), sp.loc[s]) for s in PAIRS}
    print(f"== cost variants {label} {start.date()}..{end.date()}  spread x{S.SPREAD_MULT}")
    print(f"{'variant':12s} {'trades':>6s} {'/month':>6s} {'fill':>5s} {'pips/tr':>7s} {'net pips':>8s} "
          f"{'+years':>7s} {'worst yr%':>9s} {'breakeven $':>11s}  per-year net pips")
    for (xk, ek) in itertools.product(EXITS, ENTRIES):
        parts, offered = [], 0
        for s, ((t, mid), spr, spec) in data.items():
            tr, off = trades(s, t, mid, spr, spec, xk, ENTRIES[ek], start, end)
            tr["pip_usd"] = spec["usd_pip_lot"]
            tr["sym"] = s
            parts.append(tr)
            offered += off
        tr = pd.concat(parts)
        if tr.empty:
            continue
        # [failed-edges] trade dump (added; no logic change)
        import os as _os
        _os.makedirs("trades_cost_eval", exist_ok=True)
        tr.to_csv(f"trades_cost_eval/{label}_{xk}-{ek}.csv", index=False)
        months = max(tr["night"].dt.to_period("M").nunique(), 1)
        gross_usd = (tr["pips"] * tr["pip_usd"] + tr["swap_usd"]).sum()
        breakeven = gross_usd / len(tr)                       # commission per lot that zeroes the net
        for ck, comm in COMMISSIONS.items():
            net_pips = tr["pips"] + (tr["swap_usd"] - comm) / tr["pip_usd"]
            yearly = net_pips.groupby(tr["night"].dt.year).sum()
            nightly = net_pips.groupby(tr["night"]).sum().sort_index()
            eq = nightly.cumsum()
            dd = max((eq.cummax().clip(lower=0) - eq).max(), 1e-9)
            worst_pct = (yearly * 3.0 / dd).min()
            print(f"{xk + '-' + ek + '-' + ck:12s} {len(tr):6d} {len(tr) / months:6.1f} {len(tr) / max(offered, 1):5.0%} "
                  f"{net_pips.mean():7.2f} {net_pips.sum():8.0f} {(yearly > 0).sum():>3d}/{len(yearly):<3d} "
                  f"{worst_pct:9.2f} {breakeven:11.2f}  { {int(y): round(v) for y, v in yearly.items()} }")


if __name__ == "__main__":
    main()
