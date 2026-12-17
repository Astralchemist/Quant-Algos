# DK-002 Volume caution filter on the night fade

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-002 Volume caution filter on the night fade: cumulative R over time. 3,756 trades, Jan 2011 to Jan 2020 (9.0 y).  Net +7.0 R, gross +115.5 R, costs 108.5 R.  Max drawdown -11.8 R." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | SELECT (+ NOSIG) |
| Market | FX crosses: GBPCAD, EURAUD, USDCAD |
| Horizon | Entry 23:00 server, exit by TP 4 / SL 45 pips or 04:00 |
| Tested | Design 2026-11-02 15:32-15:46; holdout 2026-11-02 22:26-23:25 |
| Pre-registered | yes (`PREREGISTERED_caution_filter.md` sha256 31a15ee0cb3ac06f2bdccb44d3fa235c6fc89f9abccd6671115c172a18b9e807; addendum 1 9444dc45e3fa55ac1a2f665c739f9b2b86a7ebad6bc34d61859baf970edc5dc9; addendum 2 03fd7c3a9f113a6e9c44de336deebcf89254f736d3aa470b211304f685719c31; `holdout_eval.py` 5c40d747de81374dd3c7a9101fd9f7282158146c1db52de2bd3656efdbbf1174) |
| Configs / comparisons | 10 filter variants V1-V10 vs baseline V0; Holm correction across 10 |
| Source repo | ~/duka |
| Sample data | Dukascopy M1 candles + quote volume · GBPCAD/EURAUD/USDCAD · design 2020-2025 + IC ticks 2026, holdout 2011-2019 · M1 bars · V0 3960 holdout trades · out-of-sample (one-shot holdout, now spent) |
| Latency design | Decision on the 23:00 M1 bar, volume measured 22:00-23:00 · minutes to 5 h · market entry, TP/SL resting · bar-close |

## At a glance

Net of costs, for `V2 holdout 2011-2019 (prereg)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/metrics.md](metrics/metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | 3,756 |
| Years tested | 8.992 |
| Net Profit | 1.753% |
| Compounding Annual Return | 0.194% |
| Drawdown | 2.959% |
| Sharpe Ratio | 0.21 |
| Sortino Ratio | 0.292 |
| Probabilistic Sharpe Ratio | 73.34% |
| Win Rate | 87.75% |
| Profit-Loss Ratio | 0.145 |
| Expectancy | 0.004 |
| Annual Standard Deviation | 0.932% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Expectancy in R per trade | 0.0019 |
| Profit factor | 1.037 |
| Calmar / MAR | 0.065 |
| Positive months (%) | 57.8 |
| Newey-West t, monthly | 0.652 |
| Deflated Sharpe | 0.237 |
| Probability of backtest overfitting | 0.693 |

## The claim
Skipping or halving trades after nights of unusually high quote volume would cut stop-outs. That should raise the night fade's net profit.

## What it is about
High volume at 22:00-23:00 hints at news or a trend that keeps going. A fade loses on exactly those nights. The idea is a "caution mode" that switches on after a volume spike and off after volume calms. It is a home-made filter on top of the Vendor-F1-EURAUD style night fade, for EA traders who want fewer big losses.

## How it was tested
- Volume measure: 22:00-23:00 Dukascopy quote volume over the median of the prior 60 nights (`PREREGISTERED_caution_filter.md`).
- Variants: thresholds 1.7 / 2.3, off after 1 night or 2-3 falls below 1.3, skip or half size (`PREREGISTERED_caution_filter.md` table).
- Holdout 2011-2019, run once. Costs 1.3 pips/trade; stress 2.72 pips (`holdout.out` lines 18-21).
- Control: circular-shift permutation of the filter flag (clustering kept), Holm across 10 variants (`PREREGISTERED_caution_filter.md`; `holdout.out` line 34).
- Pass needed all five: net > V0, fewer stops, Holm p < 0.05, >= 6/9 positive years, stress net > 0.
- Hash check passed before scoring (`holdout.out` lines 4-8).

## Result
- In-sample at freeze: V9 +400, V3 +406, V1 +390 net pips vs V0 +78; V9 p = 0.015 unadjusted (`PREREGISTERED_caution_filter.md`: "In-sample results").
- Holdout V0 baseline: net 57 pips, 3960 trades, 5/9 positive years, stress -5567 (`holdout.out` line 23).
- Best holdout variant V2: net 315, p 0.011, p_holm 0.115, 6/9 years, stress -5018, FAIL (`holdout.out` line 25).
- In-sample favourite V9: net -314, p_holm 1.000, 4/9 years, FAIL on all five (`holdout.out` line 32).
- All 10 variants FAIL; every stress net is negative (-2327 to -5018) (`holdout.out` lines 24-33).
- Criterion 6 (ranking only): all PASS, worst year -0.69 % to -1.01 % (`holdout.out` lines 38-48).

## Why it does not work
- Selection: the in-sample winners were picked from 10 tries. V9 went from +400 to -314 out of sample.
- No signal: no variant beat the shuffled-flag null after Holm (best p_holm 0.115).
- Cost floor underneath: even the baseline is net +57 pips on 3960 trades, about 0.01 pip/trade (inference: 57 / 3960).
- At 2.72 pips stress cost every variant loses thousands of pips, so a filter cannot rescue the base rule.

## What would revive it
Nothing on this rule; closed. A volume filter would need a base rule with a real net edge first. Then a new pre-registration on fresh data.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_night_fade`](../../../failed_edges/_data/duka_night_fade/): [reruns](../../../failed_edges/_data/duka_night_fade/reruns/), [models3d](../../../failed_edges/_data/duka_night_fade/models3d/)
- [`duka_night_fade_caution`](../../../failed_edges/_data/duka_night_fade_caution/): [metrics](../../../failed_edges/_data/duka_night_fade_caution/metrics/), [models3d](../../../failed_edges/_data/duka_night_fade_caution/models3d/)

## Evidence
- ~/duka/PREREGISTERED_caution_filter.md, ~/duka/PREREGISTERED_addendum_1.md, ~/duka/PREREGISTERED_addendum_2.md, ~/duka/prereg.sha256
- ~/duka/holdout.out, ~/duka/holdout_spread.out, ~/duka/holdout_eval.py, ~/duka/criterion6_eval.py, ~/duka/perm.py, ~/duka/caution.py
- copies: evidence/DK-002/ (preregs, prereg.sha256, holdout.out, holdout_spread.out)


## 3D view
![DK-002](chart.png)

`cost_x_on_meanR.png` from the 3D model of this study.
