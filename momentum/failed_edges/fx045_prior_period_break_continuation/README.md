# FX-045 Prior-day / prior-week break continuation trades (FX)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-045 Prior-day / prior-week break continuation trades (FX): cumulative R over time. 57,174 trades, Oct 2006 to Dec 2025 (19.2 y).  Net -4,033.2 R, gross -445.4 R, costs 3,587.8 R.  Max drawdown -4,046.9 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: 19 pairs (judged); gold and crypto reported only |
| Horizon | 24 H1 bars (day) or 120 H1 bars (week), with or without 2R target |
| Tested | 2026-11-08 19:20 (RUNS.md: #56) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_continuation.md`, sha256 33d7c99a40c107c3436d033251a523e3abeca1dae313fdd734dce8cf620e8ec4). Idea came from seen data (disclosed) |
| Configs / comparisons | 4 cells (Bonferroni z 2.50) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 mid · 19 FX pairs · 2007-2025 · H1 · e.g. 28,791 / 27,319 trades for D time (`protocol_2026-11-08/continuation.out`: line 3) · 2007-16 / 2017-25; FX 2026 sealed (not used) |
| Latency design | First H1 close beyond the level · 24 or 120 h · market at next bar open · bar-close |

## At a glance

Net of costs, for `Continuation D 2R FX, NET`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/D_2R_FX_metrics.md](metrics/D_2R_FX_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 57,174 |
| Years tested | 19 |
| Net Profit | -100% |
| Compounding Annual Return | -89.62% |
| Drawdown | 100% |
| Sharpe Ratio | -2.456 |
| Sortino Ratio | -2.109 |
| Probabilistic Sharpe Ratio | 1.1e-19% |
| Win Rate | 43.37% |
| Profit-Loss Ratio | 1.1 |
| Expectancy | -0.089 |
| Annual Standard Deviation | 85.32% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.071 |
| Profit factor | 0.843 |
| Calmar / MAR | -0.896 |
| Positive months (%) | 24.24 |
| Newey-West t, monthly | -10.73 |
| Deflated Sharpe | 7.7e-131 |
| Probability of backtest overfitting | 0.034 |

## The claim
Since prior highs and lows tend to break through (FX-042), trading the break in its direction pays after costs.

## What it is about
The breakout of yesterday's or last week's high or low, a common retail day- and swing-trading entry.

## How it was tested
- Signal: the first H1 close beyond the prior day or week level; stop 0.5 ATR back through the level (prereg: "Rule").
- Costs: spread + commission + worse-side swap, a PRIOR (prereg: "Costs").
- Pass: mean R > 0 both periods, t > 2.50, beat a random-direction twin (prereg: "PASS").

## Result
- D time: R/trade -0.044 / -0.067, t -7.16, twin -0.052 => FAIL (`protocol_2026-11-08/continuation.out`: line 3).
- D 2R: -0.045 / -0.065, t -7.51, twin -0.057 => FAIL (line 7).
- W time: -0.059 / -0.104, t -5.65, twin -0.092 => FAIL (line 11).
- W 2R: -0.056 / -0.092, t -5.30, twin -0.061 => FAIL (line 15).
- "FX survivors: none" (line 19).
- Reported only: crypto weekly time exit +0.088 R, t 2.50, twin +0.049; gold weekly +0.106, t 1.43 (lines 12-13). "NOT confirmed" (PROTOCOL_REPORT.md: continuation section).

## Why it does not work
- No usable signal after costs. Real FX trades did no better than random direction (D time -0.067 vs twin -0.052).
- The descriptive continuation effect is 1-2 points, too small to pay spread and swap.

## What would revive it
For FX, nothing. The crypto and gold weekly result needs unseen data: gold 2026 and crypto after 2026-11-07 (PROTOCOL_REPORT.md: continuation section).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`continuation`](../../../failed_edges/_data/continuation/): [metrics](../../../failed_edges/_data/continuation/metrics/), [reruns](../../../failed_edges/_data/continuation/reruns/), [models3d](../../../failed_edges/_data/continuation/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_continuation.md, continuation.sha256, continuation.py, continuation.out
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
LEAN agrees on the sign: -0.115 R/trade vs our replay -0.071 R. Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/continuation/COMPARE.md](../../../failed_edges/_engines/lean/continuation/COMPARE.md).

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Prior-day break, 2R target, 21 pairs: -50.55% median (2/21), DSR max 0.004. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-045](chart.png)

`CRYPTO_cost_x_cell_meanR.png` from the 3D model of this study.
