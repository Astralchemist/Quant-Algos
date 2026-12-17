# KS-012 YES/NO taker asymmetry (24 h run, under event clustering)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-012 YES/NO taker asymmetry (24 h run, under event clustering): SHELVED (power) on the 24 h data; the fresh pre-registered test (Study 2) is PENDING and not in this file; failure mode POWER (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | SHELVED (power) on the 24 h data; the fresh pre-registered test (Study 2) is PENDING and not in this file |
| Failure mode | POWER (+ SELECT) |
| Market | Kalshi daily-high temperature markets, maker side |
| Horizon | 300 s markout (120 s also reported) |
| Tested | 2026-09-21 (first seen); 2026-11-06 final pass and a dry run of the Study 2 scorer on the same seen data |
| Pre-registered | no for this result (seen data). Study 2 pre-registers the rule on fresh data: `06-prereg/PREREGISTERED_yes_side.md`, sha256 6768afa6…f79344 (file hash computed 2026-11-12; not hash-frozen at the time, see DATA_VALIDATION.md V9) |
| Configs / comparisons | 2 taker sides × 4 horizons, plus mid-price, city and block splits in the dry run |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API polling · KXHIGH* buckets, 42 markets, about 18 city-date events · 2026-11-05 04:22 → 11-06 04:22 UTC · ~1 s books, trade prints · 22,736 trades at 120 s · in-sample (seen data) |
| Latency design | per fill · flatten within 300 s · maker (rest YES asks / NO bids) · latency sensitivity: s |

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
A maker filled only by YES-takers is not adversely selected. NO-takers are the toxic flow. Quoting only against YES-takers keeps the half-tick.

## What it is about
A segmentation found incidentally while instrumenting KS-001. It suggests a longshot-style bias in who takes which side. It is aimed at a Kalshi market-making bot choosing which side to quote.

## How it was tested
`02-analysis/leaks2.py` splits markout by taker side with per-trade iid 95% intervals. A dry run of the Study 2 scorer `06-prereg/prereg_eval.py` then recomputed it with cluster bootstrap by event on the same 24 h data. That dry run's output was not saved to a file on the research server; its numbers are in a session note (see Evidence).

## Result
- Sept 3.2 h, iid: NO 0.735¢ [0.590, 0.880], YES −0.041¢ [−0.147, 0.064] at 120 s (`03-findings/02-segmentation.md: lines 7-10`).
- Nov 24 h, iid: NO 1.113¢ [0.965, 1.261], YES 0.151¢ [0.030, 0.272] at 120 s (`data/final/leaks2.txt: lines 68-71`).
- Event-clustered dry run on the same data: YES-taker 300 s −0.14¢, cluster CI [−0.41, 1.07]; NO−YES CI [−2.4, 2.2] (private notes "Correction (2026-11-06…)"`).
- Same note: YES-takers in the 0.35–0.65 mid bucket cost the maker 0.76¢.
- Same note: the good YES average comes from mids >0.90 (−13¢) and 0.65–0.90 (−1.07¢). NY is 57% of trades.
- Same note: the YES-only rule "fails 3 of 4 criteria on its own discovery data".
- "Only 18 events per day: the 2026-11-06 lesson." (`06-prereg/CAPTURE_7D_SPLIT.md: line 14`).

## Why it does not work
Pseudo-replication, then too little data. Trades within one city-date event share one temperature path, so they are not independent. With about 18 events, the clustered interval on NO−YES spans about ±2.3¢, far wider than the ~1¢ effect. (inference) The remaining YES advantage sits in near-settlement prices above 0.90, a price-location effect rather than a side effect.

## What would revive it
Study 2: the pre-registered 7-day capture with a sealed holdout ending 2026-11-13, scored once with event-clustered intervals (`06-prereg/PREREGISTERED_yes_side.md: "Pass criteria"`). It is pending and not scored here.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_orderflow_24h`](../../../failed_edges/_data/kalshi_orderflow_24h/): [metrics](../../../failed_edges/_data/kalshi_orderflow_24h/metrics/), [reruns](../../../failed_edges/_data/kalshi_orderflow_24h/reruns/), [models3d](../../../failed_edges/_data/kalshi_orderflow_24h/models3d/)

## Evidence
- ~/kalshi/03-findings/02-segmentation.md
- ~/kalshi/data/final/leaks2.txt
- ~/kalshi/06-prereg/PREREGISTERED_yes_side.md, prereg_eval.py, CAPTURE_7D_SPLIT.md
- ~/kalshi/DATA_VALIDATION.md (V9: the yes-side prereg was not hash-frozen)
- private notes (only record of the clustered dry run; not copied)
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-012](chart.png)

`fee_x_horizon_maker_cents.png` from the 3D model of this study.
