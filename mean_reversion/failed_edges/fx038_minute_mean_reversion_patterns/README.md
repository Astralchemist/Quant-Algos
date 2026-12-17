# FX-038 Minute patterns: fading breakouts, spikes, z-stretches, round numbers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-038 Minute patterns: fading breakouts, spikes, z-stretches, round numbers: cumulative R over time. 780 trades, Jan 2011 to Dec 2025 (15.0 y).  Net +201.3 R, gross +285.3 R, costs 84.0 R.  Max drawdown -12.4 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | FX: USDCAD, GBPCAD, EURAUD, AUDCAD, EURCAD |
| Horizon | 5, 15, 60 minutes |
| Tested | 2026-11-08 18:39 (RUNS.md: #50, part D) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_timemap.md`, sha256 9f7c26167afa9f4a0179a7b938d1a5449a5abf3bdeeb3824ce71c94415b537ff) |
| Configs / comparisons | 120 cells (5 pairs x 8 signals x 3 horizons) in a 4,224-cell map, Bonferroni t 4.24 |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 mid · 5 FX pairs · 2006/2011-2025 · M1 · cell counts in `timemap_cells.csv` (not copied) · discovery 2007-16, check 2017-25; no 2026 minute data |
| Latency design | M1 close (minute i) · 5-60 min · market at minute i mid close · s |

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
Fading minute breakouts, 5-minute spikes, 60-minute z-stretches and round-number crosses earns money net of retail cost.

## What it is about
Short-horizon mean reversion: the scalper's "fade the spike" or "fade the stop run". It is aimed at scalping EAs.

## How it was tested
- Signals spike5, break15/60, z60, lon15, ny15, rn00, rn50 (prereg: "Part D signals").
- Cost: spread + commission, ~1.1 pips (`protocol_2026-11-08/timemap.out`: line 36).

## Result
- Part D: best t +0.37; 0 of 120 cells positive in both periods; gross positive in 107; median cost 1.11 vs median |gross| 0.33 pips (`protocol_2026-11-08/timemap.out`: line 36).
- "A REAL, persistent gross effect exists ... +0.2 .. +0.6 pips gross ... held in 2017-25 for 107 of 120 cells" (PROTOCOL_REPORT.md: time map, part D).
- "about 2-5x smaller than the ~1.1-pip all-in cost, so the net is negative everywhere" (PROTOCOL_REPORT.md: part D).
- Caveat: "mid-quote reversal can be partly quote noise" (PROTOCOL_REPORT.md: part D).

## Why it does not work
Cost floor. The reversal is real but worth +0.2 to +0.6 pips, against ~1.1 pips of cost.

## What would revive it
"an all-in cost below ~0.4 pip, e.g. commission-free raw spread or rebates" (PROTOCOL_REPORT.md: part D). Passive entry was tried in FX-039.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`timemap`](../../../failed_edges/_data/timemap/): [metrics](../../../failed_edges/_data/timemap/metrics/), [reruns](../../../failed_edges/_data/timemap/reruns/), [models3d](../../../failed_edges/_data/timemap/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_timemap.md, timemap.out
- copies under [evidence/](evidence/)


## 3D view
![FX-038](chart.png)

`hour_x_weekday_netchk.png` from the 3D model of this study.
