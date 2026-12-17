# SC-001 Vendor-F1-EURAUD night fade ("fade the last move") on IC Markets ticks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="SC-001 Vendor-F1-EURAUD night fade ('fade the last move') on IC Markets ticks: cumulative R over time. 587 trades, Jan 2025 to Oct 2026 (1.8 y).  Net +7.9 R, gross +19.1 R, costs 11.2 R.  Max drawdown -3.5 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ SELECT, POWER) |
| Market | FX crosses: EURAUD, AUDCAD, GBPCAD, USDCAD, EURCAD, EURGBP, EURUSD, NZDCAD |
| Horizon | Entry 23:00 server, exit by TP/SL or 01:00-04:00 server |
| Tested | 2026-11-02 08:48-09:12 |
| Pre-registered | no (exploratory grid search, fit/test split) |
| Configs / comparisons | Bar screens: 2160 rows (`grid_results.csv`), 240 rows (`momo_results.csv`); tick grid 25,920 rows (`tick_grid.csv`) |
| Source repo | ~/vendor-F1-research |
| Sample data | IC Markets MT5 · 8 FX crosses · bars 2025-01..2026-11, ticks 2026-01..2026-10 · M1 bars (screen) and bid/ask ticks · 52-102 fit nights and 70 test nights per pair · fit Jan-Jun 2026 / test Jul-Oct 2026 (now seen) |
| Latency design | Decision at 23:00 server (lookback 30-120 min) · minutes to hours · market entry, TP/SL resting · s (tick replay, no latency model recorded) |

## At a glance

Net of costs, for `vendor-F1-research main {'entry': '1375', 'range': 'prev', 'zone': '0.3', 'dir': 'fade', 'max_spread': 'nan', 'min_range': 'nan'}`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 587 |
| Years tested | 1.81 |
| Net Profit | 8.137% |
| Compounding Annual Return | 4.416% |
| Drawdown | 3.536% |
| Sharpe Ratio | 1.188 |
| Sortino Ratio | 1.954 |
| Probabilistic Sharpe Ratio | 90.89% |
| Win Rate | 85.86% |
| Profit-Loss Ratio | 0.21 |
| Expectancy | 0.039 |
| Annual Standard Deviation | 3.638% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.013 |
| Profit factor | 1.274 |
| Calmar / MAR | 1.249 |
| Positive months (%) | 68.18 |
| Newey-West t, monthly | 1.628 |
| Deflated Sharpe | 0.726 |
| Probability of backtest overfitting | 0.192 |

## The claim
The Vendor-F1-EURAUD vendor fades the move of the last hour at 23:00. Copying that at IC Markets costs should make a small, steady profit.

## What it is about
Vendor-F1-EURAUD is a 7.8-year real MyFxBook account with 6 % drawdown (`~/myfxbook-algos/README.md`). The first guess was a prior-day range fade. The vendor's 2026 side is opposite the prior-60-minute return in 88 % of trades, against 59 % for the range rule (`research_momo.py` docstring). So the rule became "fade the last N minutes". It is a night scalp for retail EA traders.

## How it was tested
- `research.py`: M1-bar screen of range-fade rules, commission 0.7 pip, "screening only" (docstring).
- `research_momo.py`: same bars, "fade the last N minutes if the move is at least X pips".
- `sim_ticks.py`: real IC bid/ask night ticks, $7/lot commission, swap from `tick_specs.csv` (`DATA_VALIDATION.md` D-7).
- Grid: lookback 30-120 min, min move 3-12, max move, max spread, TP 3-6, SL 10-45, exit 1-4 h (`sim_ticks.py`).
- Every config sized to a 3 % closed-trade drawdown on fit, then checked on test (`sim_ticks.py` docstring).
- No random-direction null and no multiple-testing control (`DATA_VALIDATION.md` D-12).
- No verdict was written by the run (`RUNS.md`: "No run in this directory wrote a verdict").

## Result
- Tick grid: 4392 of 25,920 configs profitable on fit; 903 of those also profitable on test (counted from `tick_grid.csv` columns fit_ret_pct, test_ret_pct).
- Median test annualised return per pair, all negative: USDCAD -6.41 %, EURUSD -7.63 %, AUDCAD -7.89 %, EURGBP -7.96 %, EURAUD -8.31 %, EURCAD -8.34 %, GBPCAD -8.34 %, NZDCAD -8.79 % (computed from `tick_grid.csv` test_ann_ret_pct).
- EURGBP and NZDCAD: 0 configs profitable on fit (counted from `tick_grid.csv`).
- Test sample per config is small, e.g. 39 test trades (`tick_grid.csv` row 2).
- Momo bar screen: 118 of 240 rows net positive; 81 positive in both 2025 and 2026 (counted from `momo_results.csv`).
- Cost arithmetic on the same rule over 2011-2025: +1.32 pips/trade after spread; commission ~1.0 + swap ~0.3 pip consume it (`~/duka/PREREGISTERED_cost_variants.md`: Context).

## Why it does not work
- Cost floor: the rule's gross after spread (~1.3 pips) equals IC's commission plus swap (~1.3 pips).
- Selection: about 1 in 5 fit-winners stays positive on 4 test months, near what chance would give (inference).
- Power: 70 test nights per pair cannot separate a 0.1-pip edge from zero (inference).
- The later multi-year and pre-registered tests (DK-001 to DK-003) confirm the cost floor.

## What would revive it
Nothing at IC Markets costs; closed. See DK-003 for the break-even commission ($3.43/lot on the 2006-2010 holdout).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`vf1_momo`](../../../failed_edges/_data/vf1_momo/): [metrics](../../../failed_edges/_data/vf1_momo/metrics/), [models3d](../../../failed_edges/_data/vf1_momo/models3d/)
- [`vendor-F1-research`](../../../failed_edges/_data/vendor-F1-research/): [metrics](../../../failed_edges/_data/vendor-F1-research/metrics/), [reruns](../../../failed_edges/_data/vendor-F1-research/reruns/), [models3d](../../../failed_edges/_data/vendor-F1-research/models3d/)
- [`vf1_tick_grid`](../../../failed_edges/_data/vf1_tick_grid/): [metrics](../../../failed_edges/_data/vf1_tick_grid/metrics/), [models3d](../../../failed_edges/_data/vf1_tick_grid/models3d/)

## Evidence
- ~/vendor-F1-research/research.py, research_momo.py, sim_ticks.py, grid_results.csv, momo_results.csv, tick_grid.csv (6.2 MB, not copied), run.out, sim.out, sim.err, RUNS.md, DATA_VALIDATION.md
- ~/duka/PREREGISTERED_cost_variants.md (cost arithmetic)
- copies: evidence/SC-001/grid_results.csv, evidence/SC-001/momo_results.csv, evidence/SC-001/sim.err, evidence/SC-001/RUNS.md


## 3D view
![SC-001](chart.png)

`cost_x_zone_meanR.png` from the 3D model of this study.
