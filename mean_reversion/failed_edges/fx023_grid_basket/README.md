# FX-023 RSI-triggered grid basket

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-023 RSI-triggered grid basket: cumulative R over time. 7,570 trades, Jan 2007 to Dec 2025 (19.0 y).  Net -165.0 R, gross +9.0 R, costs 174.0 R.  Max drawdown -165.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: 19 pairs |
| Horizon | 72-240 h max hold (`mega_sweep/score_any.out`: lines 57-64) |
| Tested | 2026-11-08 (12:23 mtime, RUNS.md: #32); audit 15:54 |
| Pre-registered | no prereg file; frozen rules in `mega_sweep/CONCLUSIONS.md` |
| Configs / comparisons | 1,458, each with a random-direction twin |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · 100-2,500 trades/yr per config (`mega_sweep/score_any.out`: lines 52-54) · discovery 2007-16, check 2017-25 |
| Latency design | H1 bar close · up to 72-240 h · market legs at ATR steps, basket take-profit · bar-close |

## At a glance

Net of costs, for `mega_grid selected config {'rsi_i': 2.0, 'step': 1.0, 'legs': 8.0, 'tpb': 0.3, 'stop': 8.0, 'gate': 0.0, 'hold': 240.0}`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 7,570 |
| Years tested | 19 |
| Net Profit | -81.29% |
| Compounding Annual Return | -8.444% |
| Drawdown | 81.47% |
| Sharpe Ratio | -1.272 |
| Sortino Ratio | -1.251 |
| Probabilistic Sharpe Ratio | 1.2e-10% |
| Win Rate | 93.34% |
| Profit-Loss Ratio | 0.045 |
| Expectancy | -0.024 |
| Annual Standard Deviation | 6.827% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.022 |
| Profit factor | 0.635 |
| Calmar / MAR | -0.104 |
| Positive months (%) | 46.49 |
| Newey-West t, monthly | -5.528 |
| Deflated Sharpe | 1.5e-147 |
| Probability of backtest overfitting | 0 |

## The claim
Adding legs against the move and closing the basket at a small profit wins most of the time and makes money overall.

## What it is about
The grid or "martingale-lite" basket is one of the most sold retail EA designs. High win rates make it look safe. It is aimed at retail EA buyers.

## How it was tested
- `mega_sweep/families.py grid` after the 1R bug fix (see FX-024), worst-case costs, random-direction twin.
- Protocol audit at three cost modes, with scrambled dates as the primary control. The random-direction null "is not clean for the grid" (PROTOCOL_REPORT.md: "Controls and perturbations").

## Result
- "Wins 65-90% of trades but loses -0.02 to -0.09 R/trade" (mega_sweep/CONCLUSIONS.md: Results table, row 4).
- 0 survivors after the fix (mega_sweep/CONCLUSIONS.md: Results table, row 4).
- Gross mode: check median real +0.0028 vs null +0.0062 R/trade; best real discovery t +3.03 < Bonferroni bar 3.98 (`protocol_2026-11-08/audit.out`: lines 47-48).
- Top-1% gross-discovery configs in check: +0.0002 R/trade gross; observed spread alone costs 0.0273 R (`protocol_2026-11-08/breakeven2.out`: line 13).
- Power is good here: a planted +0.05 R edge is detected 94% of the time at prior cost (PROTOCOL_REPORT.md: Power table).

## Why it does not work
- No signal. The gross edge is +0.0002 R per trade, below its random twin (+0.0062).
- The high win rate is the structure: many small wins, a few large losses.
- Spread alone (0.027 R) is 100 times the gross edge.

## What would revive it
Nothing; closed. With good power, "no effect" here is a real negative.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)
- [`mega_grid`](../../../failed_edges/_data/mega_grid/): [metrics](../../../failed_edges/_data/mega_grid/metrics/), [reruns](../../../failed_edges/_data/mega_grid/reruns/), [models3d](../../../failed_edges/_data/mega_grid/models3d/)

## Evidence
- ~/Development/algo-scan/mega_sweep/families.py, families_grid_fixed.log, score_any.out; protocol_2026-11-08/audit.out, breakeven2.out
- copies under [evidence/](evidence/)


## 3D view
![FX-023](chart.png)

`surface_cost.png` from the 3D model of this study.
