# MB-001 Vendor-G1 breakout reconstruction on IC gold ticks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-001 Vendor-G1 breakout reconstruction on IC gold ticks: DEAD; failure mode SELECT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | SELECT (+ COST) |
| Market | XAUUSD |
| Horizon | Seconds: time exit after 60 or 300 s |
| Tested | 2026-11-02 09:41-10:30 |
| Pre-registered | no (exploratory grid, fit/test split) |
| Configs / comparisons | 108 configs = window {08-18, 14-18} x break {0, 0.3, 1.0 $} x TP {0.5, 0.75, 1.5} x SL {1, 2.5, 5} x hold {60, 300 s} |
| Source repo | ~/myfxbook-algos (data dir ~/vendor-F1-research) |
| Sample data | IC Markets MT5 ticks · XAUUSD · 2026 (fit before 2026-07-01, test after; tick file now a dangling symlink) · bid/ask ticks · about 22-26 trades per month per config · in-sample fit / out-of-sample test (now seen) |
| Latency design | Trigger on the first tick breaking the day high/low by `brk` · 60-300 s · market (buy ask, sell bid) · ms (no latency model recorded) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The Vendor-G1 vendor EA (+2,936 %, PF 3.14) trades gold breakouts held for seconds. A rebuilt breakout rule at IC costs should earn the same.

## What it is about
Vendor-G1 is a MyFxBook vendor account, 2.4 years old, XAUUSD only, max hold 9 s (`systems/Vendor-G1/spec.md`). The spec infers a short-term momentum breakout with a hard $24 stop and fast break-even. It is a high-return gold scalp aimed at retail EA buyers.

## How it was tested
- `sim_gold.py`: first tick that breaks the running day high (low) by `brk` buys (sells); exit at +TP / -SL or after `hold` (docstring).
- Costs: real tick spread, $7/lot, swap if held over 00:00; 1 lot = 100 oz (docstring).
- Configs picked on Jan-Jun, checked on Jul-Oct; each sized to 3 % max DD on fit (docstring).
- Vendor overlap (recall/precision vs vendor's 2026 trades) also scored.
- The printed summary was lost: `gold.out` is empty (`RUNS.md` row 7). Only `gold_grid.csv` remains.

## Result
- 29 of 108 configs profitable on fit; 5 of those 29 also profitable on test (counted from `gold_grid.csv` fit_pnl, test_pnl, system = Vendor-G1).
- First config ((8,18), 0.0, 0.5, 1.0, 60): fit annualised -7.16 %, test return -5.69 %, vendor recall 0.83 (`gold_grid.csv` row 2).
- Same rule family on the 2023-2024 pre-registered holdout: all 18 variants lost (DK-004, DK-005).

## Why it does not work
- Selection: only 5 of 29 fit-winners survive the test months, which looks like chance (inference).
- Cost floor: at $0.5-0.75 targets the breakout is about break-even before costs (`~/duka/PREREGISTERED_gold_burst_v2.md`).
- High vendor overlap (recall 0.83) did not carry the vendor's profit, so the entry alone is not the edge (inference).

## What would revive it
Nothing; closed by the pre-registered holdouts DK-004 to DK-006.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx_Vendor-G1`](../../../failed_edges/_data/mfx_Vendor-G1/): [metrics](../../../failed_edges/_data/mfx_Vendor-G1/metrics/), [models3d](../../../failed_edges/_data/mfx_Vendor-G1/models3d/)
- [`vf1_gold_grid_Vendor-G1`](../../../failed_edges/_data/vf1_gold_grid_Vendor-G1/): [metrics](../../../failed_edges/_data/vf1_gold_grid_Vendor-G1/metrics/), [models3d](../../../failed_edges/_data/vf1_gold_grid_Vendor-G1/models3d/)

## Evidence
- ~/myfxbook-algos/sim_gold.py, ~/myfxbook-algos/systems/Vendor-G1/gold_grid.csv (copy of ~/vendor-F1-research/gold_grid.csv), ~/myfxbook-algos/systems/Vendor-G1/spec.md, ~/myfxbook-algos/RUNS.md row 7
- copies: evidence/MB-001/gold_grid.csv, evidence/MB-001/spec.md
