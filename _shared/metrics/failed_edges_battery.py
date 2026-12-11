"""Uniform metric battery for the failed-edges repo.

Pure numpy / pandas / scipy (statsmodels is NOT required; Newey-West is implemented here).

Conventions
-----------
* R      : profit or loss of one trade divided by its initial risk (1R = loss at the stop).
* r_pct  : return of one trade on account equity = R * risk_pct (the edge's stated risk per trade).
* A *trades* frame needs at least ``exit_time`` (datetime64) and ``r_net`` (R).  Optional columns:
  ``entry_time``, ``r_gross``, ``cost_spread_r``, ``cost_comm_r``, ``cost_swap_r``, ``cost_slip_r``
  (all costs positive numbers in R that were SUBTRACTED from gross), ``mae_r``, ``mfe_r``
  (MAE as a negative or zero R, MFE positive or zero R), ``pair``, ``side``.
* A *periods* series (monthly R or monthly % return, indexed by month-end timestamps) can be used when
  only period-level returns exist; trade-level metrics are then reported as None.
* Sharpe ratios are computed from MONTHLY returns and annualised by sqrt(12) unless stated otherwise.
* Every function has a one-line docstring with a reference.
"""
from __future__ import annotations

import math
from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats

EULER_GAMMA = 0.5772156649015329


# ----------------------------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------------------------
def _arr(x):
    """Return x as a 1-D float numpy array with NaNs removed (helper, no reference)."""
    a = np.asarray(x, dtype=float).ravel()
    return a[np.isfinite(a)]


def _f(x):
    """Convert numpy scalars / NaN / inf to JSON-safe python floats or None (helper)."""
    if x is None:
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return x
    return v if math.isfinite(v) else None


# ----------------------------------------------------------------------------------------------
# trade statistics
# ----------------------------------------------------------------------------------------------
def win_rate(r):
    """Fraction of trades with R > 0 (Tharp 2007, *Trade Your Way to Financial Freedom*, ch. 7)."""
    r = _arr(r)
    return float(np.mean(r > 0)) if r.size else np.nan


def avg_win(r):
    """Mean R of winning trades (Tharp 2007, ch. 7)."""
    r = _arr(r)
    w = r[r > 0]
    return float(w.mean()) if w.size else np.nan


def avg_loss(r):
    """Mean R of losing trades, a negative number (Tharp 2007, ch. 7)."""
    r = _arr(r)
    l = r[r < 0]
    return float(l.mean()) if l.size else np.nan


def payoff_ratio(r):
    """Average win divided by |average loss| (Vince 1990, *Portfolio Management Formulas*, ch. 1)."""
    aw, al = avg_win(r), avg_loss(r)
    return float(aw / abs(al)) if np.isfinite(aw) and np.isfinite(al) and al != 0 else np.nan


def expectancy(r):
    """Mean R per trade = win% x avg win + loss% x avg loss (Tharp 2007, ch. 7)."""
    r = _arr(r)
    return float(r.mean()) if r.size else np.nan


def profit_factor(r):
    """Gross profit / |gross loss| (Schwager 1995, *The New Market Wizards* glossary; Pardo 2008 ch. 9)."""
    r = _arr(r)
    gp, gl = r[r > 0].sum(), -r[r < 0].sum()
    return float(gp / gl) if gl > 0 else (np.inf if gp > 0 else np.nan)


def exposure_pct(entry, exit_, start=None, end=None):
    """Share of calendar time with >= 1 open position: union of [entry, exit] / span (Pardo 2008, ch. 9)."""
    e = pd.to_datetime(pd.Series(entry)).values.astype("datetime64[s]").astype(np.int64)
    x = pd.to_datetime(pd.Series(exit_)).values.astype("datetime64[s]").astype(np.int64)
    if e.size == 0:
        return np.nan
    o = np.argsort(e)
    e, x = e[o], np.maximum(x[o], e[o])
    covered, cur_s, cur_e = 0, e[0], x[0]
    for s, t in zip(e[1:], x[1:]):
        if s > cur_e:
            covered += cur_e - cur_s
            cur_s, cur_e = s, t
        else:
            cur_e = max(cur_e, t)
    covered += cur_e - cur_s
    t0 = pd.Timestamp(start).value // 10**9 if start is not None else e.min()
    t1 = pd.Timestamp(end).value // 10**9 if end is not None else x.max()
    span = t1 - t0
    return float(covered / span) if span > 0 else np.nan


def avg_holding_hours(entry, exit_):
    """Mean of (exit - entry) in hours (definition)."""
    d = (pd.to_datetime(pd.Series(exit_)) - pd.to_datetime(pd.Series(entry))).dt.total_seconds() / 3600.0
    return float(d.mean()) if len(d) else np.nan


def turnover_per_year(exit_times):
    """Round-turn trades per year = n / years spanned (Grinold & Kahn 2000, ch. 16, trade-count form)."""
    t = pd.to_datetime(pd.Series(exit_times))
    if len(t) < 2:
        return np.nan
    yrs = (t.max() - t.min()).total_seconds() / (365.25 * 86400)
    return float(len(t) / yrs) if yrs > 0 else np.nan


# ----------------------------------------------------------------------------------------------
# return-series statistics
# ----------------------------------------------------------------------------------------------
def total_return_compounded(r_pct):
    """prod(1 + r) - 1 of fractional returns (Bacon 2008, *Practical Portfolio Performance*, ch. 2)."""
    r = _arr(r_pct)
    return float(np.prod(1.0 + r) - 1.0) if r.size else np.nan


def cagr(r_pct, years):
    """(1 + total return)^(1/years) - 1 (Bacon 2008, ch. 2)."""
    r = _arr(r_pct)
    if r.size == 0 or years <= 0:
        return np.nan
    if np.any(r <= -1):
        return -1.0
    return float(np.expm1(np.sum(np.log1p(r)) / years))  # log form: no overflow on huge totals


def ann_vol(x, periods_per_year):
    """Sample std (ddof=1) x sqrt(periods per year) (Bacon 2008, ch. 4)."""
    x = _arr(x)
    return float(x.std(ddof=1) * math.sqrt(periods_per_year)) if x.size > 1 else np.nan


def sharpe(x, periods_per_year=12):
    """Annualised Sharpe = mean/std(ddof=1) x sqrt(ppy), zero risk-free (Sharpe 1994, JPM 21(1); Lo 2002, FAJ 58(4))."""
    x = _arr(x)
    if x.size < 2 or x.std(ddof=1) == 0:
        return np.nan
    return float(x.mean() / x.std(ddof=1) * math.sqrt(periods_per_year))


def sortino(x, periods_per_year=12, mar=0.0):
    """Annualised Sortino = (mean - MAR) / downside deviation (Sortino & Price 1994, J. Investing 3(3))."""
    x = _arr(x)
    if x.size < 2:
        return np.nan
    dd = np.sqrt(np.mean(np.minimum(x - mar, 0.0) ** 2))
    return float((x.mean() - mar) / dd * math.sqrt(periods_per_year)) if dd > 0 else np.nan


def omega(x, threshold=0.0):
    """Omega(L) = sum(max(x-L,0)) / sum(max(L-x,0)) (Keating & Shadwick 2002, J. Perf. Meas. 6(3))."""
    x = _arr(x)
    up, dn = np.maximum(x - threshold, 0).sum(), np.maximum(threshold - x, 0).sum()
    return float(up / dn) if dn > 0 else (np.inf if up > 0 else np.nan)


def drawdown_series(cum):
    """Drawdown = cumulative value minus its running peak, peak includes the 0 start (Magdon-Ismail & Atiya 2004, Risk 17(10))."""
    cum = np.asarray(cum, dtype=float)
    peak = np.maximum.accumulate(np.concatenate([[0.0], cum]))[1:]
    return cum - peak


def max_drawdown(cum):
    """Max drawdown depth = min(cum - running peak) of an additive equity curve (Magdon-Ismail & Atiya 2004)."""
    if len(cum) == 0:
        return np.nan
    return float(drawdown_series(cum).min())


def max_drawdown_pct(r_pct):
    """Max % drawdown of the compounded equity curve prod(1+r) (Bacon 2008, ch. 4)."""
    r = _arr(r_pct)
    if r.size == 0:
        return np.nan
    eq = np.concatenate([[1.0], np.cumprod(1 + r)])
    pk = np.maximum.accumulate(eq)
    return float((eq / pk - 1).min())


def drawdown_duration(cum, index=None):
    """Longest peak-to-recovery stretch (to last obs if unrecovered), in obs or days (Bacon 2008, ch. 4 'drawdown duration')."""
    dd = drawdown_series(cum)
    if dd.size == 0:
        return np.nan
    pos = (lambda i: i) if index is None else (lambda i: pd.Timestamp(index[max(i, 0)]))
    def span(a, b):
        if index is None:
            return float(b - a)
        return float((pos(b) - pos(a)).days)
    best, peak_i, under = 0.0, -1, False
    for i, v in enumerate(dd):
        if v < 0:
            under = True
        else:
            if under:
                best = max(best, span(peak_i, i))
                under = False
            peak_i = i
    if under:
        best = max(best, span(peak_i, len(dd) - 1))
    return float(best)


def ulcer_index(r_pct):
    """sqrt(mean(pct drawdown^2)) of the compounded equity curve, in % (Martin & McCann 1989, *The Investor's Guide to Fidelity Funds*)."""
    r = _arr(r_pct)
    if r.size == 0:
        return np.nan
    eq = np.cumprod(1 + r)
    pk = np.maximum.accumulate(np.maximum(eq, 1.0))
    ddp = (eq / pk - 1) * 100
    return float(np.sqrt(np.mean(ddp ** 2)))


def time_under_water(cum):
    """Fraction of observations below the prior equity peak (Bacon 2008, ch. 4)."""
    dd = drawdown_series(cum)
    return float(np.mean(dd < 0)) if dd.size else np.nan


def calmar(cagr_value, maxdd_pct):
    """Calmar/MAR = CAGR / |max drawdown| (Young 1991, *Futures* magazine 'Calmar ratio')."""
    if not (np.isfinite(cagr_value) and np.isfinite(maxdd_pct)) or maxdd_pct == 0:
        return np.nan
    return float(cagr_value / abs(maxdd_pct))


def skewness(x):
    """Sample skewness, Fisher-Pearson adjusted (scipy.stats.skew bias=False; Joanes & Gill 1998, The Statistician 47(1))."""
    x = _arr(x)
    return float(stats.skew(x, bias=False)) if x.size > 2 else np.nan


def excess_kurtosis(x):
    """Sample excess kurtosis, bias-adjusted (scipy.stats.kurtosis fisher=True bias=False; Joanes & Gill 1998)."""
    x = _arr(x)
    return float(stats.kurtosis(x, fisher=True, bias=False)) if x.size > 3 else np.nan


def tail_ratio(x, q=0.95):
    """|q-quantile / (1-q)-quantile| of returns (Konno et al.; as in pyfolio 'tail_ratio')."""
    x = _arr(x)
    if x.size < 20:
        return np.nan
    lo = np.quantile(x, 1 - q)
    return float(abs(np.quantile(x, q) / lo)) if lo != 0 else np.nan


def var_hist(x, alpha=0.95):
    """Historical VaR: -(1-alpha) quantile of returns, a positive loss number (Jorion 2007, *Value at Risk*, ch. 5)."""
    x = _arr(x)
    return float(-np.quantile(x, 1 - alpha)) if x.size else np.nan


def cvar_hist(x, alpha=0.95):
    """Historical CVaR/expected shortfall: -mean of returns <= the (1-alpha) quantile (Rockafellar & Uryasev 2000, J. Risk 2(3))."""
    x = _arr(x)
    if x.size == 0:
        return np.nan
    q = np.quantile(x, 1 - alpha)
    return float(-x[x <= q].mean())


def pct_positive(x):
    """Share of periods with return > 0 (definition)."""
    x = _arr(x)
    return float(np.mean(x > 0)) if x.size else np.nan


# ----------------------------------------------------------------------------------------------
# inference
# ----------------------------------------------------------------------------------------------
def newey_west_t(x, lag=None):
    """t of the mean with Newey-West HAC s.e., Bartlett kernel; default lag floor(4(T/100)^(2/9)) (Newey & West 1987, Econometrica 55(3); 1994 RES 61(4))."""
    x = _arr(x)
    T = x.size
    if T < 3:
        return np.nan, lag
    if lag is None:
        lag = int(math.floor(4 * (T / 100.0) ** (2.0 / 9.0)))
    u = x - x.mean()
    s = u @ u / T
    for L in range(1, lag + 1):
        w = 1 - L / (lag + 1)
        s += 2 * w * (u[L:] @ u[:-L]) / T
    se = math.sqrt(max(s, 0) / T)
    return (float(x.mean() / se) if se > 0 else np.nan), lag


def block_bootstrap_ci(x, block=6, n_boot=5000, alpha=0.05, seed=12345):
    """Circular block bootstrap percentile CI of the mean (Politis & Romano 1992, 'A circular block-resampling procedure')."""
    x = _arr(x)
    n = x.size
    if n < 2 * block:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed)
    nb = int(math.ceil(n / block))
    starts = rng.integers(0, n, size=(n_boot, nb))
    means = np.empty(n_boot)
    step = max(1, int(2e7 // max(nb * block, 1)))       # chunk reps so the index array stays < ~160 MB
    for a in range(0, n_boot, step):
        idx = (starts[a:a + step, :, None] + np.arange(block)[None, None, :]) % n
        means[a:a + step] = x[idx.reshape(idx.shape[0], -1)[:, :n]].mean(axis=1)
    return (float(np.quantile(means, alpha / 2)), float(np.quantile(means, 1 - alpha / 2)))


def probabilistic_sharpe(x, sr_benchmark=0.0):
    """PSR = Phi((SR - SR*) sqrt(T-1) / sqrt(1 - g3 SR + (g4-1)/4 SR^2)), per-period SR (Bailey & Lopez de Prado 2012, J. Risk 15(2))."""
    x = _arr(x)
    T = x.size
    if T < 3 or x.std(ddof=1) == 0:
        return np.nan
    sr = x.mean() / x.std(ddof=1)
    g3 = stats.skew(x, bias=False)
    g4 = stats.kurtosis(x, fisher=False, bias=False)
    den = 1 - g3 * sr + (g4 - 1) / 4.0 * sr ** 2
    if den <= 0:
        return np.nan
    return float(stats.norm.cdf((sr - sr_benchmark) * math.sqrt(T - 1) / math.sqrt(den)))


def expected_max_sharpe(n_trials, sr_var):
    """E[max SR] of N iid trials = sqrt(V)((1-g)Z(1-1/N) + g Z(1-1/(N e))) (Bailey & Lopez de Prado 2014, JPM 40(5), eq. 7)."""
    if n_trials is None or n_trials < 2 or not np.isfinite(sr_var) or sr_var <= 0:
        return 0.0
    z1 = stats.norm.ppf(1 - 1.0 / n_trials)
    z2 = stats.norm.ppf(1 - 1.0 / (n_trials * math.e))
    return float(math.sqrt(sr_var) * ((1 - EULER_GAMMA) * z1 + EULER_GAMMA * z2))


def deflated_sharpe(x, n_trials, sr_var=None):
    """DSR = PSR(SR0 = E[max SR | N trials, V]) on per-period returns (Bailey & Lopez de Prado 2014, JPM 40(5))."""
    x = _arr(x)
    if x.size < 3:
        return np.nan, np.nan
    if sr_var is None:
        # fallback: variance of the SR estimator under the null, 1/(T-1) (Lo 2002)
        sr_var = 1.0 / (x.size - 1)
    sr0 = expected_max_sharpe(n_trials, sr_var)
    return probabilistic_sharpe(x, sr0), sr0


def pbo_cscv(M, n_splits=16, metric="sharpe", max_combos=None, seed=0):
    """Probability of backtest overfitting via CSCV: share of IS/OOS splits whose IS-best config ranks <= median OOS (Bailey, Borwein, Lopez de Prado & Zhu 2017, J. Comp. Finance 20(4))."""
    M = np.asarray(M, dtype=float)
    M = np.nan_to_num(M, nan=0.0)
    T, N = M.shape
    if N < 2 or T < n_splits:
        return {"pbo": np.nan, "n_combos": 0, "logits": []}
    edges = np.linspace(0, T, n_splits + 1).astype(int)
    S = np.stack([M[edges[i]:edges[i + 1]].sum(0) for i in range(n_splits)])       # block sums
    Q = np.stack([(M[edges[i]:edges[i + 1]] ** 2).sum(0) for i in range(n_splits)])  # block sum sq
    L = np.diff(edges).astype(float)
    combos = list(combinations(range(n_splits), n_splits // 2))
    if max_combos is not None and len(combos) > max_combos:
        rng = np.random.default_rng(seed)
        combos = [combos[i] for i in rng.choice(len(combos), max_combos, replace=False)]
    allb = set(range(n_splits))
    logits = []
    for c in combos:
        ci = list(c)
        co = list(allb - set(c))
        def perf(ix):
            n = L[ix].sum()
            s = S[ix].sum(0)
            if metric == "mean":
                return s / n
            q = Q[ix].sum(0)
            mu = s / n
            var = np.maximum(q / n - mu ** 2, 1e-18) * n / (n - 1)
            return mu / np.sqrt(var)
        pi, po = perf(ci), perf(co)
        best = int(np.argmax(pi))
        rank = (stats.rankdata(po)[best]) / (N + 1.0)  # relative rank in (0,1)
        logits.append(math.log(rank / (1 - rank)))
    logits = np.array(logits)
    return {"pbo": float(np.mean(logits <= 0)), "n_combos": int(len(logits)),
            "logit_median": float(np.median(logits)), "logits": logits}


def breakeven_cost_multiplier(gross_mean, cost_mean):
    """k such that gross - k x cost = 0, i.e. mean gross / mean cost (definition; cf. Novy-Marx & Velikov 2016, RFS 29(1) 'break-even costs')."""
    if not (np.isfinite(gross_mean) and np.isfinite(cost_mean)) or cost_mean <= 0:
        return np.nan
    return float(gross_mean / cost_mean)


def percentile_of(value, null_values):
    """Empirical percentile of value within a null distribution, (#null < v + 0.5 #ties)/n (Phipson & Smyth 2010, SAGMB 9(1))."""
    nv = _arr(null_values)
    if nv.size == 0 or not np.isfinite(value):
        return np.nan
    return float((np.sum(nv < value) + 0.5 * np.sum(nv == value)) / nv.size)


# ----------------------------------------------------------------------------------------------
# aggregation
# ----------------------------------------------------------------------------------------------
def daily_returns(exit_time, r_pct, start=None, end=None):
    """Sum trade returns by exit date onto a business-day calendar, zero-filled (convention: P&L booked at exit)."""
    t = pd.to_datetime(pd.Series(exit_time)).dt.normalize()
    s = pd.Series(np.asarray(r_pct, float), index=t.values).groupby(level=0).sum()
    lo = pd.Timestamp(start).normalize() if start is not None else s.index.min()
    hi = pd.Timestamp(end).normalize() if end is not None else s.index.max()
    idx = pd.bdate_range(lo, hi)
    return s.reindex(idx.union(s.index), fill_value=0.0).sort_index()


def monthly_from_daily(d):
    """Sum daily simple returns within calendar months (additive, matches R accounting)."""
    return d.groupby(d.index.to_period("M")).sum()


def monthly_from_trades(exit_time, r, start=None, end=None):
    """Sum R (or %) per exit month with zero-filled empty months (convention of the algo-scan ledgers)."""
    t = pd.to_datetime(pd.Series(exit_time))
    s = pd.Series(np.asarray(r, float), index=pd.PeriodIndex(t.dt.to_period("M"))).groupby(level=0).sum()
    lo = pd.Period(start, "M") if start is not None else s.index.min()
    hi = pd.Period(end, "M") if end is not None else s.index.max()
    idx = pd.period_range(lo, hi, freq="M")
    return s.reindex(idx, fill_value=0.0)


# ----------------------------------------------------------------------------------------------
# the battery
# ----------------------------------------------------------------------------------------------
def run_battery(trades: pd.DataFrame | None = None, *, risk_pct: float = 0.01, periods: pd.Series | None = None,
                periods_unit: str = "R", start=None, end=None, n_trials: int | None = None,
                n_trials_source: str = "", trial_sharpes=None, nw_lag: int = 3, boot_block: int = 6,
                grid_matrix=None, pbo_splits: int = 16, pbo_max_combos: int | None = None,
                null_trades: pd.DataFrame | None = None, null_periods: pd.Series | None = None,
                scrambled_stat=None, scrambled_value=None, scrambled_name: str = "",
                cost_unit_pips: float | None = None, label: str = "") -> dict:
    """Compute the full battery; trades (R per trade) or monthly periods; returns a JSON-safe dict (this repo's spec)."""
    out: dict = {"label": label, "risk_pct_per_trade": risk_pct, "notes": []}
    have_trades = trades is not None and len(trades) > 0
    if have_trades:
        tr = trades.copy()
        tr["exit_time"] = pd.to_datetime(tr["exit_time"])
        if "entry_time" in tr:
            tr["entry_time"] = pd.to_datetime(tr["entry_time"])
        tr = tr.sort_values("exit_time").reset_index(drop=True)
        r = tr["r_net"].to_numpy(float)
        start = start or tr["entry_time"].min() if "entry_time" in tr else (start or tr["exit_time"].min())
        end = end or tr["exit_time"].max()
        years = (pd.Timestamp(end) - pd.Timestamp(start)).total_seconds() / (365.25 * 86400)
        out.update({
            "n_trades": int(len(r)),
            "period_start": str(pd.Timestamp(start).date()), "period_end": str(pd.Timestamp(end).date()),
            "years": years,
            "exposure_pct": exposure_pct(tr["entry_time"], tr["exit_time"], start, end) * 100 if "entry_time" in tr else None,
            "avg_holding_hours": avg_holding_hours(tr["entry_time"], tr["exit_time"]) if "entry_time" in tr else None,
            "turnover_trades_per_year": len(r) / years if years > 0 else None,
            "win_rate_pct": win_rate(r) * 100, "avg_win_R": avg_win(r), "avg_loss_R": avg_loss(r),
            "payoff_ratio": payoff_ratio(r), "expectancy_R": expectancy(r),
            "expectancy_pct_equity": expectancy(r) * risk_pct * 100, "profit_factor": profit_factor(r),
            "sum_R": float(r.sum()),
        })
        rp = r * risk_pct
        d = daily_returns(tr["exit_time"], rp, start, end)
        mo = monthly_from_daily(d)
        mo_R = monthly_from_trades(tr["exit_time"], r, start, end)
        cum_R = np.cumsum(r)
        out["total_return_pct"] = total_return_compounded(rp) * 100
        out["cagr_pct"] = cagr(rp, years) * 100 if years > 0 else None
        out["max_dd_R"] = max_drawdown(cum_R)
        out["max_dd_pct"] = max_drawdown_pct(d.to_numpy()) * 100
        out["max_dd_duration_days"] = drawdown_duration(np.cumsum(d.to_numpy()), d.index)
        out["ulcer_index_pct"] = ulcer_index(d.to_numpy())
        out["time_under_water_pct"] = time_under_water(np.cumsum(d.to_numpy())) * 100
        out["daily_var95_pct"] = var_hist(d.to_numpy()) * 100
        out["daily_cvar95_pct"] = cvar_hist(d.to_numpy()) * 100
        out["worst_day_pct"] = float(d.min()) * 100
        out["omega0_daily"] = omega(d.to_numpy())
        out["tail_ratio_daily"] = tail_ratio(d[d != 0].to_numpy())
        out["skew_trade_R"] = skewness(r)
        out["excess_kurtosis_trade_R"] = excess_kurtosis(r)
        out["skew_monthly"] = skewness(mo.to_numpy())
        out["excess_kurtosis_monthly"] = excess_kurtosis(mo.to_numpy())
        monthly = mo  # fractional returns at stated risk
        monthly_R = mo_R
    else:
        if periods is None or len(periods) == 0:
            raise ValueError("need trades or periods")
        p = periods.copy()
        if not isinstance(p.index, pd.PeriodIndex):
            p.index = pd.to_datetime(p.index).to_period("M")
        out["notes"].append(f"period-level input only ({periods_unit} per month): trade metrics not available")
        out["n_trades"] = None
        out["period_start"], out["period_end"] = str(p.index.min()), str(p.index.max())
        years = len(p) / 12.0
        out["years"] = years
        if periods_unit == "R":
            monthly_R = p
            monthly = p * risk_pct
        else:  # fractional return
            monthly = p
            monthly_R = p / risk_pct if risk_pct else p
        rp = monthly.to_numpy()
        cum_R = np.cumsum(monthly_R.to_numpy())
        out["sum_R"] = float(monthly_R.sum()) if periods_unit == "R" else None
        out["total_return_pct"] = total_return_compounded(rp) * 100
        out["cagr_pct"] = cagr(rp, years) * 100
        out["max_dd_R"] = max_drawdown(cum_R) if periods_unit == "R" else None
        out["max_dd_pct"] = max_drawdown_pct(rp) * 100
        out["max_dd_duration_days"] = drawdown_duration(np.cumsum(rp), monthly.index.to_timestamp(how="end"))
        out["ulcer_index_pct"] = ulcer_index(rp)
        out["time_under_water_pct"] = time_under_water(np.cumsum(rp)) * 100
        out["skew_monthly"] = skewness(rp)
        out["excess_kurtosis_monthly"] = excess_kurtosis(rp)
        out["omega0_monthly"] = omega(rp)
        out["notes"].append("daily VaR/CVaR/worst day not available from monthly input")
    m = monthly.to_numpy()
    out["n_months"] = int(len(m))
    out["ann_vol_pct_from_monthly"] = ann_vol(m, 12) * 100
    out["sharpe_ann_monthly"] = sharpe(m, 12)
    out["sortino_ann_monthly"] = sortino(m, 12)
    out["calmar"] = calmar((out.get("cagr_pct") or np.nan) / 100, (out.get("max_dd_pct") or np.nan) / 100)
    out["worst_month_pct"] = float(m.min()) * 100 if m.size else None
    out["pct_positive_months"] = pct_positive(m) * 100
    yr = monthly.groupby(monthly.index.year).sum()
    out["pct_positive_years"] = pct_positive(yr.to_numpy()) * 100
    out["yearly_return_pct"] = {str(k): float(v) * 100 for k, v in yr.items()}
    out["yearly_R"] = {str(k): float(v) for k, v in monthly_R.groupby(monthly_R.index.year).sum().items()}
    t, lag = newey_west_t(monthly_R.to_numpy(), nw_lag)
    out["nw_t_monthly"] = t
    out["nw_lag_months"] = lag
    lo, hi = block_bootstrap_ci(monthly_R.to_numpy(), block=boot_block)
    out["mean_monthly_R"] = float(monthly_R.mean())
    out["boot95_mean_monthly_R"] = [lo, hi]
    out["boot_block_months"] = boot_block
    if have_trades:
        # trade-level bootstrap with block of 20 consecutive trades
        tlo, thi = block_bootstrap_ci(r, block=20)
        out["boot95_mean_trade_R"] = [tlo, thi]
        out["boot_block_trades"] = 20
    out["psr_vs0_monthly"] = probabilistic_sharpe(m, 0.0)
    if n_trials is not None:
        sv = None
        if trial_sharpes is not None:
            ts = _arr(trial_sharpes)
            sv = float(ts.var(ddof=1)) if ts.size > 1 else None
        dsr, sr0 = deflated_sharpe(m, n_trials, sv)
        out["dsr"] = dsr
        out["dsr_sr0_monthly"] = sr0
        out["dsr_n_trials"] = int(n_trials)
        out["dsr_trials_source"] = n_trials_source
        out["dsr_sr_variance_source"] = "variance of per-config monthly SR across the grid" if sv else \
            "null variance 1/(T-1) (Lo 2002) - no grid of trial Sharpes available"
    if grid_matrix is not None:
        pb = pbo_cscv(grid_matrix, n_splits=pbo_splits, max_combos=pbo_max_combos)
        out["pbo"] = pb["pbo"]
        out["pbo_n_configs"] = int(np.asarray(grid_matrix).shape[1])
        out["pbo_splits"] = pbo_splits
        out["pbo_n_combos"] = pb["n_combos"]
        out["pbo_logit_median"] = pb.get("logit_median")
    # costs
    if have_trades and "r_gross" in tr:
        g = tr["r_gross"].to_numpy(float)
        cost = g - r
        out["gross_expectancy_R"] = float(g.mean())
        out["gross_sum_R"] = float(g.sum())
        gm = monthly_from_trades(tr["exit_time"], g * risk_pct, start, end)
        out["gross_sharpe_ann_monthly"] = sharpe(gm.to_numpy(), 12)
        out["gross_win_rate_pct"] = win_rate(g) * 100
        out["gross_profit_factor"] = profit_factor(g)
        comp = {}
        for c in ["cost_spread_r", "cost_comm_r", "cost_swap_r", "cost_slip_r"]:
            if c in tr:
                comp[c.replace("cost_", "mean_").replace("_r", "_R")] = float(tr[c].mean())
        out["cost_breakdown_per_trade_R"] = {"mean_gross_R": float(g.mean()), **comp,
                                             "mean_total_cost_R": float(cost.mean()), "mean_net_R": float(r.mean())}
        out["breakeven_cost_multiplier"] = breakeven_cost_multiplier(g.mean(), cost.mean())
        if cost_unit_pips:
            out["breakeven_cost_pips_roundturn"] = out["breakeven_cost_multiplier"] * cost_unit_pips \
                if out["breakeven_cost_multiplier"] is not None and np.isfinite(out["breakeven_cost_multiplier"]) else None
    # halves
    if have_trades:
        mid = tr["exit_time"].iloc[0] + (tr["exit_time"].iloc[-1] - tr["exit_time"].iloc[0]) / 2
        h1, h2 = r[tr["exit_time"] <= mid], r[tr["exit_time"] > mid]
        out["split_time"] = str(pd.Timestamp(mid).date())
        out["first_half_mean_R"], out["second_half_mean_R"] = expectancy(h1), expectancy(h2)
        out["first_half_n"], out["second_half_n"] = int(h1.size), int(h2.size)
    mR = monthly_R.to_numpy()
    hm = len(mR) // 2
    out["first_half_sharpe_monthly"] = sharpe(m[:hm], 12)
    out["second_half_sharpe_monthly"] = sharpe(m[hm:], 12)
    # MAE / MFE
    if have_trades and "mae_r" in tr and "mfe_r" in tr:
        out["mae_R_median"] = float(tr["mae_r"].median())
        out["mae_R_p10"] = float(tr["mae_r"].quantile(0.10))
        out["mfe_R_median"] = float(tr["mfe_r"].median())
        out["mfe_R_p90"] = float(tr["mfe_r"].quantile(0.90))
        w = tr["r_net"] > 0
        out["mfe_R_median_losers"] = float(tr.loc[~w, "mfe_r"].median()) if (~w).any() else None
        out["mae_R_median_winners"] = float(tr.loc[w, "mae_r"].median()) if w.any() else None
    # nulls
    if null_trades is not None and len(null_trades):
        nr = null_trades["r_net"].to_numpy(float)
        out["null_twin_mean_R"] = expectancy(nr)
        out["null_twin_delta_mean_R"] = (out.get("expectancy_R") or np.nan) - expectancy(nr)
        nm = monthly_from_trades(null_trades["exit_time"], nr * risk_pct, start, end)
        out["null_twin_sharpe"] = sharpe(nm.to_numpy(), 12)
        out["null_twin_delta_sharpe"] = out["sharpe_ann_monthly"] - out["null_twin_sharpe"]
    elif null_periods is not None and len(null_periods):
        npd = null_periods.copy()
        out["null_twin_mean_monthly_R"] = float(npd.mean())
        out["null_twin_delta_mean_monthly_R"] = out["mean_monthly_R"] - float(npd.mean())
        out["null_twin_sharpe"] = sharpe(npd.to_numpy(), 12)
        out["null_twin_delta_sharpe"] = out["sharpe_ann_monthly"] - out["null_twin_sharpe"]
    if scrambled_stat is not None:
        out["scrambled_percentile"] = percentile_of(scrambled_value, scrambled_stat)
        out["scrambled_stat_name"] = scrambled_name
    return to_jsonable(out)


def to_jsonable(o):
    """Recursively convert numpy types / NaN to JSON-safe values (helper)."""
    if isinstance(o, dict):
        return {str(k): to_jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [to_jsonable(v) for v in o]
    if isinstance(o, np.ndarray):
        return [to_jsonable(v) for v in o.tolist()]
    if isinstance(o, (bool, np.bool_)):
        return bool(o)
    if isinstance(o, (int, np.integer)):
        return int(o)
    if isinstance(o, (float, np.floating)):
        return _f(o)
    return o


KEY_COLUMNS = ["n_trades", "expectancy_R", "gross_expectancy_R", "win_rate_pct", "profit_factor", "sum_R",
               "cagr_pct", "sharpe_ann_monthly", "gross_sharpe_ann_monthly", "sortino_ann_monthly", "max_dd_R",
               "max_dd_pct", "nw_t_monthly", "psr_vs0_monthly", "dsr", "pct_positive_years",
               "first_half_mean_R", "second_half_mean_R", "breakeven_cost_multiplier", "null_twin_delta_mean_R"]


def key_row(m: dict) -> dict:
    """Subset of a battery dict used for one row of variants.csv (repo convention)."""
    return {k: m.get(k) for k in KEY_COLUMNS}
