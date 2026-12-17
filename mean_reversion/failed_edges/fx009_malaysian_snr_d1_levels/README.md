# FX-009 Malaysian SnR (fresh D1 support/resistance rejection)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-009 Malaysian SnR (fresh D1 support/resistance rejection): DEAD; failure mode NOSIG (+ POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ POWER) |
| Market | FX: GBPCAD, EURCAD, AUDCAD, EURAUD, USDCAD; XAUUSD |
| Horizon | 3, 5 or 10 days |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 648 (SNR_STRATEGY.md: "What was tested"; `results/snr/log2`: "rows 648") |
| Source repo | ~/Development/algo-scan |
| Sample data | D1 bars from Dukascopy · gold + 5 FX · ~18-20 years (`results/snr/log2`: XAUUSD 2787 days, GBPCAD 4909) · D1 · gold only 20-48 signals in 18 years · fit / validation / test |
| Latency design | D1 close · 3-10 days · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Fresh, untouched D1 pivot levels reject price. A wick through the level and a close back inside gives a high-odds reversal.

## What it is about
"Malaysian SnR" is a retail teaching from Southeast Asian trading groups. It uses clean horizontal levels drawn from candle closes and rejection candles. It is aimed at discretionary price-action traders.

## How it was tested
- `code/snr.py`: D1 pivots confirmed after 3 bars, fresh levels only, wick-and-close rejection by 0.1-0.3 ATR, fixed R target (SNR_STRATEGY.md: "What was tested").
- A one-bar look-ahead was fixed first (SNR_STRATEGY.md: "Result").
- Also tested as a confluence filter on the weekly MR (FX-007). Those figures are pre-correction (SNR_STRATEGY.md: banner).

## Result
- Best fit t 1.00, best validation t 0.52, best test t -1.15 (SNR_STRATEGY.md: "Result").
- "Gold produced only 20-48 signals in 18 years" (SNR_STRATEGY.md: "Result").
- As a confluence filter: validation t 0.30 vs 1.00 for the base, and the 2026 forward was -8.6R (pre-correction units) (SNR_STRATEGY.md: "Numbers").

## Why it does not work
- No signal: the best of 648 configs had fit t 1.00 and test t -1.15.
- Too rare to test well: 20-48 gold signals in 18 years.
- The later level map and zone tests also found real levels behave like random ones (FX-026, FX-041).

## What would revive it
Nothing as a mechanical rule; closed. The file keeps it only as a discretionary checklist (SNR_STRATEGY.md: "Verdict").

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`snr_levels`](../../../failed_edges/_data/snr_levels/): [metrics](../../../failed_edges/_data/snr_levels/metrics/), [reruns](../../../failed_edges/_data/snr_levels/reruns/), [models3d](../../../failed_edges/_data/snr_levels/models3d/)

## Evidence
- ~/Development/algo-scan/SNR_STRATEGY.md, `code/snr.py`, `results/snr_scan.csv`, `results/snr/`
- copies under [evidence/](evidence/)


## 3D view
![FX-009](chart.png)

`rr_x_hold_test_mean.png` from the 3D model of this study.
