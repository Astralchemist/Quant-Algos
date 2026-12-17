# FX-002 Session range breakout (H1)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-002 Session range breakout (H1): DEAD; failure mode NOSIG (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD; XAUUSD |
| Horizon | 8-72 h |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory; splits fixed in REPORT.md, no prereg file) |
| Configs / comparisons | 4,050 (`results/rest.log`: "done brk 4050") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · n trades per config in `results/scan_brk.csv` · fit 2006-15 / validation 2016-20 / test 2021-25 / forward 2026 |
| Latency design | H1 bar close at 07, 08, 12, 13 or 14 server · 8, 24 or 72 h · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A close beyond the high or low of the prior 3-48 hours at a session open (London or New York) predicts the next move, either as a follow or a fade.

## What it is about
The opening-range breakout. Traders watch the Asian range and buy or sell when London or New York breaks it.
It is a staple of retail trading courses and many commercial EAs (inference). It is aimed at intraday retail FX traders.

## How it was tested
- `code/scan.py`, family `brk`: hour {7, 8, 12, 13, 14} x range length {3..48 h} x buffer {0, 0.1, 0.25 ATR} x follow/fade x TP x SL x hold (`code/scan.py`: `cfg_list`, fam "brk").
- Same costs and gates as FX-001 (REPORT.md: "What was actually run", "Search results").
- These are pre-correction runs (ATR units, inverted swap sign). The t-statistic does not depend on the unit, but swap does affect it (inference).

## Result
- Best fit t across all 4,050 configs: 1.88, config (hour 7, range 12 h, buffer 0.25, fade, TP 1.0, SL 2.5, hold 24). Its validation t was -1.48 and test t -1.17 (`results/scan_brk.csv`: max of column `fit_t`; read by me, not stated in a report).
- Configs passing REPORT.md's fit gate: 0 (my count from `results/scan_brk.csv` using the gate in REPORT.md, lines 66-69).
- The survivors of the whole scan were all 02:00 fade configs (REPORT.md: lines 71-72).

## Why it does not work
- No signal. No config reached the fit-gate t of 2.0, in either direction (best 1.88).
- Both follow and fade were tested, so flipping does not help. Costs flip with the direction.
- Later H1 work found breakout signals do not pay after costs (PROTOCOL_REPORT.md: higher-timeframe section, "Not yet shown").

## What would revive it
Nothing on H1 FX at retail cost; closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)
- [`scan_1105_brk`](../../../failed_edges/_data/scan_1105_brk/): [metrics](../../../failed_edges/_data/scan_1105_brk/metrics/), [reruns](../../../failed_edges/_data/scan_1105_brk/reruns/)

## Evidence
- ~/Development/algo-scan/`code/scan.py`, `results/scan_brk.csv` (1.99 MB, not copied), `results/rest.log`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN)
LEAN agrees on the sign, small positive: +0.019 R/trade vs our replay +0.057 R (h7 L24 fade, hold 72, 567 trades); still below any significance bar. Main cause of differences: LEAN fills a triggered stop at the worse of the stop price and the bar close. Details: [lean/session-breakout/COMPARE.md](../../../failed_edges/_engines/lean/session-breakout/COMPARE.md).

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. h7 L24 fade, long side only: -4.33% median (1/5 pairs), DSR max 0.020. Long-only and UTC hour gates differ from the both-sides server-time rule, so the sign differs from our sim and LEAN. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
