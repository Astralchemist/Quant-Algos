# FX-046 Intraday confluence: weekly/daily break as bias, 15-minute entries (C1-C4)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-046 Intraday confluence: weekly/daily break as bias, 15-minute entries (C1-C4): cumulative R over time. 9,716 trades, Jan 2011 to Dec 2025 (14.9 y).  Net -94.0 R, gross +488.5 R, costs 582.5 R.  Max drawdown -212.1 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ NOSIG) |
| Market | Gold + 11 crypto (judged); 5 FX pairs (reported) |
| Horizon | Same day (2R, stop, or day's last bar) |
| Tested | 2026-11-08 19:25 (RUNS.md: #57) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_intraday.md`, sha256 17753a9c55c4d2092fbe0f372a5ca5e2a983379b7e5e37c301f36392ab18cf4c) |
| Configs / comparisons | 4 cells (Bonferroni t 2.50) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy raw bi5 gold, Binance spot crypto, Dukascopy M1 FX, all built to M15 · gold 2011-2025, crypto from listing to 2026-11-07, FX 2006/2011-2025 · M15 · e.g. C1 7,006 / 2,710 trades (`protocol_2026-11-08/intraday.out`: line 4) · discovery < 2024, validation 2024-25; crypto 2026 holdout unused |
| Latency design | M15 bar close · intraday, same-day exit · market at next bar open · bar-close |

## At a glance

Net of costs, for `Intraday C1 W-bias+PWH retest JUDGED (gold+crypto), NET`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/C1_metrics.md](metrics/C1_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 9,716 |
| Years tested | 14.93 |
| Net Profit | -80.28% |
| Compounding Annual Return | -10.3% |
| Drawdown | 95.15% |
| Sharpe Ratio | -0.145 |
| Sortino Ratio | -0.198 |
| Probabilistic Sharpe Ratio | 28.84% |
| Win Rate | 41.34% |
| Profit-Loss Ratio | 1.393 |
| Expectancy | -0.011 |
| Annual Standard Deviation | 43.35% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.0097 |
| Profit factor | 0.982 |
| Calmar / MAR | -0.108 |
| Positive months (%) | 47.78 |
| Newey-West t, monthly | -0.624 |
| Deflated Sharpe | 1.3e-19 |
| Probability of backtest overfitting | 0.005 |

## The claim
Weekly or daily breaks of prior highs/lows set a bias, and same-day 15-minute entries in that direction are profitable (prereg: "Idea").

## What it is about
Top-down "HTF bias, LTF entry" is standard ICT/SMC and retail day-trading method. It is aimed at intraday traders.

## How it was tested
- C1 weekly bias + retest of prior-week high; C2 weekly bias + prior-day high break; C3 daily bias + prior-day retest; C4 prior-day break with no filter (prereg: "Cells").
- Costs: data spread + commission for gold/FX; crypto 0.05%/side PRIOR, also reported at 0.10% (prereg: "Costs").
- Controls: random-direction twin and pseudo-level twin (prereg: "Controls").

## Result
- C1: -0.008 / -0.014 R/trade, t -0.80; random -0.066, pseudo-level -0.044 => FAIL (`protocol_2026-11-08/intraday.out`: line 4).
- C2: -0.034 / +0.001, t -2.26 => FAIL (line 10). C3: -0.071 / -0.021, t -7.73 => FAIL (line 16). C4: -0.052 / -0.001, t -5.27 => FAIL (line 22).
- Crypto at 0.10% fee, C1: -0.055 R (line 7). FX: -0.15 to -0.17 R per trade (lines 8, 14, 20, 26).
- "survivors: none" (line 28).

## Why it does not work
- Cost floor for C1. It beats random direction by about +0.06 R, enough only for break-even before a realistic fee.
- The weekly filter adds about +0.02 R (C2 vs C4). Not enough.
- C3 and C4 show no direction beyond the twins.

## What would revive it
A venue with crypto fees well under 0.05% per side, shown on the unused 2026 crypto holdout (inference).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`intraday_confluence`](../../../failed_edges/_data/intraday_confluence/): [metrics](../../../failed_edges/_data/intraday_confluence/metrics/), [reruns](../../../failed_edges/_data/intraday_confluence/reruns/), [models3d](../../../failed_edges/_data/intraday_confluence/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_intraday.md, intraday.sha256, intraday.py, m15_build.py, intraday.out
- copies under [evidence/](evidence/)


## 3D view
![FX-046](chart.png)

`cost_x_cell_meanR.png` from the 3D model of this study.
