# KS-001 Orderflow leak detection (depth withdrawal before quote moves)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-001 Orderflow leak detection (depth withdrawal before quote moves): DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | Kalshi daily-high temperature markets (KXHIGH* series) |
| Horizon | One book-polling interval (about 1 s) before a quote move |
| Tested | 2026-09-21 (3.2 h capture); re-measured on the 2026-11-05/06 24 h capture |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 1 test: depth change before a quote move vs depth change when the quote did not move; 2 captures |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API polling (`01-recorders/rec3.py`) · KXHIGH* city-date buckets, 16 markets (Sept) and 42 markets (Nov) · 2026-09-21 14:51–19:07 UTC and 2026-11-05 04:22 → 11-06 04:22 UTC · book snapshots about every 1 s · 345 vs 11,698 intervals (Sept), 11,831 vs 759,684 (Nov) · in-sample only (both captures are "seen" data) |
| Latency design | each book poll (~1 s) · would hold seconds to minutes · would be taker or quote-pull · latency sensitivity: s |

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
Resting depth is pulled just before a quote moves. Watching for that pull would let a trader front-run the move.

## What it is about
This is the "spot the informed trader's footprint" idea from orderflow trading. It assumes someone pre-positions by cancelling resting orders before news hits the book. It was the study's starting premise (`00-premise/question.md: "First mutation"`). It is aimed at a fast discretionary or automated trader reading the order book.

## How it was tested
`02-analysis/leaks2.py` measures the change in touch depth over the snapshots before each interval. It compares intervals where the quote changed with intervals where it did not (`02-analysis/leaks2.py: lines 93-107`). It flags a leak only if depth falls before moves, beyond both 95% intervals (`leaks2.py: line 106`). No costs were needed: this is a signal test. No random-direction control; the "no move" intervals are the baseline.

## Result
- Sept 3.2 h run: before a move +6.4% (n=345, CI ±6.6); no move +5.0% (n=11,698, CI ±1.4) (`03-findings/03-negative-results.md: lines 9-12`; `04-raw-outputs/markout__20260921T170743.txt: lines 48-51`).
- The finding states: "A 1.4-point difference against a ±6.6 interval. That is nothing." (`03-findings/03-negative-results.md: lines 14-15`).
- Nov 24 h rerun: before a move +68.5% (n=11,831, CI ±8.2); no move +5.9% (n=759,684, CI ±0.5); script verdict "no significant pre-move withdrawal" (`data/final/leaks2.txt: lines 73-76`).
- Later note: "no signal at n≈12,000 intervals" (`05-reference/open-questions.md: "Not worth revisiting"`).

## Why it does not work
There is no pull of depth before moves. In September the gap was smaller than its own noise. In the 24 h rerun depth *grew* before moves, the opposite sign of a pull. (inference) A rise in touch size just before a price change looks mechanical: a level fills up before it is traded through or replaced. It is not a forecast. Polling at about 1 s also cannot see sub-second cancels.

## What would revive it
A push feed with sub-second resolution showing depth falling before moves, beyond its interval, on a pre-registered capture. Without that: closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_orderflow_24h`](../../../failed_edges/_data/kalshi_orderflow_24h/): [metrics](../../../failed_edges/_data/kalshi_orderflow_24h/metrics/), [reruns](../../../failed_edges/_data/kalshi_orderflow_24h/reruns/), [models3d](../../../failed_edges/_data/kalshi_orderflow_24h/models3d/)

## Evidence
- ~/kalshi/02-analysis/leaks2.py (test code)
- ~/kalshi/03-findings/03-negative-results.md
- ~/kalshi/04-raw-outputs/markout__20260921T170743.txt
- ~/kalshi/data/final/leaks2.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-001](chart.png)

`fee_x_horizon_maker_cents.png` from the 3D model of this study.
