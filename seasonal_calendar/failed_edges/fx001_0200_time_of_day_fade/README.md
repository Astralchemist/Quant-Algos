# FX-001 02:00 time-of-day fade (H1)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-001 02:00 time-of-day fade (H1): cumulative R over time. 5,414 trades, Jan 2006 to Dec 2025 (20.0 y).  Net +338.4 R, gross +592.5 R, costs 254.0 R.  Max drawdown -58.6 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ SELECT, BUG) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD (gold also scanned) |
| Horizon | Hours to 3 days (max hold 72 h) |
| Tested | 2026-11-05 (scan); 2026-11-06 (swap-corrected figure) |
| Pre-registered | no (exploratory). Splits "fixed before the scan" in REPORT.md, no prereg file, no hash (RUNS.md: line 72) |
| Configs / comparisons | 54,432 fade configs (`results/fade.log`: "done fade 54432") inside a scan of 60,062 configs (RUNS.md: Inconsistencies, item 1) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 bid/ask built to H1, plus IC Markets 2026 M1 forward · 5 FX pairs + XAUUSD · 2006-2025 + 2026 · H1 · n trades not recorded per survivor · fit 2006-15, validation 2016-20, test 2021-25, forward 2026 (in-sample search, then out-of-sample gates) |
| Latency design | H1 bar close at 02:00 server · up to 72 h · market order at next bar open · bar-close |

## At a glance

Net of costs, for `02:00 fade survivor`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 5,414 |
| Years tested | 20 |
| Net Profit | 1,750% |
| Compounding Annual Return | 15.71% |
| Drawdown | 45.96% |
| Sharpe Ratio | 0.636 |
| Sortino Ratio | 1.061 |
| Probabilistic Sharpe Ratio | 99.77% |
| Win Rate | 40.93% |
| Profit-Loss Ratio | 1.592 |
| Expectancy | 0.061 |
| Annual Standard Deviation | 26.59% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.063 |
| Profit factor | 1.103 |
| Calmar / MAR | 0.342 |
| Positive months (%) | 56.67 |
| Newey-West t, monthly | 3.066 |
| Deflated Sharpe | 8.1e-22 |
| Probability of backtest overfitting | 0.00039 |

## The claim
At 02:00 server time, fade the previous 3-hour move when it exceeds 0.5 ATR, with TP 2.5 ATR and SL 1.5-2.5 ATR (REPORT.md: "Search results", lines 71-72).

## What it is about
A time-of-day reversal. The quiet Asian hours around rollover are thin, so a sharp overnight move is expected to snap back.
It is the same idea as retail "night scalper" EAs sold for MT4/MT5 (inference). It is aimed at retail EA traders on ECN accounts.

## How it was tested
- `code/scan.py`, family `fade`: entry hour x lookback x threshold x direction x TP x SL x hold grid (`code/scan.py`: `cfg_list`, fam "fade").
- Gates: fit (>= 100 trades, t >= 2.0, >= 3 pairs positive, 60% positive years), then validation, test and 2026 forward (REPORT.md: "Search results" table).
- Costs: measured IC spread, $7/lot commission, swap (REPORT.md: "What was actually run").
- Controls: block-shuffled-day surrogates (5 data sets) and cost stress at 2x spread + 0.5 pip slippage (RUNS.md: #4, #5).

## Result
- 68 configs passed fit, 15 validation, 7 test, 4 the 2026 forward slice. "All four were the same 02:00 fade family" (REPORT.md: TL;DR, lines 15-17).
- Surrogates: "0 of 675 fit-passing configs survived validation" (REPORT.md: TL;DR, lines 18-20).
- Cost stress: "at 2x spread + 0.5 pip slippage the whole family loses its fit gate" (REPORT.md: TL;DR, lines 27-28).
- Base cost: "+0.074R base, fails 2x costs; only base-cost viable" (AGENT_NOTES.md: "What failed", line 46).
- With swap charged correctly: "+0.047R/trade" (AGENT_NOTES_CLAUDE.md: section 4, line 37).
- The fade gates ran before the swap fix and "are not re-scored" (CORRECTION_2026-11-06.md: Bugs, item 3).

## Why it does not work
- Cost floor. The edge is +0.047 R per trade after swap, and doubling costs removes it entirely.
- Selection. 4 survivors came out of 54,432 configs, so some of the survival is luck.
- The 02:00 cost is probably understated. "2026 IC spreads ... may be optimistic at 02:00 rollover" (REPORT.md: Caveats, lines 207-208).
- The related M1 night range fade later lost in every period (see FX-022).

## What would revive it
A fresh, pre-registered test using real rollover-minute spreads (tick data) that stays net positive at 2x cost.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)
- [`scan_1105_fade`](../../../failed_edges/_data/scan_1105_fade/): [reruns](../../../failed_edges/_data/scan_1105_fade/reruns/)
- [`scan_1105_fade0200`](../../../failed_edges/_data/scan_1105_fade0200/): [metrics](../../../failed_edges/_data/scan_1105_fade0200/metrics/), [reruns](../../../failed_edges/_data/scan_1105_fade0200/reruns/), [models3d](../../../failed_edges/_data/scan_1105_fade0200/models3d/)

## Evidence
- ~/Development/algo-scan/REPORT.md, `code/scan.py`, `results/fade.log`, `results/stress/`, `results/stress2.txt`, `results/stress3.txt`
- ~/Development/algo-scan/CORRECTION_2026-11-06.md, AGENT_NOTES.md, AGENT_NOTES_CLAUDE.md
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
**LEAN disagrees on the sign.** LEAN -0.048 R/trade vs our replay +0.058 R. The edge depends on how stops fill inside the hour (59% of trades stop out); only an M5/M1 replay can settle it. Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/fade-0200/COMPARE.md](../../../failed_edges/_engines/lean/fade-0200/COMPARE.md).

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. 02:00 fade, long side: +1.19% median but -0.27% mean (5 pairs), DSR max 0.270. Still unresolved; needs a minute-bar replay. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-001](chart.png)

`cost_x_hour_meanR.png` from the 3D model of this study.
