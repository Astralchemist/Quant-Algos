# MB-008 Vendor-C1 vendor track record

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-008 Vendor-C1 vendor track record: cumulative R over time. 17,047 trades, Sep 2023 to Nov 2026 (3.2 y).  Net +3,262.4 R as traded (vendor record).  Max drawdown -427.8 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (screen reject) |
| Failure mode | STRUCT (+ DECAY, SELECT) |
| Market | Crypto CFDs (inferred from the system name; not summarised in the screen) |
| Horizon | not recorded |
| Tested | 2026-11-08 14:30 UTC |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history · crypto (inferred) · 2023-09-01..2026-11-06 · per trade · 17,047 trades · vendor record, not track-verified |
| Latency design | not recorded · not recorded · not recorded · not recorded |

## At a glance

Net of costs, for `Vendor-C1 vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 17,047 |
| Years tested | 3.183 |
| Net Profit | 3,382,000,000,000% |
| Compounding Annual Return | -100% |
| Drawdown | 137.8% |
| Sharpe Ratio | 1.866 |
| Sortino Ratio | 5.609 |
| Probabilistic Sharpe Ratio | 99.99% |
| Win Rate | 88.12% |
| Profit-Loss Ratio | 0.201 |
| Expectancy | 0.059 |
| Annual Standard Deviation | 538.1% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.191 |
| Profit factor | 1.493 |
| Calmar / MAR | -0.726 |
| Positive months (%) | 71.79 |
| Newey-West t, monthly | 3.09 |
| Deflated Sharpe | 0.84 |

## The claim
A 3.2-year high-frequency crypto account with PF 1.49 and 88.1 % winning trades is a steady system.

## What it is about
It is a crypto EA listed on MyFxBook with a large trade count. High win rate with small wins is a common vendor pitch. It is aimed at retail crypto CFD traders. The owner (VanquishCapital) also lists V-X10 and V-XT4x (`pull2/Vendor-C1/owner.txt`), both rejected on charts as unverified (`pull2/SCREEN_RESULT_2026-11-08.md`).

## How it was tested
Full history parsed and scored by `screen_pull2.py` against `PULL_BRIEF.md` §2.

## Result
- 17,047 trades, PF 1.49, win 88.1 %, 71.8 % months positive (`pull2/screen.csv`).
- Worst trade 97.13x the average loss (`pull2/screen.csv` worst_over_avg_loss).
- Not track-verified (`pull2/screen.csv` track_verified = False).
- REJECT: real_and_verified; worst_le_3x_avg_loss (`pull2/screen.csv` reject_reasons).
- Profit per month by thirds: 79331 / 41056 / 7593 (`pull2/screen.csv`).

## Why it does not work
- Structure: one loss can equal about 97 average losses, so the high win rate hides a blow-up tail.
- Decay: profit per month falls by about 10x from the first third to the last (79331 to 7593).
- Selection: the record is not verified.

## What would revive it
Nothing; closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../_data/mfx/): [reruns](../_data/mfx/reruns/)
- [`mfx_p2_Vendor-C1`](../_data/mfx_p2_Vendor-C1/): [metrics](../_data/mfx_p2_Vendor-C1/metrics/), [models3d](../_data/mfx_p2_Vendor-C1/models3d/)

## Evidence
- ~/myfxbook-algos/pull2/Vendor-C1/, ~/myfxbook-algos/pull2/screen.csv, ~/myfxbook-algos/pull2/SCREEN_RESULT_2026-11-08.md
- copies: see evidence/MB-003/


## 3D view
![MB-008](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
