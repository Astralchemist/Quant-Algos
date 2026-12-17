# MB-007 Vendor-G3 vendor track record

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-007 Vendor-G3 vendor track record: cumulative R over time. 634 trades, Jun 2022 to Nov 2026 (4.4 y).  Net +40,731.6 R as traded (vendor record).  Max drawdown -64.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (screen reject) |
| Failure mode | STRUCT (+ SELECT) |
| Market | Gold (inferred from the system name; not summarised in the screen) |
| Horizon | not recorded |
| Tested | 2026-11-08 14:30 UTC |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history · gold (inferred) · 2022-03-31..2026-11-06 · per trade · 634 trades · vendor record, account type "?" |
| Latency design | not recorded · not recorded · grid adds (382) · not recorded |

## At a glance

Net of costs, for `Vendor-G3 vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 634 |
| Years tested | 4.398 |
| Net Profit | 1,517,999,999,999,999,964,515,644,044,901,937,377,465,444,774,564,047,884,696,426,408,574,976% |
| Compounding Annual Return | 188,200,000,000,000,000% |
| Drawdown | 64.17% |
| Sharpe Ratio | 1.179 |
| Sortino Ratio | 1,142 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 98.9% |
| Profit-Loss Ratio | 6.641 |
| Expectancy | 6.557 |
| Annual Standard Deviation | 7,675% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 64.25 |
| Profit factor | 594.9 |
| Calmar / MAR | 2,933,000,000,000,000 |
| Positive months (%) | 98.15 |
| Newey-West t, monthly | 2.538 |
| Deflated Sharpe | 0.547 |

## The claim
A 4.4-year account with 98.9 % winning trades, 98.1 % positive months and 10.9 % drawdown is safe to copy.

## What it is about
It is a gold system that "rebalances" by adding to positions. It is a grid in practice: 382 grid adds. Grids are popular with retail EA buyers because the equity line looks smooth. The owner (JoyJoy735) also lists "Joy Fix6" with 85.48 % drawdown (`pull2/Vendor-G3/owner.txt`).

## How it was tested
Full history parsed and scored by `screen_pull2.py`; drawdown recomputed from our own parse.

## Result
- Win rate 98.9 %, 98.1 % months positive, 382 grid adds (`pull2/screen.csv`).
- Our max DD 36.11 % vs MyFxBook's 10.9 % (`pull2/screen.csv`; `DATA_VALIDATION.md` D-9).
- Worst trade 6.45x average loss (`pull2/screen.csv`).
- REJECT: real_and_verified; worst_le_3x_avg_loss (`pull2/screen.csv` reject_reasons).
- Account type recorded as "?" (`pull2/screen.csv` type).

## Why it does not work
- Structure: averaging into losers makes almost every trade a winner while the open loss grows. Our drawdown is 3.3x the badge (36.11 vs 10.9).
- A grid's past drawdown is not a cap; one long trend can exceed it (`METHOD.md`: Anti-survivorship caveat).
- Selection: the account is not shown as real and verified.

## What would revive it
Nothing; closed. A grid needs a hard basket stop, and then this record no longer describes it.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../../../failed_edges/_data/mfx/): [reruns](../../../failed_edges/_data/mfx/reruns/)
- [`mfx_p2_Vendor-G3`](../../../failed_edges/_data/mfx_p2_Vendor-G3/): [metrics](../../../failed_edges/_data/mfx_p2_Vendor-G3/metrics/), [models3d](../../../failed_edges/_data/mfx_p2_Vendor-G3/models3d/)

## Evidence
- ~/myfxbook-algos/pull2/Vendor-G3/, ~/myfxbook-algos/pull2/screen.csv, ~/myfxbook-algos/pull2/SCREEN_RESULT_2026-11-08.md
- copies: see evidence/MB-003/


## 3D view
![MB-007](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
