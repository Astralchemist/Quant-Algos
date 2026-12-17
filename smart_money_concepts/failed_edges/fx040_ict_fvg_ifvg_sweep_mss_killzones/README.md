# FX-040 ICT rulebook: FVG, IFVG, liquidity sweep, sweep + FVG (MSS), killzones

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-040 ICT rulebook: FVG, IFVG, liquidity sweep, sweep + FVG (MSS), killzones: cumulative R over time. 31,736 trades, Nov 2006 to Dec 2025 (19.1 y).  Net -3,426.8 R, gross -483.6 R, costs 2,943.3 R.  Max drawdown -3,471.3 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: 19 pairs on H1 (judged); 5 pairs on M5 (exploratory) |
| Horizon | Up to 48 bars (2R target or time stop) |
| Tested | 2026-11-08 18:52 (RUNS.md: #52) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_ict.md`, sha256 0a496d47353b6e812ccc20bd1291a7989e312977271c02461a99843c39b43e8b) |
| Configs / comparisons | 6 cells per track (Bonferroni t 2.39 on H1) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 mid (19 pairs) and M5 built from M1 (5 pairs) · 2007-2025 · H1 / M5 · e.g. FVG 36,599 / 36,026 H1 trades (`protocol_2026-11-08/ict.out`: line 4) · discovery 2007-16, check 2017-25; 2026 holdout sealed (not used) |
| Latency design | H1 or M5 bar close · up to 48 bars · market at next bar open · bar-close |

## At a glance

Net of costs, for `ICT FVG_KZ H1, NET (duka-cost fallback)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/FVG_KZ_metrics.md](metrics/FVG_KZ_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 31,736 |
| Years tested | 19 |
| Net Profit | -100% |
| Compounding Annual Return | -85.94% |
| Drawdown | 100% |
| Sharpe Ratio | -2.513 |
| Sortino Ratio | -2.142 |
| Probabilistic Sharpe Ratio | 1.4e-19% |
| Win Rate | 34.25% |
| Profit-Loss Ratio | 1.628 |
| Expectancy | -0.1 |
| Annual Standard Deviation | 71.47% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.108 |
| Profit factor | 0.848 |
| Calmar / MAR | -0.859 |
| Positive months (%) | 22.71 |
| Newey-West t, monthly | -11.37 |
| Deflated Sharpe | 0 |
| Probability of backtest overfitting | 0 |

## The claim
ICT setups (fair-value-gap retrace, inverted FVG, Asia-range sweep in a killzone, sweep then FVG) give a directional edge in FX.

## What it is about
"ICT" (Inner Circle Trader) is a very popular retail teaching on YouTube and in paid mentorships. It is built on FVGs, liquidity sweeps and London/New York "killzones". It is aimed at retail intraday traders.

## How it was tested
- Rules written once with fixed numbers; none tuned (prereg: "Source of the rules").
- 2R target, 48-bar time stop, stop checked first; cost = spread + commission (prereg: "Common to all setups").
- Pass: n >= 100, mean R > 0 both periods, check t > 2.39, and beat a random-direction twin with the same risk (prereg: "Track 1").

## Result
H1, 19 pairs (`protocol_2026-11-08/ict.out`: lines 4-9; M5 lines 14-19):

| Cell | R/trade 07-16 / 17-25 | Twin 17-25 | M5 17-25 |
|---|---|---|---|
| FVG | -0.061 / -0.103 | -0.099 | -0.237 |
| FVG in killzone | -0.066 / -0.094 | -0.093 | -0.185 |
| IFVG | -0.126 / -0.171 | -0.158 | -0.393 |
| IFVG in killzone | -0.077 / -0.139 | -0.123 | -0.294 |
| Sweep (Judas) | -0.123 / -0.155 | -0.154 | -0.354 |
| Sweep + FVG (MSS) | -0.050 / -0.056 | -0.069 | -0.121 |

- "Track 1 survivors: none" (`protocol_2026-11-08/ict.out`: line 11).
- Win rates 0.32-0.37 vs ~0.33 needed at 2R before costs (PROTOCOL_REPORT.md: ICT section).

## Why it does not work
- No direction. Real R per trade equals the random-direction twin in every cell (e.g. FVG -0.103 vs -0.099).
- Costs then make every cell negative. M5 is worse because cost is larger relative to risk.

## What would revive it
"a different, pre-specified ICT definition beating its twin on unseen data" (PROTOCOL_REPORT.md: ICT section). Tuning these on 2007-25 would be overfitting.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`ict`](../../../failed_edges/_data/ict/): [metrics](../../../failed_edges/_data/ict/metrics/), [reruns](../../../failed_edges/_data/ict/reruns/), [models3d](../../../failed_edges/_data/ict/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_ict.md, ict.sha256, ict.py, ict.out
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
LEAN agrees on the sign: FVG -0.251 R/trade vs our replay -0.121 R (about 2x worse, tight stops filled at bar close). Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/ict/COMPARE.md](../../../failed_edges/_engines/lean/ict/COMPARE.md).


## 3D view
![FX-040](chart.png)

`FVG_surface_target_x_hold_meanR.png` from the 3D model of this study.
