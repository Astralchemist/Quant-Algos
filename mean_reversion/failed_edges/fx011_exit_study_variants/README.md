# FX-011 Exit study: partial TP, breakeven, trailing, fixed TP on the weekly MR

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-011 Exit study: partial TP, breakeven, trailing, fixed TP on the weekly MR: cumulative R over time. 2,297 trades, Jan 2011 to Dec 2025 (15.0 y).  Net +142.3 R, gross +228.7 R, costs 86.4 R.  Max drawdown -31.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: GBPCAD, EURCAD, AUDCAD |
| Horizon | 36-48 H1 bars |
| Tested | 2026-11-06 (06:05 file mtime, RUNS.md: #16) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 450 exit variants (AGENT_NOTES.md: line 52) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 3 CAD crosses · 2006-2025 (fit / validation / test columns) · H1 · ~2,527 trades per variant (`results/exit_study.log`: column `n`) · in-sample (pairs already used to pick the rule) |
| Latency design | H1 bar close · up to 36-48 h · market exits, TP and stop orders · bar-close |

## At a glance

Net of costs, for `weekly_mr_base selected (168/2.5/0.1/3.5/36), NET`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 2,297 |
| Years tested | 15 |
| Net Profit | 32.33% |
| Compounding Annual Return | 1.885% |
| Drawdown | 5.916% |
| Sharpe Ratio | 0.689 |
| Sortino Ratio | 1.119 |
| Probabilistic Sharpe Ratio | 99.51% |
| Win Rate | 50.59% |
| Profit-Loss Ratio | 1.133 |
| Expectancy | 0.079 |
| Annual Standard Deviation | 2.754% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.062 |
| Profit factor | 1.159 |
| Calmar / MAR | 0.319 |
| Positive months (%) | 58.89 |
| Newey-West t, monthly | 2.793 |
| Deflated Sharpe | 2.1e-08 |
| Probability of backtest overfitting | 0.019 |

## The claim
A better exit (partial profit at 1R, move to breakeven, trailing stop, fixed take-profit) raises the weekly MR's return or Sharpe.

## What it is about
Exit tuning is a standard retail tip: "let winners run, cut losers, take partials". It is aimed at traders who hope to rescue a thin entry by managing the trade.

## How it was tested
- `code/exit_study.py` on the weekly MR entries of FX-007: exit z x hold x partial x breakeven x trail x TP grid (`results/exit_study.log`: header line 7).
- CORRECTION_2026-11-06.md says `exit_study.py` was "already in correct units" (CORRECTION_2026-11-06.md: Bugs, item 1).

## Result
- "Exit study (450 variants): no exit beats base. Partial 1R cuts DD 5.0->2.9 but return 2.43->2.12. Fixed TP/trailing within noise." (AGENT_NOTES.md: lines 52-54).
- Top of the table: base exit (exit z 0.10, hold 36, no partial, TP 0) mean 0.0911, Sharpe 0.969. The same with TP 3.0: mean 0.0912, Sharpe 0.975 (`results/exit_study.log`: rows "72" and "74").
- Partial 1R: mean 0.0773, Sharpe 0.920 (`results/exit_study.log`: row "90").
- The rebuilt true-R exit study agreed: "no exit beats base, and 2x cost is already t~0.86" (AGENT_NOTES.md: reply of 08:35, "Accepted").
- The later 93,312-config sweep found the same: "BE, trail and partial TP make no difference" (mega_sweep/CONCLUSIONS.md: Results table, row 2).

## Why it does not work
- Exits reshape the losses but do not add signal. The best variant moved Sharpe from 0.969 to 0.975.
- The underlying entry later failed its holdout (FX-007), so there was no edge to manage.

## What would revive it
Nothing; closed. "Breakeven, take-profit, trailing stops and overlays change the shape of the losses, not the sign" (mega_sweep/CONCLUSIONS.md: "Why it fails").

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)
- [`weekly_mr_base`](../../../failed_edges/_data/weekly_mr_base/): [metrics](../../../failed_edges/_data/weekly_mr_base/metrics/), [reruns](../../../failed_edges/_data/weekly_mr_base/reruns/), [models3d](../../../failed_edges/_data/weekly_mr_base/models3d/)

## Evidence
- ~/Development/algo-scan/`code/exit_study.py`, `results/exit_study.log`, `results/exit_study.csv`, AGENT_NOTES.md
- copies under [evidence/](evidence/)


## 3D view
![FX-011](chart.png)

`cost_x_entryz_meanR.png` from the 3D model of this study.
