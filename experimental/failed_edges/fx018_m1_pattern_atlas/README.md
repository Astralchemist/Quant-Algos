# FX-018 M1 pattern atlas (SEASON, MOVE, BREAK, VOLX, GAP, TRI)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-018 M1 pattern atlas (SEASON, MOVE, BREAK, VOLX, GAP, TRI): DEAD; failure mode COST (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ SELECT) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD |
| Horizon | 5, 15, 60, 240 minutes |
| Tested | 2026-11-06 (07:51-07:55 file mtimes, RUNS.md: #21) |
| Pre-registered | partly: `atlas/PLAN.md` "fixed 2026-11-06, before running", not hashed (RUNS.md: #21) |
| Configs / comparisons | 4,392 tests (`atlas/atlas.out`: line 1) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 bid/ask · 5 FX pairs · discovery 2011-18, validation 2019-22, test 2023-25 · M1 · e.g. 75,107 discovery trades for the best BREAK 5-min cell (`atlas/atlas.out`: line 12) · discovery in-sample, then out-of-sample |
| Latency design | M1 close · 5-240 min · market at next-minute open · s (seconds matter for minute entries; inference) |

## At a glance

Net of costs, for `atlas best discovery key: SEASON 675 240 fade EURCAD (period-level, R = 10 pips)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 15 |
| Net Profit | -15% |
| Compounding Annual Return | -1.077% |
| Drawdown | 99.4% |
| Sharpe Ratio | 0.257 |
| Sortino Ratio | 0.407 |
| Probabilistic Sharpe Ratio | 84.16% |
| Annual Standard Deviation | 54.89% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | -0.011 |
| Positive months (%) | 45.56 |
| Newey-West t, monthly | 0.914 |
| Deflated Sharpe | 0 |
| Probability of backtest overfitting | 0 |

## The claim
Some minute-scale pattern beats IC retail costs: a time-of-day slot (SEASON), a big move (MOVE), a range break (BREAK), a volatility burst (VOLX), the week-open gap (GAP), or a EURAUD triangle deviation (TRI).

## What it is about
A broad search for scalping edges, the kind retail scalping EAs claim. It was built to answer "is there any intraday edge after costs?" (AGENT_NOTES_CLAUDE.md: section 3).

## How it was tested
- `atlas/atlas.py`. Costs: IC 2026 median spread at entry and exit minute + $7/lot (~0.98 pip) + 0.3 pip slippage (`atlas/PLAN.md`: lines 4-6).
- Gates: discovery net > 0 with day-clustered t >= 3.0 and >= 200 trades; validation t >= 1.5; test t >= 1.0 (`atlas/PLAN.md`: Gates).
- Gross edge vs cost reported per family and horizon.

## Result
- "tests 4392 expected false at t>=3: ~6"; "discovery pass 4 validation pass 0 test pass 0" (`atlas/atlas.out`: lines 1-2).
- The 4 discovery passes were SEASON 11:00-11:15 4-hour fades on EURCAD/EURAUD. Test net -2.28 to -3.37 pips, test t -2.59 to -3.39 (`atlas/atlas.out`: lines 6-9).
- Best gross vs cost, discovery (`atlas/atlas.out`: lines 12-35):

| Family | 5 min gross / cost (pips) | 15 min | 60 min | 240 min |
|---|---|---|---|---|
| BREAK | 0.35 / 1.59 | 0.67 / 1.59 | 1.05 / 1.59 | 1.68 / 1.59 |
| MOVE | 1.17 / 1.72 | 1.51 / 1.76 | 4.14 / 1.73 | 5.45 / 1.60 |
| SEASON | 0.60 / 1.68 | 1.26 / 1.58 | 2.08 / 12.40 | 4.48 / 1.60 |
| VOLX | 0.49 / 1.92 | 0.62 / 1.94 | 1.37 / 1.98 | 1.24 / 2.05 |
| GAP | 3.33 / 14.39 | 7.91 / 13.75 | 9.39 / 8.72 | 13.41 / 8.20 |
| TRI | 0.46 / 10.59 | 0.48 / 9.44 | 0.67 / 5.73 | 0.44 / 3.98 |

- Share of patterns with gross > cost at 5 and 15 min: 0.0% in every family (`atlas/atlas.out`: lines 12-35).
- GAP, TRI and SEASON-00:00 costs are rollover spreads, "so ignore those cost figures" (AGENT_NOTES_CLAUDE.md: section 5).
- Gross edge persists: corr(discovery gross, later gross) +0.68/+0.46 at 5 min, falling to ~0 at 240 min (AGENT_NOTES_CLAUDE.md: section 6).

## Why it does not work
- Cost floor. At 5-15 minutes the best gross edge is 0.35-1.51 pips against 1.58-1.94 pips of cost.
- "The cost floor, not the signal search, is binding" (AGENT_NOTES_CLAUDE.md: section 5).
- Where gross beats cost (60-240 min), it does not hold out of sample: 4 discovery passes, fewer than the ~6 expected by chance, all negative in test.

## What would revive it
All-in cost below ~0.5 pip per round trip (AGENT_NOTES_CLAUDE.md: section 6). FX-038 and FX-039 test the same idea again.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`atlas_m1`](../../../failed_edges/_data/atlas_m1/): [metrics](../../../failed_edges/_data/atlas_m1/metrics/), [reruns](../../../failed_edges/_data/atlas_m1/reruns/), [models3d](../../../failed_edges/_data/atlas_m1/models3d/)

## Evidence
- ~/Development/algo-scan/atlas/PLAN.md, `atlas/atlas.py`, `atlas/atlas.out` (`atlas_keys.csv` 1.2 MB, not copied)
- copies under [evidence/](evidence/)


## 3D view
![FX-018](chart.png)

`move_lookback_x_horizon_testnet_fade.png` from the 3D model of this study.
