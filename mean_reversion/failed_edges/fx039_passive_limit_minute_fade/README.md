# FX-039 Minute fade with passive limit-order entry

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-039 Minute fade with passive limit-order entry: DEAD; failure mode STRUCT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | STRUCT (+ COST) |
| Market | FX: USDCAD, GBPCAD, EURAUD, AUDCAD, EURCAD |
| Horizon | 5, 15, 60 minutes after the fill |
| Tested | 2026-11-08 18:47 (RUNS.md: #51) |
| Pre-registered | no (EXPLORATORY; design hashed in `protocol_2026-11-08/passive_fade.sha256`, f548c200d7ef2c65fe2fe68a405afe05ece0bd0cdd193e3e9e8a646e0d55b1ab) |
| Configs / comparisons | 144 cells, Bonferroni t 3.39 (`protocol_2026-11-08/passive_fade.out`: line 7) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 bid/ask · 5 FX pairs · 2007-2025 · M1 · e.g. 70,205 trades for the top cell (`protocol_2026-11-08/passive_fade.out`: line 20) · 2007-16 and 2017-25 (fade direction already seen in FX-038) |
| Latency design | M1 signal · 5-60 min · limit order live 5 min at touch or mid, exit market or mid · ms-s (queue position matters; inference) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Entering the minute fade with a limit order, instead of crossing the spread, removes enough cost to make it profitable.

## What it is about
"Be the maker, not the taker." Passive entry is the standard answer to a cost-bound short-term edge.

## How it was tested
- Limit at the touch or at mid, live 5 minutes. A fill needs the other side to trade through the limit (`passive_fade.py`: docstring).
- Twin: the same cell with a random side through the same passive fills, as the adverse-selection baseline (`passive_fade.py`: docstring).

## Result
- "cells net>0 in BOTH periods: 0" (`protocol_2026-11-08/passive_fade.out`: line 8).
- Median net 2017-25: -1.95 to -3.01 pips per trade; random-side twins -2.10 to -3.30 (`protocol_2026-11-08/passive_fade.out`: lines 13-16).
- Fill rates 0.47-0.69 median by entry type (`protocol_2026-11-08/passive_fade.out`: lines 13-16); 20-76% by cell (PROTOCOL_REPORT.md: passive section).
- "The fade signal adds ~+0.3 pips over random"; "The fills themselves lose ~1.5 pips: adverse selection" (PROTOCOL_REPORT.md: passive section).

## Why it does not work
- Fill model and adverse selection. Under the trade-through rule, fills come only when price runs against the order, costing ~1.5 pips.
- That loss is bigger than the ~0.3 pip signal.
- The verdict rests on a worst-case fill model. M1 data "cannot model queue position" (PROTOCOL_REPORT.md: passive section). Confidence was 60.

## What would revive it
"tick or order-book data (the broker's MT5 tick export) showing passive fills with < 0.5 pip of adverse selection" (PROTOCOL_REPORT.md: passive section).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`passive_fade`](../../../failed_edges/_data/passive_fade/): [metrics](../../../failed_edges/_data/passive_fade/metrics/), [reruns](../../../failed_edges/_data/passive_fade/reruns/), [models3d](../../../failed_edges/_data/passive_fade/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/passive_fade.py, passive_fade.sha256, passive_fade.out, passive_fade_cells.csv
- copies under [evidence/](evidence/)


## 3D view
![FX-039](chart.png)

`signal_x_horizon_net1725_mid_market_F0.png` from the 3D model of this study.
