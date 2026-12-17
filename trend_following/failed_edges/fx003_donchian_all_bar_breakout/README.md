# FX-003 All-bar Donchian breakout (H1)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-003 All-bar Donchian breakout (H1): DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD; XAUUSD |
| Horizon | Up to 168 h (TP 3.0 ATR, SL 1.5 ATR, hold 168 bars; `code/scan.py`: `eval_cfg`, fam "brkall") |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 20 (`results/brk.log`: "done brkall 20") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · e.g. 15,584 fit trades for config (12, 0.0, 0, 0) (`results/scan_brkall.csv`: row 1) · fit / validation / test / forward as FX-001 |
| Latency design | Every H1 bar close · up to 168 h · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A close above the prior N-hour high (or below the low) starts a trend worth following, or a reversal worth fading.

## What it is about
The Donchian channel breakout, the core of the "Turtle" trend system. It is classic trend-following teaching for futures and FX. It is aimed at systematic and retail trend traders.

## How it was tested
- `code/scan.py`, family `brkall`: lookback {12, 24, 48, 96, 168 h} x buffer {0, 0.25 ATR} x follow/fade (`code/scan.py`: `cfg_list`, fam "brkall").
- Same costs and gates as FX-001. Pre-correction run.

## Result
- Best fit t across 20 configs: 1.33, config (168, 0.25, fade, 0). Validation t -2.73, test t 0.12 (`results/scan_brkall.csv`: max of `fit_t`; read by me).
- Configs passing the fit gate: 0 (my count, REPORT.md gate).
- Example: config (12, 0.0, 0, 0) fit t -3.23, validation t -4.64 (`results/scan_brkall.csv`: row 1).

## Why it does not work
- No signal at H1. The best of 20 configs had fit t 1.33, and its validation t was -2.73.
- Fast breakouts trade often, so cost per trade adds up (inference; see FX-020 for the cost-per-trade measure).

## What would revive it
Nothing at H1; closed. Slow (weekly) trend was tested separately in FX-030.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)
- [`scan_1105_brkall`](../../../failed_edges/_data/scan_1105_brkall/): [metrics](../../../failed_edges/_data/scan_1105_brkall/metrics/), [reruns](../../../failed_edges/_data/scan_1105_brkall/reruns/)

## Evidence
- ~/Development/algo-scan/`code/scan.py`, `results/scan_brkall.csv`, `results/brk.log`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
LEAN agrees on the sign: -0.124 R/trade vs our replay -0.004 R. Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/donchian/COMPARE.md](../../../failed_edges/_engines/lean/donchian/COMPARE.md).

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Long channel-break fade: -6.04% median (1/5 pairs), DSR max 0.038. (LEAN-V dch_upper_band includes the current bar, so a long breakout never fires; noted as a LEAN-V bug.) Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
