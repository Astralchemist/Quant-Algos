# FX-026 Level map: pivots, prior highs/lows, round numbers, swings

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-026 Level map: pivots, prior highs/lows, round numbers, swings: cumulative R over time. 39,483 trades, Jan 2007 to Dec 2025 (19.0 y).  Net +30,243.1 R, gross +69,726.1 R, costs 39,483.0 R.  Max drawdown -30,409.8 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ DECAY, POWER) |
| Market | FX: 19 pairs |
| Horizon | 1, 4, 12, 24, 72 h |
| Tested | 2026-11-08 (12:39 mtime, RUNS.md: #37); audit 14:54 (RUNS.md: #41) |
| Pre-registered | yes (`levels/PREREGISTERED_level_map.md`, sha256 da7627334a80a989bb9b6ac16a5a6be5aa6b288c7958bc22f8924073591d90d7; "re-hashed after a crash fix ... no results produced before", `levels/prereg.sha256`) |
| Configs / comparisons | 570 cells x 2 periods (`protocol_2026-11-08/level_audit.out`: line 6) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1, IC server time · 19 FX pairs · 2007-2025 · H1 · e.g. 20,231 discovery events for PIV_R1 touch (`levels/level_map.out`: line 26) · discovery 2007-16, check 2017-25 |
| Latency design | H1 bar close after the touch · 1-72 h · market at next bar open · bar-close |

## At a glance

Net of costs, for `Level map best discovery cell PIV_R1 TOUCH bounce 72h (unit = round-trip cost)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 39,483 |
| Years tested | 19 |
| Net Profit | -100% |
| Compounding Annual Return | -100% |
| Drawdown | 100% |
| Sharpe Ratio | 0.206 |
| Sortino Ratio | 0.34 |
| Probabilistic Sharpe Ratio | 82.44% |
| Win Rate | 49.18% |
| Profit-Loss Ratio | 1.063 |
| Expectancy | 0.015 |
| Annual Standard Deviation | 771.2% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.766 |
| Profit factor | 1.029 |
| Calmar / MAR | -1 |
| Positive months (%) | 53.07 |
| Newey-West t, monthly | 0.872 |
| Deflated Sharpe | 7.4e-64 |
| Probability of backtest overfitting | 0.011 |

## The claim
Price reacts at known levels (prior day/week/month highs and lows, classic pivots, day and week opens, round numbers, swing points). Bounces, breaks or false breaks pay after cost.

## What it is about
Support and resistance trading is the core of retail technical analysis. Pivots and round numbers are taught everywhere. It is aimed at intraday and swing traders.

## How it was tested
- `levels/level_map.py`. Events: TOUCH, BREAK, FALSE, each with two directions (prereg: "Events").
- Cost: IC raw spread + 1x commission + 0.15 pip slippage per side (prereg: "Measure").
- Null: pseudo-levels shifted by a random ±0.5 x prior-day range (prereg: "Null").
- Audit: Newey-West Bonferroni bar, scrambled dates, planted edges (`protocol_2026-11-08/level_audit.out`).

## Result
- "PASS: 0   CANDIDATE: 0" of 570 cells (`levels/level_map.out`: line 22).
- Null bar (99th pct |edge/cost|): 2.693 discovery, 1.880 check (`levels/level_map.out`: line 21).
- Best cells were 72 h shorts, edge/cost 3.1-3.9. "Every one reverses in 2017-25 (net -0.7 to -2.1 cost units)" (`levels/RESULT.md`: bullet 2).
- Example: PIV_R1 TOUCH bounce 72 h, discovery 3.901, check -0.477 (`levels/level_map.out`: line 26).
- Winners reverse: Spearman real -0.169 vs scrambled +0.250 (`protocol_2026-11-08/level_audit.out`: line 11).
- Power: a planted +1 cost-unit edge is found in 15% of cells, +2 in 38% (`protocol_2026-11-08/level_audit.out`: lines 15-16).

## Why it does not work
- No signal at the level. Pseudo-levels give "the same kind of numbers (top null 2.4-3.0)" (`levels/RESULT.md`: bullet 3).
- The best cells were USD/JPY drift in 2007-16, not the level. They reversed in 2017-25.
- Short holds, where a reaction would show, "sit well under 1x cost" (`levels/RESULT.md`: bullet 4).
- Power is low for edges near 1 cost unit, so small effects cannot be excluded.

## What would revive it
Nothing on H1 FX levels. Per the prereg, Stage 2 is not run on them (`levels/RESULT.md`: line 3).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`level_map`](../../../failed_edges/_data/level_map/): [metrics](../../../failed_edges/_data/level_map/metrics/), [reruns](../../../failed_edges/_data/level_map/reruns/), [models3d](../../../failed_edges/_data/level_map/models3d/)

## Evidence
- ~/Development/algo-scan/levels/ (PREREGISTERED_level_map.md, prereg.sha256, level_map.py, level_map.out, RESULT.md, level_map_real.csv, level_map_null.csv)
- ~/Development/algo-scan/protocol_2026-11-08/level_audit.out
- copies under [evidence/](evidence/)


## 3D view
![FX-026](chart.png)

`cost_x_horizon_meanR.png` from the 3D model of this study.
