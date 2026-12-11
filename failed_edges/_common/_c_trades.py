"""Fork-C shared trade executor and trade-family helpers (numba)."""
import numpy as np, pandas as pd
from numba import njit
import sys
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa


@njit(cache=True)
def execute(o, h, l, c, atr, cost_px, swc_px, day, dow, E, SD, ST, flip, tgtR, hold, be, trail, minrisk, use_close_end):
    """Generic stop/target/time executor (same fill rules as the protocol scripts: gap through stop fills at the open,
    intrabar stop before target).  flip: 0 keep side, +-1 force side (mirrored stop).  be: move stop to entry once
    MFE >= be R (0 = off), applied from the next bar.  trail: trailing stop at best - trail R (0 = off).
    Returns arrays: k(entry bar), q(exit bar), side, gross R, cost R, swap R, MAE R, MFE R."""
    n = len(c); m = 0; busy = -1
    K = np.empty(len(E), np.int64); Q = np.empty(len(E), np.int64); S = np.empty(len(E), np.int64)
    G = np.empty(len(E)); C = np.empty(len(E)); W = np.empty(len(E)); MAE = np.empty(len(E)); MFE = np.empty(len(E))
    for e in range(len(E)):
        k = E[e]
        if k <= busy or k >= n - 1:
            continue
        side = SD[e]; entry = o[k]; stop = ST[e]
        risk = (entry - stop) * side
        if risk < minrisk * atr[k]:
            continue
        if flip[e] != 0:
            side = flip[e]; stop = entry - side * risk
        tgt = entry + side * tgtR * risk
        end = min(k + hold, n - 1)
        j = k; px = 0.0; done = False; best = 0.0; worst = 0.0; cur_stop = stop
        while j <= end:
            if j > k and ((side > 0 and o[j] <= cur_stop) or (side < 0 and o[j] >= cur_stop)):
                px = o[j]; done = True; break
            if (side > 0 and l[j] <= cur_stop) or (side < 0 and h[j] >= cur_stop):
                px = cur_stop; done = True
                adv = ((l[j] if side > 0 else h[j]) - entry) * side / risk
                if adv < worst: worst = adv
                break
            fav = ((h[j] if side > 0 else l[j]) - entry) * side / risk
            adv = ((l[j] if side > 0 else h[j]) - entry) * side / risk
            if adv < worst: worst = adv
            if tgtR > 0 and fav >= tgtR:
                px = tgt; done = True; best = max(best, tgtR); break
            if fav > best: best = fav
            if be > 0 and best >= be:
                ns = entry
                if (side > 0 and ns > cur_stop) or (side < 0 and ns < cur_stop): cur_stop = ns
            if trail > 0:
                ns = entry + side * (best - trail) * risk
                if (side > 0 and ns > cur_stop) or (side < 0 and ns < cur_stop): cur_stop = ns
            j += 1
        if not done:
            j = end; px = c[j]
        nights = 0
        for w in range(k, j):
            if day[w + 1] != day[w]:
                nights += 3 if dow[w] == 2 else 1
        K[m] = k; Q[m] = j; S[m] = side
        G[m] = (px - entry) * side / risk; C[m] = cost_px[k] / risk; W[m] = nights * swc_px / risk
        MAE[m] = min(worst, G[m]); MFE[m] = max(best, G[m]); m += 1
        busy = j
    return K[:m], Q[:m], S[:m], G[:m], C[:m], W[:m], MAE[:m], MFE[:m]


def monthly_R(exit_t, r, start="2007-01", end="2025-12"):
    return B.monthly_from_trades(exit_t, r, start, end)


def trades_frame(t, sym, K, Q, S, G, C, W, MAE, MFE, spread_frac=None):
    """t: datetime64 bar times; spread_frac: share of cost that is spread (rest = commission)."""
    df = pd.DataFrame({"pair": sym, "entry_time": pd.DatetimeIndex(t[K]), "exit_time": pd.DatetimeIndex(t[Q]),
                       "side": S, "r_gross": G, "r_net": G - C - W, "cost_r": C, "cost_swap_r": W,
                       "mae_r": MAE, "mfe_r": MFE})
    if spread_frac is not None:
        df["cost_spread_r"] = C * spread_frac[K]
        df["cost_comm_r"] = C * (1 - spread_frac[K])
    return df


def vrow(vid, params, T, source):
    """One variants.csv row from a trade frame (net = r_net)."""
    r = T.r_net.to_numpy(); g = T.r_gross.to_numpy()
    mo = B.monthly_from_trades(T.exit_time, r, "2007-01", "2025-12") if len(T) else pd.Series(dtype=float)
    yrs = mo.groupby(mo.index.year).sum() if len(mo) else pd.Series(dtype=float)
    d = {"variant": vid, **params, "source": source, "n_trades": len(T),
         "expectancy_R": B.expectancy(r), "gross_expectancy_R": B.expectancy(g), "win_rate_pct": B.win_rate(r) * 100,
         "profit_factor": B.profit_factor(r), "sum_R": float(r.sum()),
         "sharpe_ann_monthly": B.sharpe(mo.to_numpy() * 0.01) if len(mo) else np.nan,
         "nw_t_monthly": B.newey_west_t(mo.to_numpy(), 3)[0] if len(mo) else np.nan,
         "max_dd_R": B.max_drawdown(np.cumsum(r)) if len(r) else np.nan,
         "pct_positive_years": B.pct_positive(yrs.to_numpy()) * 100 if len(yrs) else np.nan,
         "mean_R_2007_16": float(r[T.exit_time.dt.year <= 2016].mean()) if len(T) else np.nan,
         "mean_R_2017_25": float(r[T.exit_time.dt.year >= 2017].mean()) if len(T) else np.nan}
    return d, mo
