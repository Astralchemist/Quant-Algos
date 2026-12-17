# FX-004 Short-lookback z-band mean reversion (H1)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-004 Short-lookback z-band mean reversion (H1): DEAD; failure mode NOSIG (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD; XAUUSD |
| Horizon | 12-168 h |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 240 (`results/rest.log`: "done mr 240") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · e.g. 38,601 fit trades for config (6, 1.0, 0, 1.0, 12) (`results/scan_mr.csv`: row 1) · fit / validation / test / forward as FX-001 |
| Latency design | Every H1 bar close · up to 12, 48 or 168 h · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Price stretched 1-2.5 standard deviations from a 6-96 hour average reverts toward it.

## What it is about
Bollinger-band or RSI-style "oversold, buy it" mean reversion on hourly charts. REPORT.md lists the family as "RSI/band mean reversion". The code uses a z-score band (`code/scan.py`: `make_candidates`, fam "mr"). It is aimed at retail swing and intraday traders.

## How it was tested
- `code/scan.py`, family `mr`: lookback {6, 12, 24, 48, 96} x entry z {1.0..2.5} x exit z x stop x hold (`code/scan.py`: `cfg_list`, fam "mr").
- Same costs and gates as FX-001. Pre-correction run.

## Result
- Best fit t across 240 configs: -1.26, config (96, 2.5, 0, 2.0, 48). Validation t -2.91, test t 0.95 (`results/scan_mr.csv`: max of `fit_t`; read by me).
- Every config had a negative fit t (follows from the maximum being -1.26).
- Example: config (6, 1.0, 0, 1.0, 12) fit t -6.57 (`results/scan_mr.csv`: row 1).

## Why it does not work
- Net of cost, every config lost in the fit period. Best fit t was -1.26.
- The gross edge was not recorded for this family. The later protocol found hourly z-fade configs earn about zero gross (check median -0.0034 R per trade) and lose the cost (PROTOCOL_REPORT.md: claim 2; `protocol_2026-11-08/audit.out`: line 15). Applying that here is inference.
- Only the weekly lookback version (L 168) looked good, and it failed its holdout (FX-007).

## What would revive it
Nothing; closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)
- [`scan_1105_mr`](../../../failed_edges/_data/scan_1105_mr/): [metrics](../../../failed_edges/_data/scan_1105_mr/metrics/), [reruns](../../../failed_edges/_data/scan_1105_mr/reruns/)

## Evidence
- ~/Development/algo-scan/`code/scan.py`, `results/scan_mr.csv`, `results/rest.log`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. 10 z-band/Bollinger configs: -8.20% to +6.71% on the 5 seen pairs; all 10 lose on the 16 holdout pairs; DSR max 0.175. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
