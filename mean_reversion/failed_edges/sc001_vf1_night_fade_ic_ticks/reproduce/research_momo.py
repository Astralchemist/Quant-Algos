"""Second hypothesis: Vendor-F1 fades the short-term move into the entry time.

The vendor's 2026 side is opposite to the prior-60-minute return in 88 % of
trades (vs 59 % agreement for the prior-range rule). This grid tests
"at HH:MM, fade the last N minutes if the move is at least X pips" on every
symbol with the same exits and costs as research.py.
"""
from __future__ import annotations

import itertools
import sys

import numpy as np
import pandas as pd

from research import COMMISSION_PIPS, DATA, FLAT, SL, SYMBOLS, TP, load, vendor_days


def simulate(df, pip, entry_mod, lookback, min_move, tp=TP, sl=SL):
    times = df.index.values
    hi_a, lo_a = df["high"].values, df["low"].values
    cl_a, spr_a = df["close"].values, df["spr"].values
    idx = np.flatnonzero((df["mod"].values == entry_mod) & (df.index.day_of_week <= 3))
    out = []
    for k in idx:
        if k - lookback - 1 < 0:
            continue
        # signal from completed bars only: close[k-1] vs close[k-1-lookback]
        move = (cl_a[k - 1] - cl_a[k - 1 - lookback]) / pip
        if abs(move) < max(min_move, 1e-9):
            continue
        side = -1 if move > 0 else 1
        entry = cl_a[k] + spr_a[k] if side > 0 else cl_a[k]
        tp_px = entry + side * tp * pip
        sl_px = entry - side * sl * pip
        d = pd.Timestamp(times[k]).normalize()
        end = int(np.searchsorted(times, np.datetime64(d + pd.Timedelta(days=1, minutes=FLAT))))
        if end <= k + 1:
            continue
        s = slice(k + 1, end)
        if side > 0:
            hit_sl, hit_tp = lo_a[s] <= sl_px, hi_a[s] >= tp_px
        else:
            hit_sl, hit_tp = hi_a[s] + spr_a[s] >= sl_px, lo_a[s] + spr_a[s] <= tp_px
        fs = hit_sl.argmax() if hit_sl.any() else 10**9
        ft = hit_tp.argmax() if hit_tp.any() else 10**9
        if fs == ft == 10**9:
            px = cl_a[end - 1] if side > 0 else cl_a[end - 1] + spr_a[end - 1]
            res = (px - entry) * side / pip
        else:
            res = -sl if fs <= ft else tp
        out.append((pd.Timestamp(times[k]), side, res - COMMISSION_PIPS, move))
    return pd.DataFrame(out, columns=["time", "side", "pips", "move"])


_DUMP = []  # [failed-edges]


def main():
    vend = vendor_days(DATA / "vendor_trades.csv")
    grid = list(itertools.product([22 * 60, 23 * 60], [15, 60, 120], [0, 3, 6, 10]))
    rows = []
    for sym in SYMBOLS:
        try:
            df, pip = load(sym)
        except FileNotFoundError:
            continue
        for entry_mod, lb, mm in grid:
            tr = simulate(df, pip, entry_mod, lb, mm)
            _DUMP.append(tr.assign(sym=sym, entry=entry_mod, lookback=lb, min_move=mm))  # [failed-edges] trade dump
            if tr.empty:
                continue
            t26 = tr[tr["time"] >= "2026-01-01"]
            r = dict(sym=sym, entry=f"{entry_mod // 60}:{entry_mod % 60:02d}", lookback=lb,
                     min_move=mm, trades=len(tr), win=(tr["pips"] > 0).mean(),
                     net_pips=tr["pips"].sum(),
                     pips_2025=tr[tr["time"] < "2026-01-01"]["pips"].sum(),
                     pips_2026=t26["pips"].sum(), trades_2026=len(t26),
                     worst=tr["pips"].min())
            if sym in ("EURAUD", "AUDCAD") and sym in vend.index.get_level_values(0):
                v = vend.loc[sym]
                ours = t26.assign(day=t26["time"].dt.normalize()).groupby("day")["side"].first()
                both = ours.index.intersection(v.index)
                r.update(recall=len(both) / len(v), precision=len(both) / max(len(ours), 1),
                         side_match=(ours.loc[both] == v.loc[both]).mean() if len(both) else np.nan)
            rows.append(r)
        print(f"done {sym}", file=sys.stderr)
    pd.DataFrame(rows).to_csv("momo_results.csv", index=False)
    pd.concat(_DUMP).to_csv("trades_momo.csv.gz", index=False)  # [failed-edges]
    print("saved momo_results.csv", len(rows))


if __name__ == "__main__":
    main()
