# FX-034 Index and commodity trend

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-034 Index and commodity trend: a $10,000 account over time. Jan 2008 to Nov 2026, portfolio daily returns.  $10,000 became $12,855 net ($13,330 gross).  Max drawdown -16.0%." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | NASDAQ, Nikkei 225, S&P 500, Dow; Brent, WTI, Henry Hub gas |
| Horizon | Weekly rebalance |
| Tested | 2026-11-08 (output 18:24; RUNS.md: #48) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_fxcarry_indextrend.md`, sha256 c665a81937926f270a1622c13bcb9aeb802a97899b77c872c5584cfd4a6c0afd) |
| Configs / comparisons | 1 rule (same as FX-030); 2 hypotheses in the prereg; 200 timing-null draws |
| Source repo | ~/Development/algo-scan |
| Sample data | FRED daily closes · 7 series · 2008-01 .. 2026-11 (SP500 and DJIA from 2016-11) · daily, weekly stats · 984 weeks (`protocol_2026-11-08/fxcarry_indextrend.out`: lines 13-20) · first trend test on these series |
| Latency design | Weekly close · one week · market at next daily close · none |

## At a glance

Net of costs, for `H2 index+commodity trend (prereg), NET (PRIOR costs 2/5 bp)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 18.92 |
| Net Profit | 28.14% |
| Compounding Annual Return | 1.319% |
| Drawdown | 15.23% |
| Sharpe Ratio | 0.275 |
| Sortino Ratio | 0.453 |
| Probabilistic Sharpe Ratio | 89.08% |
| Annual Standard Deviation | 5.276% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | 0.087 |
| Positive months (%) | 52.42 |
| Newey-West t, monthly | 1.181 |
| Deflated Sharpe | 0.011 |
| Probability of backtest overfitting | 0.54 |

## The claim
The FX-030 trend rule works on indices and commodities, where trend-following is said to be strongest.

## What it is about
Classic CTA trend-following on futures-like markets. It was the "more asset classes" follow-up named in FX-030.

## How it was tested
- Rule identical to `trend.py` (prereg: "H2").
- Costs are a PRIOR: 0.02%/side indices, 0.05%/side commodities. Dividends and financing not modelled (prereg: "H2").

## Result
- Trend portfolio, prior costs: +1.11%/yr, NW t +0.98, halves +0.68 / +1.50 (`protocol_2026-11-08/fxcarry_indextrend.out`: line 20).
- No costs: +1.28%/yr, t +1.14 (`protocol_2026-11-08/fxcarry_indextrend.out`: line 21).
- Timing null: median +1.69, 95th +3.45 %/yr (`protocol_2026-11-08/fxcarry_indextrend.out`: line 23).
- "=> FAIL" (`protocol_2026-11-08/fxcarry_indextrend.out`: line 24).

## Why it does not work
The result (+1.11%/yr) is below the timing-null median (+1.69%/yr). "The small positive is long-drift exposure, not trend timing" (PROTOCOL_REPORT.md: H2).

## What would revive it
Not stated. Futures data with roll and financing would be a fairer test (inference).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`index_trend`](../../../failed_edges/_data/index_trend/): [metrics](../../../failed_edges/_data/index_trend/metrics/), [reruns](../../../failed_edges/_data/index_trend/reruns/), [models3d](../../../failed_edges/_data/index_trend/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_fxcarry_indextrend.md, fxcarry_indextrend.out
- copies under [evidence/](evidence/)


## 3D view
![FX-034](chart.png)

`cost_x_lookback_meanret.png` from the 3D model of this study.
