# FX-012 Confluence add-ons to the weekly MR (trend filter, candles, S/R, weekday, side)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-012 Confluence add-ons to the weekly MR (trend filter, candles, S/R, weekday, side): cumulative R over time. 2,297 trades, Jan 2011 to Dec 2025 (15.0 y).  Net +142.3 R, gross +228.7 R, costs 86.4 R.  Max drawdown -31.2 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | SELECT (+ NOSIG) |
| Market | FX: GBPCAD, EURCAD, AUDCAD |
| Horizon | Up to 36 H1 bars |
| Tested | 2026-11-06 (06:14 file mtime, RUNS.md: #17) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | "~170 conditions" (ENVIRONMENT.md: "Confluences tested") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 3 CAD crosses · 20 years to 2026 · H1 · base 2,534 trades; "Thursday ... only 397 trades" (ENVIRONMENT.md) · in-sample |
| Latency design | H1 bar close · up to 36 h · market at next bar open · bar-close |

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
Adding a filter (trend direction, candle pattern, fresh D1 S/R, weekday, long-only, volatility) improves the weekly MR.

## What it is about
Stacking "confluences" is common retail advice: only take the trade when several signs agree. It is aimed at discretionary traders turning a checklist into rules.

## How it was tested
- `code/env_scan.py`: ~170 bucketed conditions across volatility, z size, prior moves, EMA distance, D1 S/R, candle body and wicks, gaps, weekday, hour and side (ENVIRONMENT.md: "Confluences tested").
- Figures carry the CORRECTED banner: R values are overstated about 3.5x (ENVIRONMENT.md: banner). Sharpe ratios do not depend on units, but swap sign does affect them (inference).

## Result
- "Most did not survive after the core" (ENVIRONMENT.md: "Confluences tested").
- "trend filters | negative validation" (ENVIRONMENT.md: add-on table). Also "Trend filters (daily/weekly) on MR: negative validation" (AGENT_NOTES.md: line 50).
- "Candle patterns, gaps, EMA distance, S/R, day-of-week: no Sharpe gain on top of the high-vol core" (AGENT_NOTES.md: lines 51-52).
- body >= 0.70: "mean up, Sharpe down (0.92)"; long-only Sharpe 1.13; "Thursday | strong but only 397 trades"; fresh S/R "higher mean, lower Sharpe" (ENVIRONMENT.md: add-on table).
- The one kept add-on, ATR/price >= 0.12%, failed on 16 fresh pairs: V2 -0.029 R, t -3.63 (`holdout_mp/mp_holdout.out`: line 38).

## Why it does not work
- Selection. The add-ons were picked from ~170 conditions on the same data that chose the base rule.
- The only survivor, the ATR gate, lost money out of sample (-0.029 R per trade).
- The base rule had no edge on fresh pairs, so filters had nothing to sharpen (FX-007).

## What would revive it
Nothing; closed. A filter needs a base rule that works out of sample first.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)
- [`weekly_mr_base`](../../../failed_edges/_data/weekly_mr_base/): [metrics](../../../failed_edges/_data/weekly_mr_base/metrics/), [reruns](../../../failed_edges/_data/weekly_mr_base/reruns/), [models3d](../../../failed_edges/_data/weekly_mr_base/models3d/)

## Evidence
- ~/Development/algo-scan/ENVIRONMENT.md, `code/env_scan.py`, `results/env_scan.csv`, `results/pattern_trades.csv`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Trend filter (SMA 1000) and Thursday add-ons: -0.06% / +4.31%, DSR max 0.101 / 0.060. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-012](chart.png)

`year_x_lookback_netR.png` from the 3D model of this study.
