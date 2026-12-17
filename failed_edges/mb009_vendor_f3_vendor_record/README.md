# MB-009 Vendor-F3 vendor track record

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-009 Vendor-F3 vendor track record: cumulative R over time. 2,628 trades, Dec 2021 to Nov 2026 (4.9 y).  Net +2,494.3 R as traded (vendor record).  Max drawdown -344.6 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (screen reject) |
| Failure mode | COST (+ SELECT) |
| Market | not recorded in the screen summary (IC Markets account) |
| Horizon | not recorded |
| Tested | 2026-11-08 14:30 UTC |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history · instruments not summarised · 2021-12-09..2026-11-06 · per trade (profit column hidden) · 2,628 trades · vendor record, not track-verified |
| Latency design | not recorded · not recorded · not recorded · not recorded |

## At a glance

Net of costs, for `Vendor-F3 vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 2,628 |
| Years tested | 4.907 |
| Net Profit | -103,200,000% |
| Compounding Annual Return | -100% |
| Drawdown | 134.3% |
| Sharpe Ratio | 2.301 |
| Sortino Ratio | 7.935 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 73.9% |
| Profit-Loss Ratio | 0.787 |
| Expectancy | 0.32 |
| Annual Standard Deviation | 216.8% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.949 |
| Profit factor | 2.284 |
| Calmar / MAR | -0.745 |
| Positive months (%) | 86.67 |
| Newey-West t, monthly | 3.405 |
| Deflated Sharpe | 0.999 |

## The claim
A 4.9-year account with 7.67 % MyFxBook drawdown is a low-risk system to copy.

## What it is about
It is a vendor system run on IC Markets and listed on MyFxBook. The history hides the profit column, which limits checking (`pull2/SCREEN_RESULT_2026-11-08.md`). It is aimed at retail EA followers. The owner (vesbolt) lists several "VESBOLT Semi-HFT" real accounts (`pull2/Vendor-F3/owner.txt`).

## How it was tested
Full history parsed and scored by `screen_pull2.py`; profit-based checks could not be computed.

## Result
- 2,628 trades, average 4.18 pips per trade (`pull2/screen.csv` avg_pips_all).
- Our max DD 5.35 % vs MyFxBook 7.67 % (`pull2/screen.csv`).
- Not track-verified; profit column hidden (`pull2/screen.csv`; `DATA_VALIDATION.md` D-15).
- REJECT: real_and_verified; avg_trade_ge_10_pips (`pull2/screen.csv` reject_reasons).

## Why it does not work
- Cost: 4.18 MyFxBook pips are gross of commission and swap (`DATA_VALIDATION.md` D-14). A follower at another broker loses much of that (inference).
- Selection: the record is not verified, and hiding profit blocks the checks for martingale and tail risk.

## What would revive it
A verified record with profit visible and an average trade of 10+ pips net. Otherwise closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../_data/mfx/): [reruns](../_data/mfx/reruns/)
- [`mfx_p2_Vendor-F3`](../_data/mfx_p2_Vendor-F3/): [metrics](../_data/mfx_p2_Vendor-F3/metrics/), [models3d](../_data/mfx_p2_Vendor-F3/models3d/)

## Evidence
- ~/myfxbook-algos/pull2/Vendor-F3/, ~/myfxbook-algos/pull2/screen.csv, ~/myfxbook-algos/pull2/SCREEN_RESULT_2026-11-08.md
- copies: see evidence/MB-003/


## 3D view
![MB-009](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
