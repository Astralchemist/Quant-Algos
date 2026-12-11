# KS-008 Delta-neutral subsets (make live buckets, take dead tails)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-008 Delta-neutral subsets (make live buckets, take dead tails): DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi daily-high temperature events (6 buckets) |
| Horizon | Minutes to assemble, then held to settlement |
| Tested | 2026-09-21 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 12 events, one live/dead cut (mid ≥ 5¢ vs < 5¢) |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API book snapshots · 12 city-date events (CHI, LAX, MIA, NY, TATL, TDAL; Sept 21–22) · 2026-09-21 · ~1 s book polls · 12 events · in-sample |
| Latency design | at a snapshot · to settlement · maker on live legs, taker on tails · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Make only the buckets that carry real probability. Take the near-worthless tail buckets, where the fee is tiny, to complete the set at a profit.

## What it is about
A refinement of complete-set minting. The fee 0.07·p·(1−p) shrinks as p → 0, so tails are cheap to take. It is aimed at a market-making bot on bucketed events.

## How it was tested
`02-analysis/fills.py` splits each event's buckets at a 5¢ mid. It sums the maker margin on live legs and the taker cost of the dead legs (`04-raw-outputs/delta-neutral__20260921T162028.txt: lines 1-19`).

## Result
- 3 of 12 events net positive: KXHIGHTATL-26SEP22 +0.1347, KXHIGHTDAL-26SEP22 +0.0366, KXHIGHMIA-26SEP22 +0.0346 (`04-raw-outputs/delta-neutral__20260921T162028.txt: lines 10, 14, 16`).
- The other 9 net between −0.0574 and +0.0079 (marked not viable) (`same file: lines 5-15`).
- "3 of 12 clear, and the margins are cents. Not a business." (`03-findings/04-structured-routes.md: line 47`).

## Why it does not work
Fee floor against a thin margin. In 8 of 12 events the tail-taking cost exceeds the live-leg margin. The ninth failure (KXHIGHNY-26SEP22) nets +0.0079 and is marked not viable (`04-raw-outputs/delta-neutral__20260921T162028.txt: line 12`). (inference) The three positive cases rely on maker fills that KS-006 shows rarely co-arrive.

## What would revive it
A wider maker margin on live legs or a lower taker fee on tails, shown on a fresh capture with real fill rates. Otherwise closed.

## Evidence
- ~/kalshi/02-analysis/fills.py
- ~/kalshi/03-findings/04-structured-routes.md
- ~/kalshi/04-raw-outputs/delta-neutral__20260921T162028.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
