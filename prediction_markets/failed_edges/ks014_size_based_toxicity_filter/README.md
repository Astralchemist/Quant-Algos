# KS-014 Size-based toxicity filter (large prints are informed)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-014 Size-based toxicity filter (large prints are informed): DEAD; failure mode REVERSED (+ POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | REVERSED (+ POWER) |
| Market | Kalshi daily-high temperature markets, maker side |
| Horizon | 120 s markout |
| Tested | 2026-09-21; re-measured on the 2026-11-05/06 24 h capture |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 4 trade-size buckets (1–4, 5–19, 20–99, 100+), 2 captures |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API polling · KXHIGH* buckets · 2026-09-21 3.2 h and 2026-11-05/06 24 h · ~1 s books, trade prints · 1,645 (Sept) and 22,736 (Nov) trades at 120 s; 100+ bucket n=60 and 787 · in-sample |
| Latency design | per fill · flatten within 120 s · maker (pull quotes on large prints) · latency sensitivity: s |

## At a glance

Net of costs, for `maker on every trade, 300 s markout, 24h seen data`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 22,605 |
| Years tested | 0.0027 |
| Net Profit | 0.211% |
| Compounding Annual Return | 116% |
| Drawdown | 15.26% |
| Sharpe Ratio | n/a |
| Sortino Ratio | n/a |
| Probabilistic Sharpe Ratio | n/a |
| Win Rate | 53.48% |
| Profit-Loss Ratio | 0.872 |
| Expectancy | 0.001 |
| Annual Standard Deviation | n/a |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.0058 |
| Profit factor | 1.002 |
| Calmar / MAR | 7.602 |
| Positive months (%) | 100 |
| Newey-West t, monthly | n/a |

## The claim
Large trades are the informed ones. A maker should widen or pull quotes against big prints and keep quoting small ones.

## What it is about
A rule imported from equities microstructure, where block size often signals information. Toxicity filters by size are common in market-making texts. It is aimed at a maker deciding which flow to serve.

## How it was tested
`02-analysis/leaks2.py` splits the 120 s markout by trade size (`03-findings/02-segmentation.md: "By trade size"`). Higher markout means the maker was hurt more.

## Result
- Sept: 1–4 lots 0.413¢ [0.247, 0.579]; 100+ lots 0.333¢ [0.155, 0.512], n=60 (`03-findings/02-segmentation.md: lines 25-26`).
- Nov 24 h: 1–4 lots 0.632¢ [0.502, 0.761]; 100+ lots 0.148¢ [−0.591, 0.887], n=787 (`data/final/leaks2.txt: lines 52, 55`).
- "Size is not a toxicity signal here. Small prints (1–4) are slightly more informed than large ones (100+)" (`03-findings/02-segmentation.md: lines 30-31`).

## Why it does not work
The sign runs the other way in both captures: small prints hurt the maker more. A filter on large prints would remove the less toxic flow. The intervals overlap, so the reversal itself is not established (POWER). (inference) On Kalshi, informed weather traders may split orders into small lots.

## What would revive it
A multi-day capture with event-clustered intervals in which 100+ lots show markout clearly above small lots. Until then, do not import the filter.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_orderflow_24h`](../../../failed_edges/_data/kalshi_orderflow_24h/): [metrics](../../../failed_edges/_data/kalshi_orderflow_24h/metrics/), [reruns](../../../failed_edges/_data/kalshi_orderflow_24h/reruns/), [models3d](../../../failed_edges/_data/kalshi_orderflow_24h/models3d/)

## Evidence
- ~/kalshi/03-findings/02-segmentation.md
- ~/kalshi/04-raw-outputs/markout__20260921T170743.txt
- ~/kalshi/data/final/leaks2.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-014](chart.png)

`fee_x_horizon_maker_cents.png` from the 3D model of this study.
