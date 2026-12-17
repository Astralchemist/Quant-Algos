# MB-002 Vendor-G2 gold day-extreme fade reconstruction

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-002 Vendor-G2 gold day-extreme fade reconstruction: DEAD; failure mode NOSIG (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ SELECT) |
| Market | XAUUSD |
| Horizon | Hours: time exit after 4 or 24 h |
| Tested | 2026-11-02 09:41-10:30 |
| Pre-registered | no (exploratory grid, fit/test split) |
| Configs / comparisons | 72 configs = window 09-18 x zone {0.15, 0.25} x min range {20, 40 $} x TP {5, 10, 15} x SL {10, 20, 40} x hold {4, 24 h} |
| Source repo | ~/myfxbook-algos (data dir ~/vendor-F1-research) |
| Sample data | IC Markets MT5 ticks · XAUUSD · 2026 (fit before 2026-07-01, test after) · bid/ask ticks · trades per config not summarised · in-sample fit / out-of-sample test (now seen) |
| Latency design | Check every 15 min inside the window · 4-24 h · market · none (15-min decision grid) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The Vendor-G2 vendor account fades gold at the day's extremes. Buying the bottom of the day range and selling the top should pay.

## What it is about
Vendor-G2 is a MyFxBook real account at FBS, 1:1000 leverage, started 2025-08-28 (`systems/Vendor-G2/info.md`). Its rule was inferred as a day-range fade on gold. It is a mean-reversion idea common in retail "buy low, sell high in the range" teaching.

## How it was tested
- `sim_gold.py`: every 15 min, buy in the bottom `zone` of the day range, sell in the top; range >= `min_range`; one trade per side per day (docstring).
- Costs: real spread, $7/lot, swap over 00:00; sized to 3 % DD on fit; fit Jan-Jun, test Jul-Oct.
- Summary output lost (`gold.out` empty, `RUNS.md` row 7).

## Result
- 4 of 72 configs profitable on fit; 2 of those 4 also profitable on test (counted from `gold_grid.csv`, system = Vendor-G2).
- 21 of 72 configs profitable on test (counted from `gold_grid.csv`).

## Why it does not work
- No signal: 68 of 72 configs lose on the fit months, before any selection (counted).
- More configs win on test (21) than on fit (4), which points to noise, not a stable edge (inference).
- The vendor history is short (about 14 months), so the vendor's own record says little (inference).

## What would revive it
A longer vendor record that passes the pull-2 screen, then a pre-registered test on fresh gold data. Otherwise closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx_Vendor-G2`](../../../failed_edges/_data/mfx_Vendor-G2/): [metrics](../../../failed_edges/_data/mfx_Vendor-G2/metrics/), [models3d](../../../failed_edges/_data/mfx_Vendor-G2/models3d/)
- [`vf1_gold_grid_Vendor-G2`](../../../failed_edges/_data/vf1_gold_grid_Vendor-G2/): [metrics](../../../failed_edges/_data/vf1_gold_grid_Vendor-G2/metrics/), [models3d](../../../failed_edges/_data/vf1_gold_grid_Vendor-G2/models3d/)

## Evidence
- ~/myfxbook-algos/sim_gold.py, ~/myfxbook-algos/systems/Vendor-G1/gold_grid.csv, ~/myfxbook-algos/systems/Vendor-G2/info.md, ~/Development/opencode-systems/Vendor-G2/ (page snapshot)
- copies: evidence/MB-002/gold_grid.csv, evidence/MB-002/info.md
