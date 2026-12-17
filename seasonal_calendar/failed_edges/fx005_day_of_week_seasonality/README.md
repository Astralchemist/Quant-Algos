# FX-005 Day-of-week and hour seasonality

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-005 Day-of-week and hour seasonality: DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD; XAUUSD (H1 family only) |
| Horizon | 1 h to 20 days |
| Tested | 2026-11-05 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 120 H1 (`results/rest.log`: "done season 120") + 30 daily (`results/daily/log2`: "done dseason 30") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs (+ gold on H1) · 2006-2025 + 2026 · H1 and D1 · e.g. 2,150 fit trades for (Mon, 00:00, long, 5) (`results/scan_season.csv`: row 1) · fit / validation / test / forward as FX-001 |
| Latency design | Fixed clock time (00, 06, 12 or 18 server, or daily close) · 1, 5 or 24 bars (H1); 1, 5 or 20 days (D1) · market at bar open · none (calendar entry) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A given weekday and hour has a consistent direction, so a fixed long or short at that time earns money.

## What it is about
Calendar seasonality: "Mondays fall", "Friday afternoons rally". It is a common retail and newsletter idea. It is aimed at traders who want a rule with no indicator.

## How it was tested
- `code/scan.py`, family `season`: weekday {Mon..Fri} x hour {0, 6, 12, 18} x side x hold {1, 5, 24} (`code/scan.py`: `cfg_list`, fam "season").
- `code/scan_daily.py`, family `dseason`: weekday x side x hold {1, 5, 20} days (`code/scan_daily.py`: `cfgs`, fam "dseason").
- Same costs and gates as FX-001. Pre-correction run.

## Result
- H1 best fit t: 1.96, config (Thu, 06:00, short, 5). Validation t -1.54, test t -0.73 (`results/scan_season.csv`: max of `fit_t`; read by me).
- D1 best fit t: 0.59, config (Mon, long, 20) (`results/daily/daily_dseason.csv`: max of `fit_t`; read by me).
- Configs passing the fit gate: 0 in both (my count, REPORT.md gate).
- REPORT.md: "daily-family check (all failed)" (REPORT.md: Files).
- A finer hour x weekday map in 2026-11-08 also found no survivor (see FX-037, part A).

## Why it does not work
No signal. The best of 150 calendar configs did not reach fit t 2.0, and its validation t was negative (-1.54).

## What would revive it
Nothing; closed. FX-037 covers the full hour x weekday grid.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`scan_1105`](../../../failed_edges/_data/scan_1105/): [reruns](../../../failed_edges/_data/scan_1105/reruns/)
- [`scan_1105_season`](../../../failed_edges/_data/scan_1105_season/): [metrics](../../../failed_edges/_data/scan_1105_season/metrics/), [reruns](../../../failed_edges/_data/scan_1105_season/reruns/)

## Evidence
- ~/Development/algo-scan/`code/scan.py`, `code/scan_daily.py`, `results/scan_season.csv`, `results/daily/daily_dseason.csv`
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. Day-of-week longs: -11.06% to -5.85% on 5 pairs; DSR max 0.055. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
