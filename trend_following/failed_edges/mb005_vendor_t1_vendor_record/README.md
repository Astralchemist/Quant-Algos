# MB-005 Vendor-T1 vendor track record

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-005 Vendor-T1 vendor track record: cumulative R over time. 304 trades, Apr 2022 to Nov 2026 (4.5 y).  Net +196.3 R as traded (vendor record).  Max drawdown -27.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (screen reject) |
| Failure mode | STRUCT (+ POWER) |
| Market | not recorded in the screen summary (vendor account) |
| Horizon | not recorded |
| Tested | 2026-11-08 14:30 UTC |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history · instruments not summarised · 2022-04-19..2026-11-06 · per trade · 304 trades · vendor live record |
| Latency design | not recorded · not recorded · not recorded · not recorded |

## At a glance

Net of costs, for `Vendor-T1 vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 304 |
| Years tested | 4.55 |
| Net Profit | 520.1% |
| Compounding Annual Return | 49.33% |
| Drawdown | 0% |
| Sharpe Ratio | 3.598 |
| Sortino Ratio | n/a |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 76.32% |
| Profit-Loss Ratio | 0.831 |
| Expectancy | 0.397 |
| Annual Standard Deviation | 11.69% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.646 |
| Profit factor | 2.678 |
| Calmar / MAR | n/a |
| Positive months (%) | 80.36 |
| Newey-West t, monthly | 7.729 |
| Deflated Sharpe | 1 |

## The claim
A 4.5-year real, verified account with 100 % positive months and PF 2.68 is a sound system to copy.

## What it is about
It is a Vendor-G1's owner-family vendor system on MyFxBook. It was the closest system to passing pull #2 (`pull2/SCREEN_RESULT_2026-11-08.md`). The same owner also runs Vendor-G1-grid, a martingale grid. It is aimed at retail EA buyers.

## How it was tested
Full history parsed and scored by `screen_pull2.py` against the hard checks in `PULL_BRIEF.md` §2.

## Result
- PF 2.68, win 76.3 %, 22.07 pips per trade, 100 % months positive (`pull2/screen.csv`).
- Our max DD 1.87 % vs MyFxBook 18.25 % (`pull2/screen.csv` our_max_dd_pct, mfb_dd_pct).
- Worst trade 4.38x the average loss: REJECT on worst_le_3x_avg_loss (`pull2/screen.csv`).
- Only 304 trades; same owner as Vendor-G1-grid (`pull2/SCREEN_RESULT_2026-11-08.md`).
- Profit per month by thirds: 392 / 320 / 261 (`pull2/screen.csv`).

## Why it does not work
- Structure: a loss over 4x the average one means stops are wide or absent at times; the smooth record hides that tail.
- The MyFxBook DD (18.25 %) is ten times our closed-trade DD (1.87 %), so floating losses are large (inference).
- Power: 304 trades is near the 300-trade floor; luck cannot be ruled out (inference).
- Profit per month falls in each third of the record (392, 320, 261).

## What would revive it
A longer record with the worst loss under 3x average, and a reconstruction that passes a held-back test. Otherwise closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../../../failed_edges/_data/mfx/): [reruns](../../../failed_edges/_data/mfx/reruns/)
- [`mfx_p2_Vendor-T1`](../../../failed_edges/_data/mfx_p2_Vendor-T1/): [metrics](../../../failed_edges/_data/mfx_p2_Vendor-T1/metrics/), [models3d](../../../failed_edges/_data/mfx_p2_Vendor-T1/models3d/)

## Evidence
- ~/myfxbook-algos/pull2/Vendor-T1/, ~/myfxbook-algos/pull2/screen.csv, ~/myfxbook-algos/pull2/SCREEN_RESULT_2026-11-08.md
- copies: see evidence/MB-003/ (screen.csv, SCREEN_RESULT_2026-11-08.md)


## 3D view
![MB-005](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
