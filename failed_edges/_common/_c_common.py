"""Fork-C helpers: load a copied script's definitions without running its main block, and run the
battery on period-level (daily / weekly / monthly fractional) returns."""
import hashlib, json, sys, os
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path("~/failed-edges")
sys.path.insert(0, str(ROOT / "metrics")); sys.path.insert(0, str(ROOT / "models3d"))
import battery as B  # noqa
from report import write_edge, write_variants  # noqa


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_defs(path, marker, ns=None):
    """exec the copied script up to `marker` (the start of its run block); return the namespace."""
    src = Path(path).read_text()
    i = src.index(marker)
    ns = ns if ns is not None else {"__name__": "lib", "__file__": str(path)}
    exec(compile(src[:i], str(path), "exec"), ns)
    return ns


def daily_extras(daily):
    """Daily-only metrics the period path of run_battery cannot produce."""
    d = np.asarray(daily, float)
    d = d[np.isfinite(d)]
    return {"daily_var95_pct": B.var_hist(d) * 100, "daily_cvar95_pct": B.cvar_hist(d) * 100,
            "worst_day_pct": float(d.min()) * 100, "omega0_daily": B.omega(d),
            "tail_ratio_daily": B.tail_ratio(d[d != 0])}


def to_month(s):
    """Sum a daily/weekly fractional return series into calendar months (PeriodIndex M)."""
    s = s.copy()
    if isinstance(s.index, pd.PeriodIndex):
        s.index = s.index.start_time
    return s.groupby(pd.DatetimeIndex(s.index).to_period("M")).sum()


def battery_periods(monthly, daily=None, label="", n_trials=None, trials_src="", trial_sharpes=None,
                    grid=None, pbo_max_combos=None, null_monthly=None, scram=None, scram_val=None, scram_name="",
                    risk_pct=1.0, unit="pct", nw_lag=3):
    m = B.run_battery(periods=monthly, periods_unit=unit, risk_pct=risk_pct, n_trials=n_trials,
                      n_trials_source=trials_src, trial_sharpes=trial_sharpes, grid_matrix=grid,
                      pbo_max_combos=pbo_max_combos, null_periods=null_monthly, scrambled_stat=scram,
                      scrambled_value=scram_val, scrambled_name=scram_name, label=label, nw_lag=nw_lag)
    if n_trials is not None:
        a = monthly.to_numpy() if unit == "pct" else monthly.to_numpy() * risk_pct
        dn, s0 = B.deflated_sharpe(a, n_trials, None)
        m["dsr_alt_null_variance"] = B._f(dn)
        m["dsr_alt_sr0"] = B._f(s0)
        m["notes"].append("dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x "
                          "(mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)")
    if daily is not None:
        m.update(B.to_jsonable(daily_extras(daily)))
        m["notes"] = [n for n in m["notes"] if "daily VaR" not in n] + ["daily VaR/CVaR/worst day/omega/tail from the daily portfolio series"]
    return m


KEYS = ["sum_R", "cagr_pct", "sharpe_ann_monthly", "sortino_ann_monthly", "max_dd_pct", "nw_t_monthly",
        "psr_vs0_monthly", "pct_positive_years", "first_half_sharpe_monthly", "second_half_sharpe_monthly",
        "ann_vol_pct_from_monthly", "mean_monthly_R"]


def prow(m):
    return {k: m.get(k) for k in KEYS}


def append_run(family, text):
    p = ROOT / "reruns" / family / "RUN.md"
    with open(p, "a") as fh:
        fh.write(text.rstrip() + "\n\n")
