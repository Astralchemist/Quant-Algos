# FX-031 Open search round 1: AUDCAD grid candidate

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-031 Open search round 1: AUDCAD grid candidate: cumulative R over time. 267 trades, Jan 2011 to Oct 2025 (14.8 y).  Net +5.6 R, gross +6.0 R, costs 0.3 R.  Max drawdown -0.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ STRUCT, POWER) |
| Market | FX: AUDCAD (search over 19 pairs) |
| Horizon | Up to 288 h per basket |
| Tested | 2026-11-08 16:37 (RUNS.md: #46) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_search.md`, sha256 7c48dc70987164d2456e6a7f132977ec526fd57d1ce6b34d411e18c4c44783e8) |
| Configs / comparisons | 20,000 real + 20,000 twins before stopping (`protocol_2026-11-08/search.log`: line 2) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1, observed spread · 19 FX pairs · 2007-2025 search; AUDCAD 2026-01-01..2026-11-02 holdout · H1 · 267 search trades, 21 holdout trades · search in-sample, 2026 sealed holdout (now used for AUDCAD) |
| Latency design | H1 bar close · up to 288 h · market legs 2.43 ATR apart, basket TP · bar-close |

## At a glance

Net of costs, for `search r1 candidate AUDCAD grid basket (data cost)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 267 |
| Years tested | 19 |
| Net Profit | 5.807% |
| Compounding Annual Return | 0.298% |
| Drawdown | 0.197% |
| Sharpe Ratio | 2.284 |
| Sortino Ratio | 6.741 |
| Probabilistic Sharpe Ratio | 100% |
| Win Rate | 99.63% |
| Profit-Loss Ratio | 0.111 |
| Expectancy | 0.107 |
| Annual Standard Deviation | 0.13% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.021 |
| Profit factor | 29.64 |
| Calmar / MAR | 1.509 |
| Positive months (%) | 56.14 |
| Newey-West t, monthly | 8.602 |
| Deflated Sharpe | 1 |

## The claim
A random search with an honest stopping rule finds a "ready algo" that then passes a sealed 2026 holdout (prereg: "Requested by the user").

## What it is about
An open-ended "run simulations until something works" search. It is how many retail backtest services sell strategies. Here it had a strict bar and a one-shot holdout.

## How it was tested
- Engines: z-score (Z) and RSI grid basket (G), random parameters (prereg: "Search space").
- Cost: observed Dukascopy spread only. No commission, slippage or swap ("optimistic and known") (prereg: "Data and costs").
- Bar = max(Bonferroni, largest null-twin t). Pass needs n >= 200 and both halves positive (prereg: "Stopping rule").
- Holdout: run once on 2026 bars; n < 30 is INCONCLUSIVE (prereg: "Holdout").

## Result
- Batch 1: bar 8.23 (Bonferroni 4.56, null max 8.23); best real t +8.62, one pass (`protocol_2026-11-08/search.log`: line 2).
- Candidate: AUDCAD grid, 267 trades, +0.021 R/trade, t 8.62 (`protocol_2026-11-08/search/CANDIDATE.json`).
- 2026 holdout: 21 trades, mean R -0.0276, t -0.57. "VERDICT: INCONCLUSIVE (n < 30)" (`protocol_2026-11-08/search/HOLDOUT_RESULT.txt`: lines 4, 6).
- January had one -0.9 R loss after ten small wins (`protocol_2026-11-08/search/HOLDOUT_RESULT.txt`: line 5).
- Claim "the search found a ready algo": "Contradicted for this candidate. Confidence 80" (PROTOCOL_REPORT.md: open search section).

## Why it does not work
- No direction. Its own random-direction twin scored almost as well (t 8.23 vs 8.62).
- Structure inflates the t: a small target with a huge stop makes losses rare, not the edge real.
- Swap was not charged, although legs were held for days.
- The holdout had too few trades (21) to pass, and leaned negative (t -0.57).

## What would revive it
Nothing for this candidate. Round 2 (FX-032) required beating the own twin and found nothing.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_grid_search_r1`](../../../failed_edges/_data/mega_grid_search_r1/): [metrics](../../../failed_edges/_data/mega_grid_search_r1/metrics/), [reruns](../../../failed_edges/_data/mega_grid_search_r1/reruns/), [models3d](../../../failed_edges/_data/mega_grid_search_r1/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_search.md, search.sha256, search.py, holdout_2026.py, search.log, search/CANDIDATE.json, search/HOLDOUT_RESULT.txt
- copies under [evidence/](evidence/)


## 3D view
![FX-031](chart.png)

`surface_cost.png` from the 3D model of this study.
