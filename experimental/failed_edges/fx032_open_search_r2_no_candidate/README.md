# FX-032 Open search round 2: no candidate in 1,000,000 configs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-032 Open search round 2: no candidate in 1,000,000 configs: DEAD; failure mode NOSIG (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ SELECT) |
| Market | FX: 19 pairs (AUDCAD not drawn as a single pair) |
| Horizon | 6-600 bars by draw (prereg ranges) |
| Tested | 2026-11-08 17:05-18:10 (RUNS.md: #47) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_search_r2.md`, sha256 e06eaff3700e4262e6966beb2168f802f38afd2b0eacbc19a5a4b277675e0c50) |
| Configs / comparisons | 1,000,000 real + 1,000,000 twins (`protocol_2026-11-08/search_r2/NO_CANDIDATE.json`) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1, observed spread + broker swap (PRIOR) · 19 FX pairs · 2007-2025 · H1 · per-config n not stored in a report · search in-sample; 2026 holdout for 10 pairs stays sealed |
| Latency design | H1 bar close · hours to weeks · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
With swap charged and a "beat your own twin" rule, the same search space still holds a ready FX algo (prereg: "What changed").

## What it is about
A second, stricter round of the open search after round 1's candidate showed no direction.

## How it was tested
- Same engines, space, data and spread cost as round 1. Swap charged at the worse side (prereg: "What changed", items 1-3).
- Pass: real t > Bonferroni bar AND t of (real - own twin) > bar; n >= 200; both halves positive (prereg: "PASS").

## Result
- "BUDGET EXHAUSTED: no candidate in 1,000,000 configs" (`protocol_2026-11-08/search_r2.log`: last line).
- Final bar t 5.33 (`protocol_2026-11-08/search_r2/NO_CANDIDATE.json`).
- Every high-t config was a grid basket. Margin over its twin was "at most t of about 2.4, median about 0.9" (PROTOCOL_REPORT.md: round 2 section).
- "The largest margins over the twin came from configs that lose heavily themselves (t -20 to -42)" (PROTOCOL_REPORT.md: round 2 section).

## Why it does not work
- No signal. High real t came from structure; against its own twin no config cleared about t 2.4.
- A million draws from one space mostly measure luck and structure, not edge.

## What would revive it
"a different kind of edge, not more draws from this space" (PROTOCOL_REPORT.md: round 2 section).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mega_grid_search_r2`](../../../failed_edges/_data/mega_grid_search_r2/): [metrics](../../../failed_edges/_data/mega_grid_search_r2/metrics/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_search_r2.md, search_r2.sha256, search_r2.py, search_r2.log, search_r2/NO_CANDIDATE.json
- copies under [evidence/](evidence/)
