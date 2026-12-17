# FX-010 Index weekly mean reversion

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-010 Index weekly mean reversion: cumulative R over time. 276 trades, May 2006 to Nov 2025 (19.5 y).  Net -46.6 R, gross -41.3 R, costs 5.2 R.  Max drawdown -53.6 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | REVERSED (+ NOSIG) |
| Market | US equity indices: NDX, DJI, SPX (AGENT_NOTES.md: line 12) |
| Horizon | 10-30 bars (daily data, so days; inference from `results/index_scan.csv` `hold` column) |
| Tested | 2026-11-06 (06:01 file mtime, RUNS.md: #15) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 180 rows in `results/index_scan.csv` (counted by me) |
| Source repo | ~/Development/algo-scan |
| Sample data | `data/idx_*.csv` daily closes · NDX, DJI, SPX · period not recorded in a report · D1 · e.g. 2,214 trades for row 1, 289 for the best row · fit / validation / test / forward splits per AGENT_NOTES.md line 13 |
| Latency design | Daily close · 10-30 days · market · bar-close |

## At a glance

Net of costs, for `index MR selected`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 276 |
| Years tested | 20 |
| Net Profit | -37.88% |
| Compounding Annual Return | -2.352% |
| Drawdown | 42.23% |
| Sharpe Ratio | -0.52 |
| Sortino Ratio | -0.594 |
| Probabilistic Sharpe Ratio | 0.571% |
| Win Rate | 50.36% |
| Profit-Loss Ratio | 0.641 |
| Expectancy | -0.174 |
| Annual Standard Deviation | 4.473% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.169 |
| Profit factor | 0.65 |
| Calmar / MAR | -0.056 |
| Positive months (%) | 29.58 |
| Newey-West t, monthly | -2.277 |
| Deflated Sharpe | 8.6e-169 |
| Probability of backtest overfitting | 0 |

## The claim
The weekly z-score fade that looked good on CAD crosses (FX-007) also works on stock indices.

## What it is about
A transplant of the FX weekly MR to equity indices. "Buy the dip" on indices is common retail advice. It was aimed at adding an uncorrelated sleeve to the FX book.

## How it was tested
- `code/index_mr.py` on `data/idx_*.csv`, grid of lookback x z x stop x hold (`results/index_scan.csv`: header).
- Script and costs are not described in a report.

## Result
- "Index weekly MR: negative (best fit -1.44). Indices trend." (AGENT_NOTES.md: "What failed", line 49).
- Best row: L 40, z 2.5, stop 3.5, hold 30, fit t -1.44, validation t -2.85 (`results/index_scan.csv`; max of `fit`, read by me).
- Row 1 (L 10, z 1.5): fit t -10.82, validation -8.18, test -6.06 (`results/index_scan.csv`: row 1).

## Why it does not work
- The effect runs the other way. Indices kept going after a stretch, so fading lost with t as low as -10.8.
- Not one of 180 configs had a positive fit t (best -1.44).

## What would revive it
Nothing; closed. The opposite (index trend) was tested separately in FX-034.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`index_weekly_mr`](../../../failed_edges/_data/index_weekly_mr/): [metrics](../../../failed_edges/_data/index_weekly_mr/metrics/), [reruns](../../../failed_edges/_data/index_weekly_mr/reruns/), [models3d](../../../failed_edges/_data/index_weekly_mr/models3d/)

## Evidence
- ~/Development/algo-scan/`code/index_mr.py`, `results/index_scan.csv`, AGENT_NOTES.md
- copies under [evidence/](evidence/)


## 3D view
![FX-010](chart.png)

`cost_x_entryz_meanR.png` from the 3D model of this study.
