# FX-029 "Pockets": run each algo only while its own last 12 months were positive

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-029 'Pockets': run each algo only while its own last 12 months were positive: DEAD; failure mode NOSIG (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ SELECT) |
| Market | FX: 19 pairs (all mega-sweep configs) |
| Horizon | Monthly on/off switch |
| Tested | 2026-11-08 16:09 (RUNS.md: #43) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_pockets.md`, sha256 a58d7343b196ab42eaf53a12c786993ed63ec6792b0b07dfd97343ffd1dc14b6). Disclosed: check years already seen as summaries |
| Configs / comparisons | 163,206 configs x 2 judged cost modes (`protocol_2026-11-08/pockets.out`: lines 9, 15) |
| Source repo | ~/Development/algo-scan |
| Sample data | Mega-sweep monthly R series · 19 FX pairs · 2007-2025, measured 2017-25 · H1 · 163,206 configs · seen data (prereg disclosure) |
| Latency design | Month end · one month · switch on/off · none |

## At a glance

Net of costs, for `portfolio data K=20 real CHECK 2017-25`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/portfolio_metrics.md](metrics/portfolio_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 9 |
| Net Profit | -58.71% |
| Compounding Annual Return | -9.36% |
| Drawdown | 59.45% |
| Sharpe Ratio | -0.786 |
| Sortino Ratio | -0.943 |
| Probabilistic Sharpe Ratio | 0.979% |
| Annual Standard Deviation | 11.59% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | -0.157 |
| Positive months (%) | 36.11 |
| Newey-West t, monthly | -2.392 |

## The claim
Each algo has "pockets" where it works. Keeping it on only after a positive trailing year cuts the bleeding and leaves winners (prereg: "Question").

## What it is about
Equity-curve trading: "turn the system off when it is losing". It is common retail and prop-firm advice.

## How it was tested
- Trade month m only if the sum of months m-12..m-1 is > 0 (prereg: "Rule").
- Controls: the same switch on scrambled month orders (20 draws) and on random-direction twins (prereg: "Controls").
- Pass: median switched monthly R > 0, share positive > scrambled 95th percentile, and > null (prereg: "PASS").

## Result
- Data mode: share positive 13.9% switched vs 11.6% always-on; scrambled median 14.2%, 95th 19.5%; median monthly R -0.1933; on 25% of the time (`protocol_2026-11-08/pockets.out`: lines 10-13).
- Prior mode: 3.6% vs scrambled 95th 5.5%; on 6% of the time (`protocol_2026-11-08/pockets.out`: lines 16-19).
- FAIL in both judged modes (`protocol_2026-11-08/pockets.out`: lines 13, 19).

## Why it does not work
- Good stretches do not persist beyond chance. Switching on real months (13.9%) did no better than on scrambled months (14.2%).
- It cuts losses only by keeping losing configs off most of the time (on 6-25%).

## What would revive it
"a switch whose positive share beats the scrambled 95th percentile on fresh 2026+ data" (PROTOCOL_REPORT.md: pockets section).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`protocol_pockets_portfolio`](../../../failed_edges/_data/protocol_pockets_portfolio/): [metrics](../../../failed_edges/_data/protocol_pockets_portfolio/metrics/), [reruns](../../../failed_edges/_data/protocol_pockets_portfolio/reruns/), [models3d](../../../failed_edges/_data/protocol_pockets_portfolio/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_pockets.md, pockets.sha256, pockets.py, pockets.out
- copies under [evidence/](evidence/)


## 3D view
![FX-029](chart.png)

`surface_portfolio_cost.png` from the 3D model of this study.
