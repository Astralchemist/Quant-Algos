# MB-006 Vendor-G1-M30 vendor track record

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-006 Vendor-G1-M30 vendor track record: cumulative R over time. 746 trades, Feb 2023 to Nov 2026 (3.7 y).  Net +555.9 R as traded (vendor record).  Max drawdown -17.7 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (screen reject) |
| Failure mode | SELECT (+ STRUCT, DECAY) |
| Market | XAUUSD (inferred from the system name; not summarised in the screen) |
| Horizon | not recorded |
| Tested | 2026-11-08 14:30 UTC |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history · gold (inferred) · 2023-02-09..2026-11-04 · per trade · 746 trades · vendor live record, track record not verified |
| Latency design | not recorded · not recorded · not recorded · not recorded |

## At a glance

Net of costs, for `Vendor-G1-M30 vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 746 |
| Years tested | 3.72 |
| Net Profit | 19,720% |
| Compounding Annual Return | 314.5% |
| Drawdown | 16.87% |
| Sharpe Ratio | 1.88 |
| Sortino Ratio | 167.6 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 75.74% |
| Profit-Loss Ratio | 0.663 |
| Expectancy | 0.26 |
| Annual Standard Deviation | 77.15% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.745 |
| Profit factor | 6.464 |
| Calmar / MAR | 18.64 |
| Positive months (%) | 93.48 |
| Newey-West t, monthly | 2.211 |
| Deflated Sharpe | 0.985 |

## The claim
A 3.7-year real gold account with PF 6.46 and 93.5 % positive months is a strong system to copy.

## What it is about
It is another Vendor-G1's owner gold EA listing, on an Eightcap account (owner Vendor-G1's owner per `pull2/Vendor-G1-M30/page.html`). The owner also lists an old "Vendor-G1-grid" real account (`pull2/Vendor-G1-M30/owner.txt`). It belongs to the same family as Vendor-G1, whose reconstructions failed (DK-004 to DK-006, MB-001). It is aimed at retail gold EA buyers.

## How it was tested
Full history parsed and scored by `screen_pull2.py` against `PULL_BRIEF.md` §2.

## Result
- PF 6.46, win 75.7 %, 62.51 pips per trade, 93.5 % months positive (`pull2/screen.csv`).
- Track record not verified (`pull2/screen.csv` track_verified = False).
- Worst trade 5.9x the average loss (`pull2/screen.csv` worst_over_avg_loss).
- REJECT: real_and_verified; worst_le_3x_avg_loss (`pull2/screen.csv` reject_reasons).
- Profit per month by thirds: 320 / 318 / 5484 (`pull2/screen.csv`).

## Why it does not work
- Selection: the record is not verified, so it may be one survivor of several accounts.
- Concentration: the last third earns about 17x either earlier third, so most profit comes from one recent stretch (inference: 5484 / 320).
- Structure: a worst loss near 6x the average is a hidden tail.

## What would revive it
A verified record with steady profit across thirds and a worst loss under 3x average. Otherwise closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../../../failed_edges/_data/mfx/): [reruns](../../../failed_edges/_data/mfx/reruns/)
- [`mfx_p2_Vendor-G1-M30`](../../../failed_edges/_data/mfx_p2_Vendor-G1-M30/): [metrics](../../../failed_edges/_data/mfx_p2_Vendor-G1-M30/metrics/), [models3d](../../../failed_edges/_data/mfx_p2_Vendor-G1-M30/models3d/)

## Evidence
- ~/myfxbook-algos/pull2/Vendor-G1-M30/, ~/myfxbook-algos/pull2/screen.csv, ~/myfxbook-algos/pull2/SCREEN_RESULT_2026-11-08.md
- copies: see evidence/MB-003/


## 3D view
![MB-006](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
