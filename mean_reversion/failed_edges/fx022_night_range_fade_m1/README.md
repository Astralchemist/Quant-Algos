# FX-022 Night range fade on M1 (CAD/AUD pairs)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-022 Night range fade on M1 (CAD/AUD pairs): DEAD; failure mode COST (+ POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ POWER) |
| Market | FX: 5 CAD/AUD pairs (mega_sweep/CONCLUSIONS.md: Setup) |
| Horizon | Overnight (start 22:00 server, close 04:00-06:00 server; inference from config keys "start=1320 close=360/240" in `mega_sweep/score_any.out`: lines 36-43) |
| Tested | 2026-11-08 (12:13 mtime, RUNS.md: #31); audit 15:54 (RUNS.md: #39) |
| Pre-registered | no prereg file; frozen rules in `mega_sweep/CONCLUSIONS.md` |
| Configs / comparisons | 7,200, each with a random-direction twin (mega_sweep/CONCLUSIONS.md: Results table) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 bid/ask · 5 CAD/AUD pairs · 2007-2025 · M1 · 250-1,000+ trades/yr per config (`mega_sweep/score_any.out`: lines 32-33) · discovery 2007-16, check 2017-25 |
| Latency design | M1 · minutes to hours overnight · limit-style band entries with pip TP/SL (inference from config keys) · s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Fading small moves out of the quiet overnight range, with a few-pip target, earns money on CAD/AUD pairs.

## What it is about
The "night scalper" EA idea sold widely to retail traders: many tiny wins in the Asian session. It is the M1 version of FX-001.

## How it was tested
- `mega_sweep/families.py fade`, worst-case costs, crisis windows, random-direction null (mega_sweep/CONCLUSIONS.md: Setup).
- Audit: "gross" for this family means 1x observed bid/ask (PROTOCOL_REPORT.md: claim 6).

## Result
- "No config is positive in any period; ~-100 R/yr" (mega_sweep/CONCLUSIONS.md: Results table, row 3).
- Best R/yr: real -97.46, null -103.10 (`mega_sweep/score_any.out`: lines 26-27).
- At 1x observed spread: check-positive share 0.000, median -0.0884 R/trade (`protocol_2026-11-08/audit.out`: lines 37-38).
- Power: "even a planted +0.2 R/trade edge passes the frozen rule only 8% of the time at prior cost" (PROTOCOL_REPORT.md: claim 6).
- Earlier, outside this repo: "Vendor-F1/ICM night fades have gross edge positive in all 15 years (~1.3 pips/trade) but IC costs (~1.3) eat it" (AGENT_NOTES_CLAUDE.md: section 4).

## Why it does not work
- Cost floor. Even at the observed bid/ask, with no extra cost, every config loses (median -0.088 R per trade).
- The "0 survivors" count itself says little: the frozen rule would miss a real +0.2 R edge 92% of the time.

## What would revive it
All-in cost well below the ~1.3 pip gross edge, shown on a raw-spread venue. Not available here.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_common`](../../../failed_edges/_data/mega_common/): [reruns](../../../failed_edges/_data/mega_common/reruns/)
- [`night_fade_m1`](../../../failed_edges/_data/night_fade_m1/): [reruns](../../../failed_edges/_data/night_fade_m1/reruns/)

## Evidence
- ~/Development/algo-scan/mega_sweep/families.py, families.log, score_any.out, CONCLUSIONS.md; protocol_2026-11-08/audit.out
- copies under [evidence/](evidence/)
