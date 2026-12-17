# FX-006 Daily-bar momentum and breakout

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-006 Daily-bar momentum and breakout: DEAD; failure mode NOSIG (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ SELECT) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD |
| Horizon | 5-20 days |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3,564 dmom + 360 dbrk (`results/daily/log`: "done dmom 3564"; `results/daily/log2`: "dbrk 360") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 built to D1 · 5 FX pairs · 2006-2025 (`results/daily/log`: GBPCAD 4909 days) · D1 · e.g. 849 fit trades for dbrk row 1 · fit / validation / test |
| Latency design | Daily close · 5, 10 or 20 days · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A large multi-day move (momentum) or a break of a 5-80 day range on daily bars predicts the next few days, follow or fade.

## What it is about
Swing-trading rules on daily charts: "buy strength" and N-day breakouts. They are standard retail swing-trading teaching. They are aimed at part-time traders who check charts once a day.

## How it was tested
- `code/scan_daily.py`: `dmom` (lookback x threshold x cap x follow/fade x TP x SL x hold) and `dbrk` (lookback x buffer x follow/fade x TP x SL x hold) (`code/scan_daily.py`: `cfgs`).
- Same costs and gates as FX-001. Pre-correction run.

## Result
- dmom best fit t: 2.08, config (5, 1.5, 3, 1, 3.0, 3.0, 5). Validation t -1.22, test t -1.40 (`results/daily/daily_dmom.csv`: max of `fit_t`; read by me).
- dbrk best fit t: 1.48. Validation t -0.39, test t -2.70 (`results/daily/daily_dbrk.csv`: max of `fit_t`; read by me).
- Configs passing fit then validation: 0 (my count, REPORT.md gate; 1 dmom config passed fit only).
- REPORT.md: "daily-family check (all failed)" (REPORT.md: Files).

## Why it does not work
- No signal. The one config that cleared fit (t 2.08) was the best of 3,564, and its validation t was -1.22.
- That is the pattern selection after many configs produces.

## What would revive it
Nothing; closed. Slow weekly trend was tested separately (FX-030).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)

## Evidence
- ~/Development/algo-scan/`code/scan_daily.py`, `results/daily/` (dmom CSV is 1.3 MB, not copied)
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Daily momentum / EMA 120-480 / 20-day breakout: +1.12% / -10.31% / -11.16%; DSR max 0.048. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
