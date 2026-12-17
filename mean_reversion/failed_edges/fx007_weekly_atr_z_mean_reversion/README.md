# FX-007 Weekly ATR-z mean reversion (3 CAD crosses, then 16-pair holdout)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-007 Weekly ATR-z mean reversion (3 CAD crosses, then 16-pair holdout): cumulative R over time. 15,169 trades, Jan 2007 to Dec 2025 (19.0 y).  Net -696.6 R, gross +70.2 R, costs 766.7 R.  Max drawdown -744.9 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | SELECT (+ COST, BUG) |
| Market | FX: discovered on GBPCAD, EURCAD, AUDCAD; holdout on 16 other pairs |
| Horizon | Up to 36 H1 bars |
| Tested | 2026-11-05 (discovery); 2026-11-06 (correction, then holdout run 09:27 UTC) |
| Pre-registered | yes for the holdout (`holdout_mp/PREREGISTERED_weekly_mr_multipair.md`, sha256 15b8c52421f73d8bf34e8e16243ce2d042629f5f9560b5df2976ac8514a12f37); discovery was exploratory |
| Configs / comparisons | Discovery grids mrz 240 + mrz2 1,080 (RUNS.md: #6) inside the ~60k scan; holdout 2 variants, Holm-adjusted |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask · discovery 3 pairs 2011-2026, 2,534 trades (`results/final_eval_fixed.txt`: line 1), in-sample · holdout 16 fresh pairs 2007-2025, V1 15,169 / V2 12,415 trades (`holdout_mp/mp_holdout.out`: lines 3, 38), out-of-sample |
| Latency design | H1 bar close · up to 36 h · market at next bar open · bar-close |

## At a glance

Net of costs, for `weekly_mr_holdout16 V1`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 15,169 |
| Years tested | 19 |
| Net Profit | -99.95% |
| Compounding Annual Return | -33.13% |
| Drawdown | 99.99% |
| Sharpe Ratio | -0.935 |
| Sortino Ratio | -1.056 |
| Probabilistic Sharpe Ratio | 0.0017% |
| Win Rate | 45.5% |
| Profit-Loss Ratio | 1.069 |
| Expectancy | -0.059 |
| Annual Standard Deviation | 39.22% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | -0.046 |
| Profit factor | 0.892 |
| Calmar / MAR | -0.331 |
| Positive months (%) | 37.72 |
| Newey-West t, monthly | -3.957 |
| Deflated Sharpe | 1.7e-56 |
| Probability of backtest overfitting | 0.0051 |

## The claim
When H1 price is 2.5 standard deviations from its 168-hour mean, fade it with a 3.5 ATR stop. Exit at |z| <= 0.1 or 36 bars (REPORT.md: "The selected candidate").
The original claim was +0.315 R per trade and 8%/yr at 0.2% risk (CORRECTION_2026-11-06.md: table).

## What it is about
A one-week "rubber band" trade: overextended weekly moves snap back. It is a z-score version of classic retail mean reversion.
It was the single survivor of this repo's first brute-force scan. It was meant to be a prop-firm challenge EA.

## How it was tested
- Discovery: `code/scan.py` mrz/mrz2 grids, walk-forward gates, surrogates, random-day null (RUNS.md: #6, #9).
- Correction: units and swap bugs fixed, then re-scored in true stop-R (`code/true_r_report.py`, `code/final_eval.py`) (CORRECTION_2026-11-06.md).
- Holdout: the same rule, unchanged, on 16 fresh pairs, run once. V1 = base rule. V2 = V1 + ATR14/price >= 0.12% and |z| <= 3.2 (the "high-volatility core" from ENVIRONMENT.md).
- Holdout costs: fixed IC-style spreads, $7/lot, 0.15 pip slippage, swap; stress doubles them (prereg: "Costs").
- Pass needed: monthly t-test after Holm, stress mean > 0, >= 60% positive years, >= 10 of 16 pairs positive (prereg: "Pass criteria").

## Result
- Corrected 3-pair result: +0.067 R per trade. Stress (2x cost, 0.5 slip, 2x swap): +0.017 R, t 0.86 "not significant" (CORRECTION_2026-11-06.md: table).
- `final_eval.py`: base +0.072 R, cost x2 +0.035 R, cost x3 -0.000 R (`results/final_eval_fixed.txt`: lines 1, 5, 6).
- ATR gate on seen data: +0.102 R (t 4.7), stress +0.061 R (t 2.8). "Caveat: the gate was found on this data" (AGENT_NOTES_CLAUDE.md: section 7).
- Holdout V1: -0.046 R per trade, t -5.97, positive years 3/19, pairs positive 2/16, stress -0.103 R (`holdout_mp/mp_holdout.out`: lines 3-4, 35, 75).
- Holdout V2: -0.029 R per trade, t -3.63, positive years 5/19, pairs positive 3/16, stress -0.077 R (`holdout_mp/mp_holdout.out`: lines 38-39, 70, 73).
- With the raw Dukascopy spread: V1 -0.067 R, V2 -0.049 R (`holdout_mp/mp_holdout.out`: lines 77-78).
- Verdict: "EDGE FAIL" for both (`holdout_mp/mp_holdout.out`: lines 73, 75).

## Why it does not work
- Selection. The 3 pairs were picked after ~59k configs. On 16 fresh pairs the same rule lost, t -5.97.
- It is "negative even with costs near zero, so the rule is not a general FX effect" (AGENT_NOTES_CLAUDE.md: section 8).
- Even on its own pairs the edge sat inside the cost: +0.017 R and t 0.86 under stress.
- The ATR gate (V2) was also found on seen data. It too lost on fresh pairs (-0.029 R).
- Bugs had inflated it about 3.5x before any of this (see FX-015 and FX-016).

## What would revive it
Nothing for the general rule. The prereg says failing variants are "dropped, not tuned" (prereg: "Rules after the run").
A CAD-cross-only effect is not ruled out. It would need a new prereg and new data (AGENT_NOTES_CLAUDE.md: section 8).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`weekly_mr_holdout16`](../../../failed_edges/_data/weekly_mr_holdout16/): [metrics](../../../failed_edges/_data/weekly_mr_holdout16/metrics/), [reruns](../../../failed_edges/_data/weekly_mr_holdout16/reruns/), [models3d](../../../failed_edges/_data/weekly_mr_holdout16/models3d/)

## Evidence
- ~/Development/algo-scan/holdout_mp/ (PREREGISTERED_weekly_mr_multipair.md, prereg_mp.sha256, mp_holdout.out, hashcheck.txt, mp_eval.py)
- ~/Development/algo-scan/CORRECTION_2026-11-06.md, `results/final_eval_fixed.txt`, `code/mr_engine.py`, `code/gate_compare.py`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
LEAN agrees on the sign. 16 holdout pairs: LEAN -0.093 R/trade vs our replay -0.062 R (source -0.046 R). 3 seen pairs: LEAN +0.046 R vs replay +0.073 R. Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/mr-weekly/COMPARE.md](../../../failed_edges/_engines/lean/mr-weekly/COMPARE.md).

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. 16 holdout pairs: -12.54% median net, 1/16 pairs positive, DSR max 0.005. 3 seen pairs: +7.60% median (2/3); EURCAD passes every gate except DSR (0.310). Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).


## 3D view
![FX-007](chart.png)

`cost_x_entryz_meanR.png` from the 3D model of this study.
