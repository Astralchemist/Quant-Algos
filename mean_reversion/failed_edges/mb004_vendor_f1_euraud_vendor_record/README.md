# MB-004 Vendor-F1-EURAUD vendor track record (copying the live account)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-004 Vendor-F1-EURAUD vendor track record (copying the live account): cumulative R over time. 1,848 trades, Jan 2019 to Nov 2026 (7.8 y).  Net +765.5 R as traded (vendor record).  Max drawdown -52.5 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ STRUCT, DECAY) |
| Market | EURAUD, AUDCAD |
| Horizon | Minutes: median hold 43 min, flat by about 04:00 server |
| Tested | 2026-11-02 (pull #1 profile); 2026-11-08 14:30 (pull #2 screen) |
| Pre-registered | partly: screen rules in `PULL_BRIEF.md` §2 (no sha256) |
| Configs / comparisons | 1 vendor account, 20+ screen checks |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public history (IronFX account <redacted>) · EURAUD/AUDCAD · 2019-01-22..2026-11-05 · per trade · 1,848 trades (pull #2), 600-trade sample (pull #1) · vendor live record |
| Latency design | Entries 22:00-23:59 server · median 43 min · market, TP ~4 / SL ~45 pips · s (thin-liquidity fills matter) |

## At a glance

Net of costs, for `Vendor-F1-EURAUD vendor trades (R = profit / median losing trade, account ccy)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 1,848 |
| Years tested | 7.787 |
| Net Profit | 125,400% |
| Compounding Annual Return | 150% |
| Drawdown | 43.08% |
| Sharpe Ratio | 2.255 |
| Sortino Ratio | 4.739 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 74.19% |
| Profit-Loss Ratio | 0.615 |
| Expectancy | 0.198 |
| Annual Standard Deviation | 42.88% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.414 |
| Profit factor | 1.77 |
| Calmar / MAR | 3.481 |
| Positive months (%) | 83.16 |
| Newey-West t, monthly | 5.247 |
| Deflated Sharpe | 0.999 |

## The claim
Vendor-F1-EURAUD is the best risk-adjusted system on MyFxBook: 7.8 years, +11.5 %/yr, 6.0 % max drawdown, PF 1.78 (`README.md` shortlist table).

## What it is about
It is a commercial EA (vf1_v4.0, <vendor site>) on a real IronFX account (`systems/Vendor-F1-EURAUD/spec.md`). It fades the night session on two AUD crosses with a 4-pip target and 45-pip stop. It is sold to retail traders who want low drawdown.

## How it was tested
- Pull #1: 600-trade sample profiled (`systems/Vendor-F1-EURAUD/spec.md`; `PERFORMANCE.md`).
- Pull #2: full history (1,848 trades) through `screen_pull2.py` hard checks (`pull2/screen.csv`).
- Rule reconstructions were tested separately: SC-001, DK-001 to DK-003, LN-001.

## Result
- Average trade 0.37 pips (MyFxBook pips, gross of commission and swap) (`pull2/screen.csv` avg_pips_all; `DATA_VALIDATION.md` D-14).
- Worst trade 11.71x the average loss; 57 grid adds (`pull2/screen.csv` worst_over_avg_loss, grid_adds).
- Our max DD 12.01 % vs MyFxBook's 6.03 % (`pull2/screen.csv` our_max_dd_pct, mfb_dd_pct).
- Verdict REJECT: worst_le_3x_avg_loss; avg_trade_ge_10_pips (`pull2/screen.csv` reject_reasons).
- Profit per month by thirds of the record: 346 / 419 / 186 (`pull2/screen.csv` profit_per_month_by_third).
- Last 30 days of pull #1 (2026-09-29..10-29): 15 trades, 53.3 % win, net -36.4 pips (`PERFORMANCE.md` line 11).
- Spec risk note: a win-rate drop to about 62 % turns it negative (`systems/Vendor-F1-EURAUD/spec.md`: Risk notes).

## Why it does not work
- Cost floor: 0.37 pips per trade before commission. IC's $7/lot is about 0.7-1.0 pip, so a follower nets below zero (inference; `research.py` uses 0.7 pip).
- Structure: the 4/45 payoff hides a fat tail (worst loss 11.7x average) and the real drawdown is twice the badge.
- Decay: the last third of the record earns about half the middle third, and the latest month lost.

## What would revive it
Nothing for a follower at retail costs; closed. The vendor's own broker may have lower costs, but that cannot be copied.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../../../failed_edges/_data/mfx/): [reruns](../../../failed_edges/_data/mfx/reruns/)
- [`mfx_p2_Vendor-F1-EURAUD`](../../../failed_edges/_data/mfx_p2_Vendor-F1-EURAUD/): [metrics](../../../failed_edges/_data/mfx_p2_Vendor-F1-EURAUD/metrics/), [models3d](../../../failed_edges/_data/mfx_p2_Vendor-F1-EURAUD/models3d/)
- [`mfx_Vendor-F1-EURAUD`](../../../failed_edges/_data/mfx_Vendor-F1-EURAUD/): [metrics](../../../failed_edges/_data/mfx_Vendor-F1-EURAUD/metrics/), [models3d](../../../failed_edges/_data/mfx_Vendor-F1-EURAUD/models3d/)

## Evidence
- ~/myfxbook-algos/systems/Vendor-F1-EURAUD/spec.md, observed_stats.json, trades.csv; ~/myfxbook-algos/PERFORMANCE.md; ~/myfxbook-algos/pull2/screen.csv; ~/myfxbook-algos/pull2/Vendor-F1-EURAUD/; ~/myfxbook-algos/pull2/Vendor-F1-EURAUD-update/trades_since_2026-10-29.csv
- page snapshot: ~/Development/opencode-systems/Vendor-F1-EURAUD/
- copies: evidence/MB-004/spec.md, evidence/MB-004/observed_stats.json, evidence/MB-004/PERFORMANCE.md


## 3D view
![MB-004](chart.png)

`cost_x_holding_meanR.png` from the 3D model of this study.
