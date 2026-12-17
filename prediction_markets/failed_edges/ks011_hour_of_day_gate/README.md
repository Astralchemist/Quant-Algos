# KS-011 Hour-of-day gate ("avoid 13–15 UTC")

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-011 Hour-of-day gate ('avoid 13–15 UTC'): DEAD; failure mode SELECT (+ DECAY)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | SELECT (+ DECAY) |
| Market | Kalshi daily-high temperature markets, maker side |
| Horizon | 120 s markout |
| Tested | Proposed 2026-11-05 16:00 UTC during the 24 h capture; judged on the later hours of the same capture |
| Pre-registered | no (exploratory; explicitly excluded from the Study 2 pre-registration) |
| Configs / comparisons | 1 gate picked after looking at about 22 hourly buckets |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API polling · KXHIGH* buckets, 42 markets · 2026-11-05 04:22 → 11-06 04:22 UTC · ~1 s book snapshots, trade prints · 22,736 trades at 120 s · in-sample (gate chosen on the first ~12 h, checked on the rest of the same day) |
| Latency design | per trade · flatten within 120 s · maker (limit) · latency sensitivity: s |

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
Maker adverse selection is concentrated in 13–15 UTC. A maker who stops quoting in those hours keeps the half-tick.

## What it is about
Time-of-day filters are a staple of retail and systematic trading ("avoid the open", "trade only the London session"). Here it was a filter for a Kalshi market maker. It is aimed at an automated quoting bot.

## How it was tested
The gate was picked from the 2-hourly checkpoint at 16:00 UTC. It was then compared with the 120 s markout of later hours in the final pass (`data/final/leaks2.txt: "BY HOUR"`). Breakeven for a maker is 0.50¢ (`03-findings/01-markout.md: line 4`).

## Result
- "The hour gate "avoid 13–15 UTC" was proposed at 16:00 UTC and failed on the later hours. It is **not** part of this pre-registration." (`06-prereg/PREREGISTERED_yes_side.md: lines 13-14`).
- 13:00 UTC 1.031¢ (n=1,001); 14:00 0.603¢; 15:00 0.204¢ (`data/final/leaks2.txt: lines 22, 25, 33`).
- Later hours just as bad: 17:00 0.893¢, 18:00 1.051¢, 19:00 0.857¢, 22:00 1.332¢ (`data/final/leaks2.txt: lines 20-24`).
- 01:00 3.744¢ (n=489) and 23:00 −1.171¢ (n=1,528) show how wide hourly swings are (`data/final/leaks2.txt: lines 19, 40`).

## Why it does not work
Selection on a short window. The gate was the worst bucket seen so far. Later hours were as toxic or worse, so the "bad hours" were not a stable feature. (inference) With about 18 city-date events a day, hourly buckets are dominated by a few events moving toward settlement, not by the clock.

## What would revive it
An hour effect registered before a multi-day capture, holding in most days with event-clustered intervals. Study 2 reports hour splits but does not judge them (`06-prereg/PREREGISTERED_yes_side.md: "Reported but not judged"`).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_orderflow_24h`](../../../failed_edges/_data/kalshi_orderflow_24h/): [metrics](../../../failed_edges/_data/kalshi_orderflow_24h/metrics/), [reruns](../../../failed_edges/_data/kalshi_orderflow_24h/reruns/), [models3d](../../../failed_edges/_data/kalshi_orderflow_24h/models3d/)

## Evidence
- ~/kalshi/06-prereg/PREREGISTERED_yes_side.md (lines 8-14)
- ~/kalshi/data/final/leaks2.txt
- ~/kalshi/data/checkpoints/ (2-hourly passes, not copied)
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-011](chart.png)

`hour_x_horizon_maker_cents.png` from the 3D model of this study.
