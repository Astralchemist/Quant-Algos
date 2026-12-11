# FX-041 POI zones (FVG, order block, S/R, supply/demand) react differently from random

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-041 POI zones (FVG, order block, S/R, supply/demand) react differently from random: DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: 19 pairs |
| Horizon | 12 H1 bars (H1 zones) to 960 H1 bars (yearly zones) |
| Tested | 2026-11-08 19:05 (RUNS.md: #53) |
| Pre-registered | no (recognition only; definitions in the script docstring, hashes in `protocol_2026-11-08/poi_census.sha256`) |
| Configs / comparisons | About 84 comparisons, |z| > 3.2 bar (`poi_census.py`: docstring, "Multiplicity") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1, resampled to H4/D/W/M/Y · 19 FX pairs · 2007-2025 · about 1.3M POIs (PROTOCOL_REPORT.md: census) · 2007-16 and 2017-25 |
| Latency design | H1 bar close after the zone is confirmed · zone horizon · none (no trades) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Fair-value gaps, order blocks, support/resistance and supply/demand zones hold or react better than random price locations.

## What it is about
"Points of interest" are the zone vocabulary of ICT and smart-money-concepts (SMC) teaching. Traders mark zones top-down and wait for a reaction.

## How it was tested
- `poi_census.py` v2. Each zone gets a random twin of the same type, side and width at a shuffled distance (`poi_census.py`: docstring).
- Measures: trigger rate, held rate, reaction (MFE - MAE in ATR).
- v1 had a confluence-window bug (0 confluent cases); fixed in v2, v1 output kept (PROTOCOL_REPORT.md: census).

## Result
- Zones are recognisable: e.g. H1 FVG 558 and OB 562 per pair per year (`protocol_2026-11-08/poi_census.out`: lines 29, 31).
- 85-93% of zones are revisited, and twins at the same distances are revisited at the same rate (PROTOCOL_REPORT.md: census).
- "cells with |z_react| > 3.2 in BOTH periods, same sign: 0" (`protocol_2026-11-08/poi_census.out`: line 125).
- Confluence makes it worse: H1 real confluent reaction +0.013 vs non-confluent +0.208; H4 -0.225 vs +0.098. Twins show the opposite (`protocol_2026-11-08/poi_census.out`: lines 128-135).

## Why it does not work
- No signal at the zone. Real zones react like random twins; no cell clears |z| 3.2 in both periods.
- The trigger rate comes from distance, not from the zone.

## What would revive it
Nothing for these definitions. The pre-registered HTF follow-up also failed (FX-043).

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/poi_census.py, poi_census.sha256, poi_census.out, poi_census_v1_confluence_bug.out
- copies under [evidence/](evidence/)
