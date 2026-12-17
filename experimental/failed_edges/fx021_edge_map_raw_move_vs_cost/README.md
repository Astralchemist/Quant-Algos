# FX-021 Edge map: raw move vs worst-case cost (306 signal x horizon cells)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-021 Edge map: raw move vs worst-case cost (306 signal x horizon cells): cumulative R over time. 11,188 trades, Jan 2007 to Dec 2025 (19.0 y).  Net -6,452.4 R, gross +4,735.6 R, costs 11,188.0 R.  Max drawdown -6,660.3 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | FX: 19 pairs |
| Horizon | 1-168 h |
| Tested | 2026-11-08 (12:10 mtime, RUNS.md: #34); data-mode re-run in the protocol (RUNS.md: #38) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 306 cells (`mega_sweep/edge_map.out`: line 2) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · e.g. 588.84 signals/yr for the top cell (`mega_sweep/edge_map.out`: line 6) · discovery 2007-16, check 2017-25 |
| Latency design | H1 bar close · 1, 4, 12, 24, 72 or 168 h · market · bar-close |

## At a glance

Net of costs, for `edge map cell 'zfade L24 z2.5' H=168h (best discovery edge/cost)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 11,188 |
| Years tested | 19 |
| Net Profit | -99.93% |
| Compounding Annual Return | -31.68% |
| Drawdown | 99.95% |
| Sharpe Ratio | -1.082 |
| Sortino Ratio | -1.208 |
| Probabilistic Sharpe Ratio | 0.00033% |
| Win Rate | 46.16% |
| Profit-Loss Ratio | 1.015 |
| Expectancy | -0.07 |
| Annual Standard Deviation | 31.37% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.577 |
| Profit factor | 0.87 |
| Calmar / MAR | -0.317 |
| Positive months (%) | 37.28 |
| Newey-West t, monthly | -4.933 |
| Deflated Sharpe | 0 |
| Probability of backtest overfitting | 0.054 |

## The claim
At least one simple signal (z fade, RSI fade, hour-follow, prior-day reversal, carry side) moves price by more than the cost of trading it.

## What it is about
A direct gross-edge-versus-cost check, before any rule tuning. It asks whether any common signal is worth a trade at all.

## How it was tested
- `mega_sweep/edge_map.py`. Edge/cost = 1.0 means the raw move exactly pays worst-case cost.
- Null: random direction; PASS needed edge/cost above the null 99th percentile in both periods (`mega_sweep/edge_map.out`: lines 2-4).

## Result
- "306 signal x horizon cells. null |edge/cost| 99th pct = 0.31. PASS = 0" (`mega_sweep/edge_map.out`: line 2).
- Best discovery edge/cost 0.68 (zfade L24 z2.5, 168 h); check 0.15; net -0.85 R per trade in check (`mega_sweep/edge_map.out`: line 6).
- Carry (positive swap side), 168 h: discovery 0.34, check -0.14 (`mega_sweep/edge_map.out`: line 22).
- "Best raw edge is ~0.5-0.7x worst-case cost" (mega_sweep/CONCLUSIONS.md: Results table).
- At observed spread only: "data mode 0 PASS, best discovery t 3.15" (PROTOCOL_REPORT.md: claim 8).

## Why it does not work
Cost floor. The best raw move pays only 0.68 of the worst-case cost, and only 0.15 in the check period.

## What would revive it
Nothing at retail cost. Even observed-spread-only mode has 0 PASS (PROTOCOL_REPORT.md: claim 8).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_edge_map`](../../../failed_edges/_data/mega_edge_map/): [metrics](../../../failed_edges/_data/mega_edge_map/metrics/), [reruns](../../../failed_edges/_data/mega_edge_map/reruns/), [models3d](../../../failed_edges/_data/mega_edge_map/models3d/)

## Evidence
- ~/Development/algo-scan/mega_sweep/edge_map.py, mega_sweep/edge_map.out, protocol_2026-11-08/prior/edge_map.out
- copies under [evidence/](evidence/)


## 3D view
![FX-021](chart.png)

`surface_cost.png` from the 3D model of this study.
