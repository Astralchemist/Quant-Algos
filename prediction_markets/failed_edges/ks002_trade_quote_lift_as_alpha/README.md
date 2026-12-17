# KS-002 Trade → quote-move lift as alpha

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-002 Trade → quote-move lift as alpha: DEAD; failure mode NOSIG (+ STRUCT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ STRUCT) |
| Market | Kalshi daily-high temperature markets (KXHIGH* series) |
| Horizon | One book-polling interval (about 1 s) |
| Tested | 2026-09-21; re-measured on the 2026-11-05/06 24 h capture |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 1 comparison: share of intervals with a trade, quote moved vs unchanged; 2 captures |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API polling · KXHIGH* buckets, 16 markets (Sept), 42 (Nov) · 2026-09-21 3.2 h and 2026-11-05/06 24 h · ~1 s book snapshots plus trade prints · 351 vs 11,724 intervals (Sept), 11,831 vs 776,024 (Nov) · in-sample only |
| Latency design | each poll (~1 s) · seconds · taker · latency sensitivity: s |

## At a glance

Net of costs, for `maker on every trade, 300 s markout, 24h seen data`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 22,605 |
| Years tested | 0.0027 |
| Net Profit | 0.211% |
| Compounding Annual Return | 116% |
| Drawdown | 15.26% |
| Sharpe Ratio | n/a |
| Sortino Ratio | n/a |
| Probabilistic Sharpe Ratio | n/a |
| Win Rate | 53.48% |
| Profit-Loss Ratio | 0.872 |
| Expectancy | 0.001 |
| Annual Standard Deviation | n/a |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.0058 |
| Profit factor | 1.002 |
| Calmar / MAR | 7.602 |
| Positive months (%) | 100 |
| Newey-West t, monthly | n/a |

## The claim
Intervals with a trade are far more likely to show a quote move. So trades could be used to predict quote moves.

## What it is about
A common orderflow intuition: "prints lead price". A large lift between trades and quote changes looks like a strong signal. It is aimed at short-horizon traders who watch the tape.

## How it was tested
`02-analysis/leaks2.py` counts, for each pair of consecutive book snapshots, whether a trade printed in between, split by whether the quote changed (`02-analysis/leaks2.py: lines 108-126`). Same code on both captures.

## Result
- Sept: quote moved 351 intervals, 51.9% had a trade; unchanged 11,724 intervals, 2.6% had a trade; "lift 19.9x" (`04-raw-outputs/markout__20260921T170743.txt: lines 53-55`).
- Nov 24 h: quote moved 11,831 intervals, 25.5% had a trade; unchanged 776,024, 0.7%; "lift 36.3x" (`data/final/leaks2.txt: lines 78-80`).
- The finding: "A 19.9× lift — and entirely mechanical. Trades move quotes." (`03-findings/03-negative-results.md: lines 23-25`).

## Why it does not work
Mechanical lift. A trade that eats the touch *is* the quote move, inside the same polling interval. By the time the print is seen, the move has already happened. The lift measures causation in the wrong direction for prediction (`03-findings/03-negative-results.md: lines 23-25`). It carries no forecast of the next move.

## What would revive it
Nothing; closed. A next-interval test (trade now, quote move later) would be a different hypothesis.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_orderflow_24h`](../../../failed_edges/_data/kalshi_orderflow_24h/): [metrics](../../../failed_edges/_data/kalshi_orderflow_24h/metrics/), [reruns](../../../failed_edges/_data/kalshi_orderflow_24h/reruns/), [models3d](../../../failed_edges/_data/kalshi_orderflow_24h/models3d/)

## Evidence
- ~/kalshi/02-analysis/leaks2.py
- ~/kalshi/03-findings/03-negative-results.md
- ~/kalshi/04-raw-outputs/markout__20260921T170743.txt
- ~/kalshi/data/final/leaks2.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-002](chart.png)

`horizon_x_midbucket_maker_cents.png` from the 3D model of this study.
