# FX-035 Brent oil leads CAD by a day

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-035 Brent oil leads CAD by a day: a $10,000 account over time. Jan 2008 to Dec 2025, portfolio daily returns.  $10,000 became $3,468 net ($6,356 gross).  Max drawdown -66.6%." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: GBPCAD, EURCAD, AUDCAD, NZDCAD, USDCAD; signal Brent spot |
| Horizon | One day |
| Tested | 2026-11-08 18:30 (RUNS.md: #49) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_leadlag.md`, sha256 1275d3aeffc1bcae8aaf2e4b7c0ad59a0b93ba1db170cb2496357e89c812ee93) |
| Configs / comparisons | 2 hypotheses (Bonferroni t 2.24); 200 timing-null draws |
| Source repo | ~/Development/algo-scan |
| Sample data | FRED DCOILBRENTEU + Dukascopy H1 daily closes · 5 CAD pairs · 2008-2025 · daily · 4,689 days (`protocol_2026-11-08/leadlag_clean.out`: line 5) · first use |
| Latency design | FX daily close (17:00 New York) · one day · market · bar-close |

## At a glance

Net of costs, for `lead-lag H1 (Brent -> GBPCAD,EURCAD,AUDCAD,NZDCAD,USDCAD), NET of observed spread`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/H1_metrics.md](metrics/H1_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 18 |
| Net Profit | -65.53% |
| Compounding Annual Return | -5.745% |
| Drawdown | 66.46% |
| Sharpe Ratio | -0.742 |
| Sortino Ratio | -0.875 |
| Probabilistic Sharpe Ratio | 0.081% |
| Annual Standard Deviation | 7.567% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | -0.086 |
| Positive months (%) | 44.91 |
| Newey-West t, monthly | -3.191 |
| Deflated Sharpe | 5e-10 |
| Probability of backtest overfitting | 0.653 |

## The claim
Oil up today means CAD up tomorrow, so short XXXCAD after a Brent rise (prereg: "Hypotheses").

## What it is about
CAD is a "commodity currency". Traders watch oil for CAD direction. It is an information edge, not a chart pattern (prereg: "Idea").

## How it was tested
- Enter at the FX close of day d, hold to the next close. Vol-targeted, daily rebalance (prereg: "Alignment", "Sizing").
- Cost: observed spread on |dw|. No swap (prereg: "Cost").

## Result
- Same-day correlation: +0.140 (`protocol_2026-11-08/leadlag_clean.out`: line 4).
- Next day, with spread: -5.43%/yr, NW t -3.20. Gross: -2.18%/yr, t -1.29 (`protocol_2026-11-08/leadlag_clean.out`: lines 5-6).
- NZDCAD alone: -15.85%/yr, t -6.57 (`protocol_2026-11-08/leadlag_clean.out`: line 10).
- "=> FAIL" (`protocol_2026-11-08/leadlag_clean.out`: line 14).

## Why it does not work
- The link is same-day only. By the next day the gross return is negative (-2.18%/yr).
- Daily flipping then costs about 3%/yr in spread (PROTOCOL_REPORT.md: lead-lag section).

## What would revive it
Intraday lead-lag (minutes to hours) with synchronous oil data. It was "Not tested" for lack of data (PROTOCOL_REPORT.md: lead-lag section).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`leadlag`](../../../failed_edges/_data/leadlag/): [metrics](../../../failed_edges/_data/leadlag/metrics/), [reruns](../../../failed_edges/_data/leadlag/reruns/), [models3d](../../../failed_edges/_data/leadlag/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_leadlag.md, leadlag.sha256, leadlag.py, leadlag_clean.out, leadlag.out
- copies under [evidence/](evidence/)


## 3D view
![FX-035](chart.png)

`H1_cost_x_hold_meanret.png` from the 3D model of this study.
