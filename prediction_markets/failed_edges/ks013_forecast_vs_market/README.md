# KS-013 Calibrated weather forecast vs Kalshi bucket prices

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-013 Calibrated weather forecast vs Kalshi bucket prices: cumulative R over time. 10,654 trades, Apr 2026 to Nov 2026 (0.6 y).  Net -1,962.6 R, gross -1,512.6 R, costs 450.0 R.  Max drawdown -1,984.7 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | Kalshi daily-high temperature buckets, 8 cities (NY, MIA, LAX, CHI, ATL, DAL, BOS, AUS) |
| Horizon | Decision at D-1 12:00 or D 08:00 local standard time, held to settlement |
| Tested | 2026-11-09 13:17 UTC, single scoring run |
| Pre-registered | yes (`forecast/PREREGISTERED_forecast_vs_market.md`, sha256 446ba194924abc6652ce7ce4d17a35516e705df37d277fdbc83067961139d72f; `compare.py` 4de5984dd88cb2ddbabc552bb7191a83ec87698a7e7987b313861a34d87fef40) |
| Configs / comparisons | 1 rule (5¢ edge threshold after fee), 2 decision times, 1 shuffled-date null with 200 draws |
| Source repo | ~/kalshi/forecast |
| Sample data | Kalshi hourly yes_bid/yes_ask candles + Open-Meteo previous-run forecasts + NWS CLI highs · 8 series · settled events 2025-09-01 .. 2026-11-07 · hourly candles · 2,985 events, 5,953 decisions, 18,234 contract trades · discovery 2025-09-01..2026-03-31 (n=7,580), holdout 2026-04-01..2026-11-07 (n=10,654) |
| Latency design | hourly candle close at the decision time · to settlement (hours to ~1.5 days) · taker · latency sensitivity: bar-close |

## At a glance

Net of costs, for `prereg rule, HOLDOUT 2026-04-01..2026-11-07`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 10,654 |
| Years tested | 0.607 |
| Net Profit | -86.3% |
| Compounding Annual Return | -96.23% |
| Drawdown | 86.81% |
| Sharpe Ratio | -5.725 |
| Sortino Ratio | -3.009 |
| Probabilistic Sharpe Ratio | 0.547% |
| Win Rate | 38.12% |
| Profit-Loss Ratio | 1.164 |
| Expectancy | -0.175 |
| Annual Standard Deviation | 45.71% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.184 |
| Profit factor | 0.717 |
| Calmar / MAR | -1.108 |
| Positive months (%) | 0 |
| Newey-West t, monthly | -5.735 |
| Deflated Sharpe | 0.00093 |
| Probability of backtest overfitting | 0.017 |

## The claim
A simple calibrated public forecast prices the temperature buckets better than the market. Buying where the model beats the ask by 5¢ after fees is profitable.

## What it is about
"Weather markets are mispriced; use the forecast." It is a popular retail idea for Kalshi weather contracts. It was the next contradiction suggested by the bucket-sum work (`03-findings/06-bucket-sum.md: line 15`). It is aimed at retail traders with access to free forecast APIs.

## How it was tested
Pre-registered. Normal(forecast + bias, sd) per city and lead, fit on the 365 days before each event. BUY YES or NO when model probability minus price minus fee ≥ 0.05. Held to settlement. To pass, the holdout mean and its CI lower bound had to be above 0. The discovery mean had to be above 0. The holdout had to beat the null's 95th percentile (`forecast/PREREGISTERED_forecast_vs_market.md: "Trading rule", "PASS"`). The null swaps each forecast for a random other date ±30 days.

## Result
- Holdout: n=10,654, mean −2.62¢ per contract, 95% [−3.38, −1.86] (`04-raw-outputs/forecast_vs_market_20261109_1317.txt: line 5`).
- Discovery: n=7,580, mean −3.24¢, 95% [−4.12, −2.37] (`same file: line 4`).
- Shuffled-date null holdout: median −2.12¢, 95th percentile −1.84¢ (`same file: line 6`).
- P1, P2, P3 all FAIL; VERDICT: REJECTED (`same file: lines 8-11`).
- Log loss, holdout: model 1.878 vs market 1.337 (lower is better) (`same file: line 15`).
- Every city and price bucket lost in the holdout, −1.82¢ to −3.34¢ (`same file: lines 18-19`).

## Why it does not work
No signal beyond the market. The market's log loss is far lower than the model's, so the market already holds the forecast information and more. The rule did no better than the random-date null. Its losses are the fee plus the model's own miscalibration. (inference) The market sees newer model runs, NWS forecasts and live observations, as the prereg warned (`forecast/PREREGISTERED_forecast_vs_market.md: "Known limits"`).

## What would revive it
Nothing for this rule; it was dropped, not tuned (`RUNS.md: line 41`). A new forecast would need its own pre-registration and to beat the market's log loss first.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`kalshi_forecast`](../../../failed_edges/_data/kalshi_forecast/): [metrics](../../../failed_edges/_data/kalshi_forecast/metrics/), [reruns](../../../failed_edges/_data/kalshi_forecast/reruns/), [models3d](../../../failed_edges/_data/kalshi_forecast/models3d/)

## Evidence
- ~/kalshi/forecast/PREREGISTERED_forecast_vs_market.md, compare.py, prereg.sha256
- ~/kalshi/04-raw-outputs/forecast_vs_market_20261109_1317.txt
- ~/kalshi/RUNS.md (Study 3)
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.


## 3D view
![KS-013](chart.png)

`month_x_edge_net_usd.png` from the 3D model of this study.
