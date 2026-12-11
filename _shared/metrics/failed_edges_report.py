"""Writers shared by every family: metrics.json, metrics.md, trades.csv, variants.csv.

Usage (from a family runner):
    import sys; sys.path.insert(0, "~/failed-edges/metrics")
    from battery import run_battery, key_row
    from report import write_edge, write_variants
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import pandas as pd

ROOT = Path("~/failed-edges")
MAX_TRADES_BYTES = 5 * 1024 * 1024

ORDER = [
    ("label", "Edge / variant"),
    ("n_trades", "Trades (n)"),
    ("period_start", "Start"), ("period_end", "End"), ("years", "Years"),
    ("risk_pct_per_trade", "Risk per trade (fraction of equity)"),
    ("exposure_pct", "Exposure (% of time)"), ("avg_holding_hours", "Avg holding (h)"),
    ("turnover_trades_per_year", "Turnover (trades/yr)"),
    ("win_rate_pct", "Win rate (%)"), ("avg_win_R", "Avg win (R)"), ("avg_loss_R", "Avg loss (R)"),
    ("payoff_ratio", "Payoff ratio"), ("expectancy_R", "Expectancy net (R/trade)"),
    ("expectancy_pct_equity", "Expectancy net (% equity/trade)"), ("profit_factor", "Profit factor"),
    ("sum_R", "Total net (R)"), ("total_return_pct", "Total return (%)"), ("cagr_pct", "CAGR at stated risk (%)"),
    ("ann_vol_pct_from_monthly", "Annualised vol (%)"), ("sharpe_ann_monthly", "Sharpe, annualised from monthly"),
    ("sortino_ann_monthly", "Sortino, annualised from monthly"), ("calmar", "Calmar / MAR"),
    ("omega0_daily", "Omega(0), daily"), ("omega0_monthly", "Omega(0), monthly"),
    ("max_dd_R", "Max drawdown (R)"), ("max_dd_pct", "Max drawdown (%)"),
    ("max_dd_duration_days", "Max drawdown duration (days)"), ("ulcer_index_pct", "Ulcer index (%)"),
    ("time_under_water_pct", "Time under water (%)"),
    ("skew_trade_R", "Skew, per trade"), ("excess_kurtosis_trade_R", "Excess kurtosis, per trade"),
    ("skew_monthly", "Skew, monthly"), ("excess_kurtosis_monthly", "Excess kurtosis, monthly"),
    ("tail_ratio_daily", "Tail ratio (p95/p5), daily"),
    ("daily_var95_pct", "VaR95, daily (%)"), ("daily_cvar95_pct", "CVaR95, daily (%)"),
    ("worst_day_pct", "Worst day (%)"), ("worst_month_pct", "Worst month (%)"),
    ("pct_positive_months", "Positive months (%)"), ("pct_positive_years", "Positive years (%)"),
    ("mean_monthly_R", "Mean monthly (R)"), ("nw_t_monthly", "Newey-West t, monthly"), ("nw_lag_months", "NW lag (months)"),
    ("boot95_mean_monthly_R", "Block-bootstrap 95% CI, mean monthly (R)"), ("boot_block_months", "Bootstrap block (months)"),
    ("boot95_mean_trade_R", "Block-bootstrap 95% CI, mean trade (R)"), ("boot_block_trades", "Bootstrap block (trades)"),
    ("psr_vs0_monthly", "Probabilistic Sharpe (SR*=0)"), ("dsr", "Deflated Sharpe"),
    ("dsr_sr0_monthly", "DSR benchmark SR0 (monthly, non-ann.)"), ("dsr_n_trials", "DSR trials (n)"),
    ("dsr_trials_source", "DSR trials source"), ("dsr_sr_variance_source", "DSR SR-variance source"),
    ("pbo", "PBO (CSCV)"), ("pbo_n_configs", "PBO configs (n)"), ("pbo_splits", "PBO splits (S)"),
    ("pbo_n_combos", "PBO combinations"), ("pbo_logit_median", "PBO median logit"),
    ("null_twin_mean_R", "Random-direction twin mean (R/trade)"),
    ("null_twin_delta_mean_R", "Real minus twin (R/trade)"),
    ("null_twin_mean_monthly_R", "Random-direction twin mean (R/month)"),
    ("null_twin_delta_mean_monthly_R", "Real minus twin (R/month)"),
    ("null_twin_sharpe", "Twin Sharpe"), ("null_twin_delta_sharpe", "Real minus twin Sharpe"),
    ("scrambled_stat_name", "Scrambled-dates statistic"), ("scrambled_percentile", "Scrambled-dates percentile"),
    ("gross_expectancy_R", "Expectancy gross (R/trade)"), ("gross_sum_R", "Total gross (R)"),
    ("gross_sharpe_ann_monthly", "Sharpe gross, annualised"), ("gross_win_rate_pct", "Win rate gross (%)"),
    ("gross_profit_factor", "Profit factor gross"),
    ("cost_breakdown_per_trade_R", "Cost breakdown per trade (R)"),
    ("breakeven_cost_multiplier", "Breakeven cost multiplier (x actual cost)"),
    ("breakeven_cost_pips_roundturn", "Breakeven cost (pips round turn)"),
    ("split_time", "Half split date"), ("first_half_mean_R", "First half mean (R/trade)"),
    ("second_half_mean_R", "Second half mean (R/trade)"), ("first_half_n", "First half trades (n)"),
    ("second_half_n", "Second half trades (n)"),
    ("first_half_sharpe_monthly", "First half Sharpe"), ("second_half_sharpe_monthly", "Second half Sharpe"),
    ("mae_R_median", "MAE median (R)"), ("mae_R_p10", "MAE p10 (R)"), ("mfe_R_median", "MFE median (R)"),
    ("mfe_R_p90", "MFE p90 (R)"), ("mfe_R_median_losers", "MFE median of losers (R)"),
    ("mae_R_median_winners", "MAE median of winners (R)"),
]


def _fmt(v):
    if v is None:
        return "n/a"
    if isinstance(v, float):
        return f"{v:.4g}"
    if isinstance(v, dict):
        return "; ".join(f"{k} {_fmt(x)}" for k, x in v.items())
    if isinstance(v, list):
        return "[" + ", ".join(_fmt(x) for x in v) + "]"
    return str(v).replace("|", "/")


def metrics_md(m: dict, header: str = "", extra: dict | None = None) -> str:
    """Two-column Markdown table of a battery dict; extra = {name: value} rows appended (provenance etc.)."""
    lines = []
    if header:
        lines += [header, ""]
    lines += ["| Metric | Value |", "|---|---|"]
    seen = set()
    for k, name in ORDER:
        if k in m:
            seen.add(k)
            lines.append(f"| {name} | {_fmt(m[k])} |")
    for k, v in m.items():
        if k in seen or k in ("notes", "yearly_return_pct", "yearly_R"):
            continue
        lines.append(f"| {k} | {_fmt(v)} |")
    if "yearly_R" in m:
        lines.append(f"| Net R by year | {_fmt(m['yearly_R'])} |")
    if extra:
        for k, v in extra.items():
            lines.append(f"| {k} | {_fmt(v)} |")
    if m.get("notes"):
        lines += ["", "Notes:"] + [f"- {n}" for n in m["notes"]]
    return "\n".join(lines) + "\n"


def write_edge(name: str, metrics: dict, trades: pd.DataFrame | None = None, header: str = "",
               extra: dict | None = None, gross_metrics: dict | None = None):
    """Write metrics/<name>/metrics.json + metrics.md (+ trades.csv; gitignored if > 5 MB)."""
    d = ROOT / "metrics" / name
    d.mkdir(parents=True, exist_ok=True)
    payload = {"net": metrics}
    if gross_metrics is not None:
        payload["gross"] = gross_metrics
    if extra:
        payload["provenance"] = extra
    (d / "metrics.json").write_text(json.dumps(payload, indent=1, default=str))
    md = metrics_md(metrics, header or f"# {name}: metric battery (NET)", extra)
    if gross_metrics is not None:
        md += "\n" + metrics_md(gross_metrics, "## GROSS (zero cost)")
    (d / "metrics.md").write_text(md)
    if trades is not None:
        p = d / "trades.csv"
        trades.to_csv(p, index=False)
        if p.stat().st_size > MAX_TRADES_BYTES:
            gi = ROOT / ".gitignore"
            rel = f"metrics/{name}/trades.csv"
            txt = gi.read_text() if gi.exists() else ""
            if rel not in txt:
                with open(gi, "a") as fh:
                    fh.write(rel + "\n")
    return d


def write_variants(name: str, rows: list[dict] | pd.DataFrame):
    """Write metrics/<name>/variants.csv (one row per variant, battery key columns + variant descriptors)."""
    d = ROOT / "metrics" / name
    d.mkdir(parents=True, exist_ok=True)
    df = rows if isinstance(rows, pd.DataFrame) else pd.DataFrame(rows)
    df.to_csv(d / "variants.csv", index=False)
    if (d / "variants.csv").stat().st_size > MAX_TRADES_BYTES:
        gi = ROOT / ".gitignore"
        rel = f"metrics/{name}/variants.csv"
        if rel not in gi.read_text():
            with open(gi, "a") as fh:
                fh.write(rel + "\n")
    return d / "variants.csv"
