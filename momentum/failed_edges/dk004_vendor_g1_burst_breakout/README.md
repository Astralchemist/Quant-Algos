# DK-004 Vendor-G1 burst breakout (fixed TP exits E1/E2)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-004 Vendor-G1 burst breakout (fixed TP exits E1/E2): cumulative R over time. 238 trades, Jan 2023 to Dec 2024 (2.0 y).  Net -27.8 R, gross -12.0 R, costs 15.7 R.  Max drawdown -28.0 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ NOSIG) |
| Market | XAUUSD (spot gold CFD) |
| Horizon | Seconds: max hold 60 s (E1) or 300 s (E2) |
| Tested | 2026-11-03 08:55-09:08 |
| Pre-registered | yes (`PREREGISTERED_Vendor-G1.md` sha256 629e9abab447b5a7296b54b23f7832b2e093e21e0927f890dd33d139bdf25522; `gold_burst_eval.py` d298a2c63512334f1b1f364a547205ed0396dd5bfb1297407fc71ac6e3a6a781) |
| Configs / comparisons | 12 = burst X {1.5, 2.0, 2.5 $} x pause P {0, 15 min} x exit {E1, E2}; Holm across 12 |
| Source repo | ~/duka |
| Sample data | Dukascopy XAUUSD ticks 08-18 server + M1 candles · 2023-01-01..2024-12-31 · ticks, IC 2026 hourly half spread · 54-329 trades per variant · out-of-sample (one-shot holdout, spent) |
| Latency design | Trigger on a tick (new day high/low + 10-s burst) · 60-300 s · market (buy ask / sell bid), 250 ms latency · ms (stress 1000 ms) |

## At a glance

Net of costs, for `X2.0-P0-E1 prereg, 2023-2024 holdout`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 238 |
| Years tested | 1.988 |
| Net Profit | -24.41% |
| Compounding Annual Return | -13.13% |
| Drawdown | 24.54% |
| Sharpe Ratio | -2.798 |
| Sortino Ratio | -2.25 |
| Probabilistic Sharpe Ratio | 0.0082% |
| Win Rate | 66.39% |
| Profit-Loss Ratio | 0.24 |
| Expectancy | -0.176 |
| Annual Standard Deviation | 4.959% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.117 |
| Profit factor | 0.475 |
| Calmar / MAR | -0.535 |
| Positive months (%) | 20.83 |
| Newey-West t, monthly | -4.355 |
| Deflated Sharpe | 1.7e-06 |
| Probability of backtest overfitting | 0.148 |

## The claim
When gold breaks the day's high or low in a fast 10-second burst, it keeps going for a few seconds. A small fixed target captures that.

## What it is about
It reconstructs the entry of the "Vendor-G1" vendor EA on MyFxBook (+2,936 %, seconds-long holds). The rule was found by matching the vendor's 2025-2026 trades to IC bars and ticks. It is a momentum scalp aimed at retail gold EA buyers.

## How it was tested
- Rule: Mon-Thu 08:00-17:59 server; tick bid above the running day high and mid up >= X in 10 s; mirror for sells (`PREREGISTERED_Vendor-G1.md`).
- E1: TP 0.50, SL 2.50, max 60 s. E2: TP 0.75, SL 2.50, max 300 s.
- Costs: Dukascopy mid ± IC half spread by hour, $8/lot round trip, 1 lot = 100 oz.
- Holdout 2023-2024, run once; the vendor's 2024 trades were never used in discovery.
- Pass needed: net > 0, both years positive, Holm p < 0.05, stress (spread x2, 1000 ms) net > 0, 5-40 trades/month.
- Hash check OK (`gold_holdout.out` lines 5-6).

## Result
- All 12 FAIL. Net from -1688 to -9706 $/lot; per trade -26.49 to -47.35 $ (`gold_holdout.out` lines 4979-4990).
- Example X1.5-P0-E1: 329 trades, win 57 %, net -9706 $/lot, p_holm 1.000 (`gold_holdout.out` line 4979).
- Both years negative in every variant (`gold_holdout.out` lines 4979-4990, per-year column).
- Vendor match held: X1.5-P0 recall/precision 70 %/66 % on the vendor's 2024 trades (`gold_holdout.out` line 4979).
- Stress: all 12 FAIL, -3019 to -13936 $/lot (`gold_holdout.out` lines 9963-9974).
- Later summary: at $0.50-0.75 targets it was "about break-even before costs and lost after costs" (`PREREGISTERED_gold_burst_v2.md`: "Why this design").
- IC gold cost is about $0.25-0.35 per oz per trade (`PREREGISTERED_gold_burst_v2.md`).

## Why it does not work
- Cost floor: gross is about zero, and each trade pays about $25-35 per lot (0.25-0.35 $/oz x 100 oz).
- The measured loss per trade (-26 to -47 $/lot) is roughly that cost (inference).
- So the burst carries no usable follow-through at these targets. Matching the vendor's entries (70 % recall) did not bring the vendor's profit.
- The vendor's results likely depend on something not in the entry, such as its exit, broker fills or period (inference).

## What would revive it
A target several times the cost ($1.5-2+/oz) with a positive gross on fresh data. DK-006 tried that and failed, so this line is closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_Vendor-G1`](../../../failed_edges/_data/duka_Vendor-G1/): [metrics](../../../failed_edges/_data/duka_Vendor-G1/metrics/), [reruns](../../../failed_edges/_data/duka_Vendor-G1/reruns/), [models3d](../../../failed_edges/_data/duka_Vendor-G1/models3d/)

## Evidence
- ~/duka/PREREGISTERED_Vendor-G1.md, ~/duka/prereg_gold.sha256, ~/duka/gold_burst_eval.py, ~/duka/gold_trigger.sh
- ~/duka/gold_holdout.out (729 KB, not copied: over 500 KB)
- vendor trades: ~/myfxbook-algos/systems/Vendor-G1/trades.csv
- copies: evidence/DK-004/PREREGISTERED_Vendor-G1.md, evidence/DK-004/prereg_gold.sha256, evidence/DK-004/gold_holdout_summary.txt (lines 1-8 and 4978-4992, 9962-9976 of gold_holdout.out, extracted with sed)


## 3D view
![DK-004](chart.png)

`halfyear_x_burst_netR.png` from the 3D model of this study.
