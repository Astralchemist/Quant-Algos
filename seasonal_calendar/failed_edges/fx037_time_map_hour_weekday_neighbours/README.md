# FX-037 Time map: hour x weekday (A), hourly momentum (B), neighbour-pair lead (C)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-037 Time map: hour x weekday (A), hourly momentum (B), neighbour-pair lead (C): cumulative R over time. 780 trades, Jan 2011 to Dec 2025 (15.0 y).  Net +201.3 R, gross +285.3 R, costs 84.0 R.  Max drawdown -12.4 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ POWER) |
| Market | FX: 19 pairs |
| Horizon | One H1 candle (open to close) |
| Tested | 2026-11-08 18:39 (RUNS.md: #50) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_timemap.md`, sha256 9f7c26167afa9f4a0179a7b938d1a5449a5abf3bdeeb3824ce71c94415b537ff) |
| Configs / comparisons | A 2,280 + B 456 + C 1,368 cells, inside a 4,224-cell map (`protocol_2026-11-08/timemap.out`: line 29) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 mid · 19 FX pairs · 2007-2025 · H1 · e.g. 312/468 trades for the best A cell (`protocol_2026-11-08/timemap.out`: line 40) · discovery 2007-16, check 2017-25; 2026 holdout only for survivors (none) |
| Latency design | H1 bar open · 1 h · market at open, exit at close · bar-close |

## At a glance

Net of costs, for `timemap EURCAD h10 wd1`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 780 |
| Years tested | 19 |
| Net Profit | 551.5% |
| Compounding Annual Return | 10.37% |
| Drawdown | 12.47% |
| Sharpe Ratio | 0.949 |
| Sortino Ratio | 1.824 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 56.15% |
| Profit-Loss Ratio | 1.154 |
| Expectancy | 0.209 |
| Annual Standard Deviation | 11.17% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.258 |
| Profit factor | 1.477 |
| Calmar / MAR | 0.832 |
| Positive months (%) | 47.37 |
| Newey-West t, monthly | 4.806 |
| Deflated Sharpe | 2.4e-35 |
| Probability of backtest overfitting | 0.011 |

## The claim
Some hourly candles have a reliable direction by hour and weekday (A), follow or fade the prior candle (B), or follow a related pair's prior candle (C).

## What it is about
A wide search of "edges in weird places" (prereg: "Idea"). Hour-of-day bias and pair correlations are common retail beliefs.

## How it was tested
- `timemap.py`; direction chosen on discovery only (prereg: "Cells").
- Cost: broker 2026 hourly spread (likely an optimistic bar minimum) + commission (prereg: "Data").
- Pass: n >= 200 both periods, net > 0 both, check t > 4.24 (prereg: "Statistics").
- Controls: matched-noise re-runs (3 draws) and analytic MDE per cell (prereg: "Controls").

## Result
- "SURVIVORS: 0   matched-noise survivors per draw: 0, 0, 0" (`protocol_2026-11-08/timemap.out`: line 30).
- A: best check t +3.68 (EURCAD Tue 10:00 long); median MDE 1.99 pips vs median |gross| 0.40 (`protocol_2026-11-08/timemap.out`: lines 33, 40).
- B: best check t +3.46 (EURCAD 00:00 fade, the rollover hour where cost is understated) (`protocol_2026-11-08/timemap.out`: lines 34, 41; PROTOCOL_REPORT.md: time map section).
- C: best t +0.17; 0 of 1,368 cells positive in both periods; MDE 0.41 vs |gross| 0.09 pips (`protocol_2026-11-08/timemap.out`: line 35).

## Why it does not work
- C has no signal, with good power: gross 0.09 pips against an MDE of 0.41.
- A cannot see small effects (MDE 1.99 pips vs typical 0.40), and no large one exists.
- B's best cell sits in the rollover hour, where the cost table is too low.

## What would revive it
Nothing for C. For A, a much larger sample would be needed; not available (inference).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`timemap`](../../../failed_edges/_data/timemap/): [metrics](../../../failed_edges/_data/timemap/metrics/), [reruns](../../../failed_edges/_data/timemap/reruns/), [models3d](../../../failed_edges/_data/timemap/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_timemap.md, timemap.sha256, timemap.py, timemap.out (`timemap_cells.csv` 651 KB, not copied)
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Tuesday 10:00 long on 21 pairs: -18.58% median (0/21); EURCAD +8.13% gross at zero cost, negative net. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-037](chart.png)

`cost_x_hour_netchk.png` from the 3D model of this study.
