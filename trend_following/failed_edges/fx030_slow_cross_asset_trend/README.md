# FX-030 Slow cross-asset trend (FX + gold + crypto, weekly)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-030 Slow cross-asset trend (FX + gold + crypto, weekly): a $10,000 account over time. Jan 2008 to Nov 2026, portfolio daily returns.  $10,000 became $13,924 net ($14,358 gross).  Max drawdown -20.9%." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | 19 FX pairs, XAUUSD, 11 Binance USDT perpetuals |
| Horizon | Weekly rebalance; positions held week to week |
| Tested | 2026-11-08 16:12 (RUNS.md: #44) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_trend.md`, sha256 8995fda04588ee60dbf6951f88c9267a7e07b3f6f9fc949cbd98a3eba14ba447) |
| Configs / comparisons | 1 rule (no parameter chosen on data); 200 timing-null draws |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 (FX, gold) and Binance M1 + funding (crypto) · 31 instruments · FX/gold 2007/2008-2025/2026, crypto 2020-2026 (`protocol_2026-11-08/trend.out`: lines 8-38) · daily closes, weekly stats · 984 portfolio weeks · first use of this rule on these series (gold had been scanned before; RUNS.md: Inconsistencies, item 5) |
| Latency design | Last daily close of the ISO week · one week · market at next daily close · none |

## At a glance

Net of costs, for `trend_xasset prereg rule, NET (FX/gold to 2025-12, crypto fee 0.05% PRIOR)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 18.92 |
| Net Profit | 39.16% |
| Compounding Annual Return | 1.762% |
| Drawdown | 18.98% |
| Sharpe Ratio | 0.369 |
| Sortino Ratio | 0.656 |
| Probabilistic Sharpe Ratio | 95.29% |
| Annual Standard Deviation | 5.078% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | 0.093 |
| Positive months (%) | 50.66 |
| Newey-West t, monthly | 1.66 |
| Deflated Sharpe | 0.00039 |
| Probability of backtest overfitting | 0.2 |

## The claim
A volatility-scaled 21/63/252-day time-series momentum rule earns a tradable return across FX, gold and crypto (prereg: "Question").

## What it is about
Time-series momentum, the core of CTA trend-following and of Moskowitz, Ooi and Pedersen (2012) (inference: the paper is not cited in the files). It is aimed at diversified systematic portfolios.

## How it was tested
- Signal = mean sign of 21, 63, 252-day returns; weight 10% vol target, capped at 4 (prereg: "Signal and sizing").
- Costs: observed spread for FX and gold; crypto funding is data; crypto fee 0.05%/side is a PRIOR. FX swap omitted (no data) (prereg: "Costs").
- Nulls: 200 circular timing shifts; sign flip (prereg: "Null controls").
- Pass: NW t > 2.0, beat the timing-null 95th percentile, positive in both halves.

## Result
- Portfolio: +1.52%/yr, NW t +1.41, maxDD 22.9%, 984 weeks (`protocol_2026-11-08/trend.out`: line 40).
- By class: FX -0.33%/yr (t -0.43), gold +2.59%/yr (t +1.25, maxDD 43.7%), crypto +3.72%/yr (t +1.55) (`protocol_2026-11-08/trend.out`: lines 41-43).
- Timing null: median +0.34%/yr, 95th +1.79%/yr. Sign flip: -1.84%/yr (`protocol_2026-11-08/trend.out`: lines 52-53).
- "P1 ... FAIL | P2 > null 95th: FAIL | P3 both halves >0: PASS => FAIL" (`protocol_2026-11-08/trend.out`: line 55).

## Why it does not work
- Not distinguishable from timing luck. +1.52%/yr is below the null's 95th percentile of +1.79%/yr.
- The FX leg, the biggest class, lost (-0.33%/yr).
- Gold was the best class but drew down 43.7% at a 10% vol target. Gold H1 before 2016 holds daily bars (RUNS.md: Inconsistencies, item 4); whether trend.py is affected is not recorded.

## What would revive it
"the same rule on fresh data (2026+) or on more asset classes (indices, commodities) clearing t > 2 and the null" (PROTOCOL_REPORT.md: trend section). Indices and commodities then failed too (FX-034).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`trend_xasset`](../../../failed_edges/_data/trend_xasset/): [metrics](../../../failed_edges/_data/trend_xasset/metrics/), [reruns](../../../failed_edges/_data/trend_xasset/reruns/), [models3d](../../../failed_edges/_data/trend_xasset/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_trend.md, trend.sha256, trend.py, crypto_daily.py, trend.out
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. 21-day time-series momentum on 21 pairs: -30.13% median (2/21), DSR max 0.010. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-030](chart.png)

`cost_x_lookback_meanret.png` from the 3D model of this study.
