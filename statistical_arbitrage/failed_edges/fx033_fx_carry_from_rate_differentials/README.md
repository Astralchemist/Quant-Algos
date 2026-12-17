# FX-033 FX carry from interest-rate differentials

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-033 FX carry from interest-rate differentials: a $10,000 account over time. Jan 2008 to Dec 2025, portfolio daily returns.  $10,000 became $9,881 net ($9,950 gross).  Max drawdown -15.0%." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: 19 pairs |
| Horizon | Weekly rebalance |
| Tested | 2026-11-08 (output 18:24; RUNS.md: #48) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_fxcarry_indextrend.md`, sha256 c665a81937926f270a1622c13bcb9aeb802a97899b77c872c5584cfd4a6c0afd). An earlier run was interrupted with no result seen (PROTOCOL_REPORT.md) |
| Configs / comparisons | 2 hypotheses in one prereg (Bonferroni t 2.24); 200 timing-null draws |
| Source repo | ~/Development/algo-scan |
| Sample data | FRED 3-month interbank rates + Dukascopy H1 daily closes · 19 FX pairs · 2008-2025 · daily, weekly stats · 940 weeks (`protocol_2026-11-08/fxcarry_indextrend.out`: line 5) · first carry test on these prices |
| Latency design | Weekly close · one week · market at next daily close · none |

## At a glance

Net of costs, for `H1 FX carry (prereg), NET of observed spread`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 18 |
| Net Profit | -1.097% |
| Compounding Annual Return | -0.061% |
| Drawdown | 14.69% |
| Sharpe Ratio | 0.0038 |
| Sortino Ratio | 0.0051 |
| Probabilistic Sharpe Ratio | 50.64% |
| Annual Standard Deviation | 3.902% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | -0.0042 |
| Positive months (%) | 51.39 |
| Newey-West t, monthly | 0.016 |
| Deflated Sharpe | 0.14 |
| Probability of backtest overfitting | 0.772 |

## The claim
Being long the higher-yield currency earns the rate gap, and prices do not take it back.

## What it is about
The FX carry trade, a long-studied currency premium in academic finance and a classic macro-fund strategy (inference: no paper is cited in the files). It is aimed at slow, diversified portfolios.

## How it was tested
- Signal = sign of the 3-month rate differential (lagged 2 months to be as-of), |diff| < 0.25 = flat (prereg: "H1").
- Return = price move + rate accrual - spread; vol-targeted 10% (prereg: "H1").
- Pass: NW t > 2.24, beat the timing-null 95th, both halves positive (prereg: "PASS").

## Result
- Carry total: -0.01%/yr, NW t -0.01, halves -1.06 / +1.05 (`protocol_2026-11-08/fxcarry_indextrend.out`: line 5).
- Price part: -1.62%/yr. Rate accrual part: +1.61%/yr, t +28.32 (`protocol_2026-11-08/fxcarry_indextrend.out`: lines 6-7).
- Timing null: median +0.21, 95th +0.81 %/yr (`protocol_2026-11-08/fxcarry_indextrend.out`: line 9).
- "=> FAIL" (`protocol_2026-11-08/fxcarry_indextrend.out`: line 10).

## Why it does not work
No premium in this sample. High-yield currencies fell by about the rate gap: +1.61%/yr accrual, -1.62%/yr price.

## What would revive it
Not stated in the files. A longer or different-currency sample would be needed (inference).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`fx_carry`](../../../failed_edges/_data/fx_carry/): [metrics](../../../failed_edges/_data/fx_carry/metrics/), [reruns](../../../failed_edges/_data/fx_carry/reruns/), [models3d](../../../failed_edges/_data/fx_carry/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_fxcarry_indextrend.md, fxcarry_indextrend.sha256, fxcarry_indextrend.py, fxcarry_indextrend.out; data_fred/fred.sha256
- copies under [evidence/](evidence/)


## 3D view
![FX-033](chart.png)

`cost_x_threshold_meanret.png` from the 3D model of this study.
