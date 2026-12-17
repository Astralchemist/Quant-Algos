# FX-020 Z-score fade/follow mega sweep (with BE, TP, partial TP, trailing, regime gates)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-020 Z-score fade/follow mega sweep (with BE, TP, partial TP, trailing, regime gates): cumulative R over time. 430 trades, Jun 2007 to Oct 2025 (18.4 y).  Net -37.9 R, gross +16.2 R, costs 54.1 R.  Max drawdown -52.1 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST, SELECT) |
| Market | FX: 19 pairs |
| Horizon | Hours to days (holds such as 24 and 72 bars in `mega_sweep/score.out`: lines 18-27) |
| Tested | 2026-11-08 (sweep 11:50, sweep2 12:07 mtimes, RUNS.md: #29-#30); re-audited 2026-11-08 15:54 (RUNS.md: #39-#40) |
| Pre-registered | no prereg file. Frozen rules are written in `mega_sweep/CONCLUSIONS.md` (RUNS.md: #29) |
| Configs / comparisons | 61,236 (sweep) + 93,312 (sweep2), each with a random-direction twin (mega_sweep/CONCLUSIONS.md: Results table); x3 cost modes in the audit |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask · 19 FX pairs · 2007-2025 · H1 · per-config trade counts in gitignored `sweep_raw.npz` · discovery 2007-16 (rank), check 2017-25 (grade) |
| Latency design | H1 bar close · hours to days · market at next bar open · bar-close |

## At a glance

Net of costs, for `mega_zscore_sweep2 selected config {'L': 720.0, 'ez': 2.5, 'xz': 0.0, 'sl': 5.0, 'hold': 168.0, 'be': 1.0, 'tp': 0.0, 'ptp': 0.0, 'trail': 1.0, 'gate': 1.0, 'dir': -1.0}`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 430 |
| Years tested | 19 |
| Net Profit | -33.28% |
| Compounding Annual Return | -2.108% |
| Drawdown | 41.68% |
| Sharpe Ratio | -0.337 |
| Sortino Ratio | -0.496 |
| Probabilistic Sharpe Ratio | 8.532% |
| Win Rate | 45.81% |
| Profit-Loss Ratio | 0.974 |
| Expectancy | -0.096 |
| Annual Standard Deviation | 5.914% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.088 |
| Profit factor | 0.823 |
| Calmar / MAR | -0.051 |
| Positive months (%) | 31.14 |
| Newey-West t, monthly | -1.57 |
| Deflated Sharpe | 1.9e-163 |
| Probability of backtest overfitting | 7.8e-05 |

## The claim
Some combination of z-score lookback, entry and exit level, stop, hold, breakeven, take-profit, partial TP, trailing stop and regime gate gives a steady FX edge.

## What it is about
A brute-force parameter search over the most common retail indicator idea: buy stretched-down prices, sell stretched-up ones, or follow them. It was the "last big search" before changing the kind of edge.

## How it was tested
- `mega_sweep/sweep.py` + `score.py`, `sweep2.py` + `score_any.py`.
- Worst-case costs: 2x spread or raw Dukascopy spread, 2x commission, 0.5 pip slippage per side, 2x swap with credits removed (mega_sweep/CONCLUSIONS.md: Setup).
- Rank on 2007-16, grade on 2017-25, must also profit in GFC, SNB/CNY 2015, COVID and 2022 hikes (mega_sweep/CONCLUSIONS.md: Setup).
- Null: the same grid with random direction, seed 777.
- Protocol audit: gross / observed-spread / prior cost modes, scrambled dates, planted-edge power, Newey-West + Bonferroni (PROTOCOL_REPORT.md: "Inputs and alignment").

## Result
- 0 survivors in both sweeps (mega_sweep/CONCLUSIONS.md: Results table, rows 1-2).
- REAL passed stage 1 in 12 configs; the random-direction NULL passed it in 192 (`mega_sweep/score.out`: lines 3-4).
- sweep2: ">25 trades/yr = 0% positive"; "~-0.11 R/trade = cost" (mega_sweep/CONCLUSIONS.md: Results table). Band 25-100 trades/yr: 0.000% positive (`mega_sweep/score_any.out`: line 10).
- Audit, gross mode: real survivors 1,693 vs scrambled-dates median 1,166 and max 3,750 (`protocol_2026-11-08/audit.out`: lines 13, 20).
- Discovery winners reverse: Spearman(disc, check) real -0.072 vs null +0.103 (`protocol_2026-11-08/audit.out`: lines 17-18).
- Top-1% gross-discovery configs graded 2017-25 gross: -0.0001 R/trade (sweep), +0.0029 (sweep2) (`protocol_2026-11-08/breakeven2.out`: lines 1, 5).
- Prior cost per trade, median: 0.1252 R (`protocol_2026-11-08/audit.out`: line 144).
- Power at prior cost: a planted +0.05 R/trade edge is found 53% (sweep) and 30% (sweep2) of the time (PROTOCOL_REPORT.md: Power table).

## Why it does not work
- No signal. The selected configs earn about zero gross out of sample (-0.0001 R per trade).
- Cost then decides. Each trade pays about 0.10-0.13 R, in both directions.
- What looks good is selection. Real survivors (1,693) sit inside the scrambled-dates range (median 1,166, max 3,750).
- Caveat: effects of 0.05 R per trade or less are mostly undetectable one config at a time (PROTOCOL_REPORT.md: Power, "Reading").

## What would revive it
Nothing from more parameters. "Change the kind of edge, not the parameters" (mega_sweep/CONCLUSIONS.md: line 4).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)
- [`mega_zscore`](../../../failed_edges/_data/mega_zscore/): [reruns](../../../failed_edges/_data/mega_zscore/reruns/), [models3d](../../../failed_edges/_data/mega_zscore/models3d/)
- [`mega_zscore_sweep2`](../../../failed_edges/_data/mega_zscore_sweep2/): [metrics](../../../failed_edges/_data/mega_zscore_sweep2/metrics/), [reruns](../../../failed_edges/_data/mega_zscore_sweep2/reruns/), [models3d](../../../failed_edges/_data/mega_zscore_sweep2/models3d/)

## Evidence
- ~/Development/algo-scan/mega_sweep/ (CONCLUSIONS.md, sweep.py, sweep2.py, score.out, score_any.out, sweep.log, sweep2.log)
- ~/Development/algo-scan/protocol_2026-11-08/ (audit.out, breakeven2.out, PROTOCOL_REPORT.md)
- copies under [evidence/](evidence/)


## 3D view
![FX-020](chart.png)

`surface_cost.png` from the 3D model of this study.
