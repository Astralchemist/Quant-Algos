# DK-005 Vendor-G1 burst breakout with vendor-style trailing exit (E3)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-005 Vendor-G1 burst breakout with vendor-style trailing exit (E3): cumulative R over time. 238 trades, Jan 2023 to Dec 2024 (2.0 y).  Net -27.8 R, gross -12.0 R, costs 15.7 R.  Max drawdown -28.0 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ NOSIG) |
| Market | XAUUSD |
| Horizon | Seconds to minutes: max hold 20 min |
| Tested | 2026-11-03 09:11 |
| Pre-registered | yes (`PREREGISTERED_Vendor-G1_trail.md` sha256 3f0c062063fbac412ffaa7feac315830328cb79996d962162b57a39e4d4b860f; `gold_trail_eval.py` eb578e959d885df7fa6cc4d25644490fed1311071a3a42a3bececc8e9438f337) |
| Configs / comparisons | 6 = X {1.5, 2.0, 2.5 $} x P {0, 15 min}, exit E3 only; Holm across 6 |
| Source repo | ~/duka |
| Sample data | Dukascopy XAUUSD ticks 08-18 server + M1 candles · 2023-01-01..2024-12-31 · ticks · 54-329 trades per variant · out-of-sample (same one-shot holdout as DK-004, frozen before evaluation) |
| Latency design | Trigger on a tick · up to 20 min · market entry, stop filled at first tick through the level · ms (250 ms, stress 1000 ms) |

## At a glance

Net of costs, for `X2.0-P0-E1 prereg, 2023-2024 holdout`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 238 |
| Years tested | 1.988 |
| Net Profit | -24.41% |
| Compounding Annual Return | -13.13% |
| Drawdown | 24.54% |
| Sharpe Ratio | -2.798 |
| Sortino Ratio | -2.25 |
| Probabilistic Sharpe Ratio | 0.0082% |
| Win Rate | 66.39% |
| Profit-Loss Ratio | 0.24 |
| Expectancy | -0.176 |
| Annual Standard Deviation | 4.959% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.117 |
| Profit factor | 0.475 |
| Calmar / MAR | -0.535 |
| Positive months (%) | 20.83 |
| Newey-West t, monthly | -4.355 |
| Deflated Sharpe | 1.7e-06 |
| Probability of backtest overfitting | 0.148 |

## The claim
The vendor's edge is in its exit: a fixed $2.40 stop, a fast move to break-even, then a trailing stop. With that exit the burst entry should pay.

## What it is about
The vendor's 2025-2026 trades show every loss at exactly -$2.40, 19 % closed at $0.00, and wins from $0.10 to $10 (`PREREGISTERED_Vendor-G1_trail.md`). That pattern suggests stop, break-even and trail. This is the same Vendor-G1 reconstruction as DK-004 with the inferred exit.

## How it was tested
- Entry identical to DK-004 (`PREREGISTERED_Vendor-G1_trail.md`).
- E3: stop -2.40; at +0.30 peak move stop to +0.05; at +0.60 trail 0.40 behind peak; max 20 min.
- Same five pass criteria as DK-004; frozen while the data downloaded, before any evaluation.
- Hash check OK (`gold_trail.out` lines 1-2).

## Result
- All 6 FAIL. Net -468 to -6346 $/lot; per trade -6.33 to -19.29 $ (`gold_trail.out` lines 2490-2495).
- X1.5-P0-E3: 329 trades, win 47 %, net -6346, 2023 -1008, 2024 -5338 (`gold_trail.out` line 2490).
- Best X2.0-P15-E3: 74 trades, net -468, p_holm 1.000 (`gold_trail.out` line 2493).
- Stress: all 6 FAIL, -1828 to -10556 $/lot (`gold_trail.out` lines 4984-4989).

## Why it does not work
- Cost floor again: losses per trade (-6 to -19 $/lot) are below the ~$25-35/lot cost (`PREREGISTERED_gold_burst_v2.md`), so the trail improves gross a little.
- It still does not cover the cost (inference: net = gross - cost, and net < 0 everywhere).
- Win rate drops to 39-50 %, so the break-even stop turns would-be winners into scratches (inference).

## What would revive it
Nothing on this entry; closed. The vendor's own fills or broker would need to be shown to differ in a measurable way.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_Vendor-G1`](../../../failed_edges/_data/duka_Vendor-G1/): [metrics](../../../failed_edges/_data/duka_Vendor-G1/metrics/), [reruns](../../../failed_edges/_data/duka_Vendor-G1/reruns/), [models3d](../../../failed_edges/_data/duka_Vendor-G1/models3d/)

## Evidence
- ~/duka/PREREGISTERED_Vendor-G1_trail.md, ~/duka/prereg_gold_trail.sha256, ~/duka/gold_trail_eval.py, ~/duka/gold_trail.out
- copies: evidence/DK-005/PREREGISTERED_Vendor-G1_trail.md, evidence/DK-005/prereg_gold_trail.sha256, evidence/DK-005/gold_trail.out


## 3D view
![DK-005](chart.png)

`spread_x_burst_meanR.png` from the 3D model of this study.
