# FX-025 Mega-combo of top picks with risk overlays

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-025 Mega-combo of top picks with risk overlays: cumulative R over time. 4,488 trades, Jan 2011 to Dec 2025 (15.0 y).  Net -35.4 R as traded (vendor record).  Max drawdown -87.7 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: 19 pairs (weekly MR 19 pairs + night fade 4 pairs in `mega_combo.py`) |
| Horizon | Hours to days; overlays act daily or monthly |
| Tested | 2026-11-08 (12:24 mtime, RUNS.md: #33) |
| Pre-registered | no ("EXPLORATORY per docstring", RUNS.md: #33) |
| Configs / comparisons | 6 real + 6 null combos (`mega_sweep/score_any.out`: MEGA COMBO table); 8 rows in `mega_sweep/combo_base.csv` |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 and M1 · 19 FX pairs · 2007-2025 (score_any) and 2011-2025 (`mega_combo.py`: Y0, Y1) · H1 · n not recorded · picked on 2007-16, graded 2017-25 |
| Latency design | H1 bar close · hours to days · market · bar-close |

## At a glance

Net of costs, for `+ drawdown brake (full stack) (base cost)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 15 |
| Net Profit | -7.055% |
| Compounding Annual Return | -0.486% |
| Drawdown | 12.12% |
| Sharpe Ratio | -0.24 |
| Sortino Ratio | -0.305 |
| Probabilistic Sharpe Ratio | 17.21% |
| Annual Standard Deviation | 1.951% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | -0.04 |
| Positive months (%) | 40 |
| Newey-West t, monthly | -0.992 |
| Deflated Sharpe | 0.00038 |

## The claim
Combining the best picks and adding risk overlays (inverse-vol weights, vol targeting, equity-curve filter, drawdown brake) turns weak parts into a profitable book.

## What it is about
Portfolio "risk overlays" are standard in CTA and retail portfolio advice. The hope is that risk control rescues thin strategies.

## How it was tested
- `score_any.py` MEGA COMBO: top 5/20/50 picked on 2007-16, graded on 2017-25, real vs null (`mega_sweep/score_any.out`: line 66).
- `mega_sweep/mega_combo.py`: weekly MR + night fade with overlays fixed up front (`mega_combo.py`: docstring).

## Result
- Real combos 2017-25: -0.908 (top5 raw) to +0.234 (top50 raw) R/yr; with overlays -0.301 to -0.432 (`mega_sweep/score_any.out`: lines 68-73).
- Null combos: -1.044 to -2.315 R/yr (`mega_sweep/score_any.out`: lines 74-79).
- `mega_combo.py`: weekly MR alone -25.6 R/yr, maxDD 439.9 R. Full overlay stack -0.94 R/yr, maxDD 27.9 R (`mega_sweep/combo_base.csv`: rows "weekly_MR alone", "+ drawdown brake").
- "The overlays cut drawdown ~60% but don't turn it profitable" (mega_sweep/CONCLUSIONS.md: Results table).
- Steelman: real beat null "in all 6 rows by ~0.5-1.4 R/yr" (PROTOCOL_REPORT.md: Steelman).

## Why it does not work
- Overlays control the size of losses, not their sign. The best overlay row is still -0.30 R per year.
- The parts have about zero gross edge (FX-020), so a mix of them has none either.

## What would revive it
Components with positive out-of-sample net means; closed for these.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_combo`](../../../failed_edges/_data/mega_combo/): [metrics](../../../failed_edges/_data/mega_combo/metrics/), [reruns](../../../failed_edges/_data/mega_combo/reruns/), [models3d](../../../failed_edges/_data/mega_combo/models3d/)
- [`mega_combo_exits`](../../../failed_edges/_data/mega_combo_exits/): [models3d](../../../failed_edges/_data/mega_combo_exits/models3d/)
- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)

## Evidence
- ~/Development/algo-scan/mega_sweep/score_any.out, mega_combo.py, combo_base.csv, combo_stress.csv
- copies under [evidence/](evidence/)


## 3D view
![FX-025](chart.png)

`surface_cost.png` from the 3D model of this study.
