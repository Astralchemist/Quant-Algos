"""Generic weekly ATR-z mean-reversion simulator for the failed-edges reruns (fork B).

Same bar conventions as algo-scan code/scan.py simulate_z (signal on bar k-1 close, entry at bar k open,
cost = half (spread + commission + 2*slip) pips on entry and on exit, gap check at open, swap per night
x3 on Wednesday, MT5 sign = credit positive) but with variants and a per-trade cost decomposition:

  direction   +1 fade (original), -1 follow
  entry_mode  0 market at next open (original), 1 limit at c[k-1] -/+ ent_atr*ATR (better price),
              2 stop at c[k-1] +/- ent_atr*ATR (confirmation); limit/stop orders live `ent_wait` bars
  exits       z exit (exit_z, use_z), fixed TP in R (tp_r), trailing (trail_r, R behind the best price),
              breakeven (be_r: stop to entry when +be_r R seen), partial (part_r: close half at +part_r R),
              time stop (hold bars)
Output per trade: entry/exit index, side, net R, gross R (same path, zero cost), cost parts in R
(spread, commission, slippage, swap as positive cost), MAE/MFE in R (bar highs/lows, from entry to exit).
Validated against scan.simulate_z on the base config (see validate_vs_original in run_wmr.py).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import scan  # patched copy: never appends sealed data/h1f_* bars

ALGO = Path("~/Development/algo-scan")
PAIRS3 = ["GBPCAD", "EURCAD", "AUDCAD"]
PAIRS16 = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "NZDUSD", "EURGBP", "EURJPY",
           "GBPJPY", "AUDJPY", "EURCHF", "AUDNZD", "GBPAUD", "NZDCAD", "EURNZD", "GBPCHF"]
PAIRS_DATA = ["GBPCAD", "EURCAD", "AUDCAD", "USDCAD", "EURAUD"]


def load_pair(sym, rolls_L=(168,)):
    """Load H1 bars 2006/2007-2025 (data/ for the 5 CAD/AUD pairs, holdout_mp/ for the 16)."""
    scan.DATA = ALGO / ("data" if sym in PAIRS_DATA else "holdout_mp")
    d = scan.load(sym)
    d["sym"] = sym
    d["hour"] = (d["minute"] // 60).astype(np.int64)
    d["zc"] = {}
    for L in rolls_L:
        add_L(d, L)
    return d


def add_L(d, L):
    """Rolling SMA/STD of close over L bars ending at k-1 (as scan.prep_rolls), and z on closes."""
    if L in d["zc"]:
        return
    c = pd.Series(d["c"])
    mu = c.rolling(L).mean().shift(1).values
    sd = c.rolling(L).std().shift(1).values
    z = (d["c"] - mu) / np.maximum(sd, 1e-12)
    d["zc"][L] = z


@njit(cache=True)
def gsim(cand, sig, z, o, h, l, c, spread, comm, slip, swap_l, swap_s, dow, day, atr, pip,
         dirs, entry_mode, ent_atr, ent_wait, sl_mult, exit_z, use_z, hold, tp_r, trail_r, be_r, part_r):
    n = len(o)
    ne = len(cand)
    EI = np.empty(ne, np.int64); XI = np.empty(ne, np.int64); SD = np.empty(ne, np.int64)
    NET = np.empty(ne); GR = np.empty(ne); CSP = np.empty(ne); CCM = np.empty(ne); CSL = np.empty(ne)
    CSW = np.empty(ne); MAE = np.empty(ne); MFE = np.empty(ne); SIGI = np.empty(ne, np.int64)
    m = 0; last = -1
    for q in range(ne):
        k0 = cand[q]
        if k0 <= last or k0 < 1 or k0 >= n - 1:
            continue
        sg = sig[q]                      # fade side (+1 long when z low)
        side = sg * dirs[q]
        a = atr[k0]
        # ---- entry
        k = -1; fill = 0.0
        if entry_mode == 0:
            k = k0; fill = o[k0]
        else:
            ref = c[k0 - 1]
            if entry_mode == 1:
                lvl = ref - side * ent_atr * a
            else:
                lvl = ref + side * ent_atr * a
            for j in range(k0, min(k0 + ent_wait, n - 1)):
                if entry_mode == 1:
                    if side > 0:
                        if o[j] <= lvl:
                            k = j; fill = o[j]; break
                        if l[j] <= lvl:
                            k = j; fill = lvl; break
                    else:
                        if o[j] >= lvl:
                            k = j; fill = o[j]; break
                        if h[j] >= lvl:
                            k = j; fill = lvl; break
                else:
                    if side > 0:
                        if o[j] >= lvl:
                            k = j; fill = o[j]; break
                        if h[j] >= lvl:
                            k = j; fill = lvl; break
                    else:
                        if o[j] <= lvl:
                            k = j; fill = o[j]; break
                        if l[j] <= lvl:
                            k = j; fill = lvl; break
            if k < 0:
                continue
        risk = sl_mult * a
        hin = (spread[k] + comm + 2 * slip) * pip / 2.0
        entry = fill + side * hin
        sl = entry - side * risk
        end = min(k + hold, n - 1)
        rem = 1.0; pnl = 0.0; xcost = 0.0; xspread = 0.0
        fav = 0.0; adv = 0.0; part_done = False; be_on = False
        j = k; done = False
        while j <= end:
            hx = (spread[j] + comm + 2 * slip) * pip / 2.0
            if j > k:
                if (side > 0 and o[j] <= sl) or (side < 0 and o[j] >= sl):
                    pnl += rem * ((o[j] - entry) * side - hx)
                    xcost += rem * hx; xspread += rem * spread[j]
                    rem = 0.0; done = True; break
            if side > 0:
                f = (h[j] - entry) / risk; ad = (l[j] - entry) / risk
            else:
                f = (entry - l[j]) / risk; ad = (entry - h[j]) / risk
            # stop first (conservative within the bar)
            if (side > 0 and l[j] <= sl) or (side < 0 and h[j] >= sl):
                if ad < adv: adv = ad
                pnl += rem * ((sl - entry) * side - hx)
                xcost += rem * hx; xspread += rem * spread[j]
                rem = 0.0; done = True; break
            if f > fav: fav = f
            if ad < adv: adv = ad
            if part_r > 0 and not part_done and f >= part_r:
                pnl += 0.5 * (part_r * risk - hx)
                xcost += 0.5 * hx; xspread += 0.5 * spread[j]
                rem = 0.5; part_done = True
            if tp_r > 0 and f >= tp_r:
                pnl += rem * (tp_r * risk - hx)
                xcost += rem * hx; xspread += rem * spread[j]
                rem = 0.0; done = True; break
            if be_r > 0 and not be_on and f >= be_r:
                be_on = True
                if (side > 0 and entry > sl) or (side < 0 and entry < sl):
                    sl = entry
            if trail_r > 0 and f > trail_r:
                ns = entry + side * (f - trail_r) * risk
                if (side > 0 and ns > sl) or (side < 0 and ns < sl):
                    sl = ns
            if use_z and j > k:
                if (sg > 0 and z[j] >= exit_z) or (sg < 0 and z[j] <= -exit_z):
                    pnl += rem * ((c[j] - entry) * side - hx)
                    xcost += rem * hx; xspread += rem * spread[j]
                    rem = 0.0; done = True; break
            j += 1
        if not done:
            j = end
            hx = (spread[j] + comm + 2 * slip) * pip / 2.0
            pnl += rem * ((c[j] - entry) * side - hx)
            xcost += rem * hx; xspread += rem * spread[j]
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 1 + (2 if dow[w] == 2 else 0)
        sw = (swap_l if side > 0 else swap_s) * nights * pip      # credit positive (price units)
        EI[m] = k; XI[m] = j; SD[m] = side; SIGI[m] = k0
        NET[m] = (pnl + sw) / risk
        CSP[m] = ((spread[k] / 2.0) * pip + xspread * pip / 2.0) / risk
        CCM[m] = (comm * pip) / risk          # half at entry + half at exit (weighted, sums to 1x)
        CSL[m] = (2 * slip * pip) / risk
        CSW[m] = -sw / risk
        GR[m] = NET[m] + CSP[m] + CCM[m] + CSL[m] + CSW[m]
        MAE[m] = adv; MFE[m] = fav
        last = j; m += 1
    return (EI[:m], XI[:m], SD[:m], NET[:m], GR[:m], CSP[:m], CCM[:m], CSL[:m], CSW[:m], MAE[:m], MFE[:m], SIGI[:m])


DEFAULT = dict(L=168, zth=2.5, exit_z=0.1, use_z=1, sl=3.5, hold=36, direction=1, entry_mode=0,
               ent_atr=0.0, ent_wait=1, tp_r=0.0, trail_r=0.0, be_r=0.0, part_r=0.0,
               cost_mult=1.0, slip=0.15, swap_mult=1.0, session=None, atrp_lo=0.0, atrp_hi=1.0,
               spread_key="spread", start="2006-01-01", end="2026-01-01")


def candidates(d, p):
    """Bars k (on the hour) where |z(k-1)| >= zth, with fade side; optional session and ATR/price gate."""
    L = p["L"]
    add_L(d, L)
    z = d["zc"][L]
    n = d["n"]
    zs = np.r_[np.nan, z[:-1]]
    ok = (np.arange(n) >= max(L, 20)) & (d["minute"] % 60 == 0) & (np.abs(zs) >= p["zth"])
    atrp = np.r_[np.nan, (d["atr"] / d["c"])[:-1]]
    if p.get("atrp_lo", 0) > 0 or p.get("atrp_hi", 1) < 1:
        ok &= (atrp >= p["atrp_lo"]) & (atrp < p["atrp_hi"])
    if p.get("zmax"):
        ok &= np.abs(zs) <= p["zmax"]
    if p.get("session") is not None:
        h0, h1 = p["session"]
        hr = d["hour"]
        ok &= ((hr >= h0) & (hr < h1)) if h0 < h1 else ((hr >= h0) | (hr < h1))
    idx = np.flatnonzero(np.nan_to_num(ok).astype(bool))
    side = (-np.sign(zs[idx])).astype(np.int64)
    return idx, side


def run(d, **kw):
    """Trades frame for one pair under parameter dict (DEFAULT updated by kw)."""
    p = dict(DEFAULT); p.update(kw)
    idx, sg = candidates(d, p)
    cm = p["cost_mult"]
    sl_, ss_ = d["swap_lv"], d["swap_sv"]
    if p["swap_mult"] != 1:
        sl_ = sl_ * p["swap_mult"] if sl_ < 0 else 0.0
        ss_ = ss_ * p["swap_mult"] if ss_ < 0 else 0.0
    if cm == 0:
        sl_ = ss_ = 0.0
    if p.get("random_dir_seed") is not None:
        rng = np.random.default_rng(p["random_dir_seed"] + sum(map(ord, d["sym"])))
        dirs = rng.choice(np.array([-1, 1], np.int64), size=len(idx))
    else:
        dirs = np.full(len(idx), int(p["direction"]), np.int64)
    if p.get("shift_bars"):
        # timing null: circularly shift the candidate bars by a fixed offset (signal decoupled from price)
        n = d["n"]; L = max(p["L"], 20)
        idx = np.sort((idx - L + p["shift_bars"]) % (n - 1 - L) + L)
    out = gsim(idx, sg, d["zc"][p["L"]], d["o"], d["h"], d["l"], d["c"], d[p["spread_key"]] * cm,
               d["commv"] * cm, p["slip"], sl_, ss_, d["dow"], d["date"], d["atr"], d["pipv"],
               dirs, p["entry_mode"], p["ent_atr"], p["ent_wait"], p["sl"], p["exit_z"], p["use_z"],
               p["hold"], p["tp_r"], p["trail_r"], p["be_r"], p["part_r"])
    EI, XI, SD, NET, GR, CSP, CCM, CSL, CSW, MAE, MFE, SIGI = out
    T = pd.DataFrame(dict(pair=d["sym"], entry_time=d["t"][EI], exit_time=d["t"][XI], side=SD,
                          r_net=NET, r_gross=GR, cost_spread_r=CSP, cost_comm_r=CCM, cost_slip_r=CSL,
                          cost_swap_r=CSW, mae_r=MAE, mfe_r=MFE, ei=EI, xi=XI,
                          atrp_entry=(d["atr"] / d["c"])[np.maximum(EI - 1, 0)]))
    T["entry_time"] = pd.to_datetime(T.entry_time); T["exit_time"] = pd.to_datetime(T.exit_time)
    T = T[(T.entry_time >= p["start"]) & (T.entry_time < p["end"])]
    return T


def book(D, pairs=None, **kw):
    pairs = pairs or list(D)
    T = pd.concat([run(D[s], **kw) for s in pairs], ignore_index=True)
    return T.sort_values("exit_time").reset_index(drop=True)


def monthly_R(T, start="2011-01", end="2025-12", col="r_net"):
    s = T.groupby(T.exit_time.dt.to_period("M"))[col].sum()
    return s.reindex(pd.period_range(start, end, freq="M"), fill_value=0.0)
