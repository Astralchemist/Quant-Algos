# KS-007 Dual hedge (rest 6 maker bids, take the stragglers)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-007 Dual hedge (rest 6 maker bids, take the stragglers): DEAD; failure mode STRUCT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | STRUCT (+ COST) |
| Market | Kalshi daily-high temperature events (6 buckets) |
| Horizon | Minutes to complete the set, then held to settlement |
| Tested | 2026-09-21; viability table re-printed 2026-11-06 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 5 rows (2–6 maker legs filled) at a 6¢ set margin, checked against 8 events' co-arrival |
| Source repo | ~/kalshi |
| Sample data | Kalshi trade prints for co-arrival plus fee arithmetic · 8 events per capture · 2026-09-21 and 2026-11-05/06 · 60 s windows · 153–1,200 trades per event · in-sample |
| Latency design | resting maker bids, then taker on unfilled legs · minutes, then to settlement · maker + taker · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Rest maker bids on all 6 buckets. Whatever does not fill, buy as taker. The set still clears a profit at a 6¢ margin.

## What it is about
A fallback for complete-set minting (KS-006): accept some taker cost to finish the set. It is aimed at the same market-making bot.

## How it was tested
`02-analysis/fills.py` computes the completion cost of taking the missing legs and the net per set at a 6¢ margin (`04-raw-outputs/fills-coarrival__20260921T170854.txt: lines 14-22`). The viable rows are then compared with how often that many legs actually trade in 60 s.

## Result
- 4 maker legs filled: completion $0.0418, net +$0.0181, viable; 3 filled: completion $0.0628, net −$0.0028, not viable (`04-raw-outputs/fills-coarrival__20260921T170854.txt: lines 17-22`).
- "Needs ≥4 of 6 legs filled as maker. That happens 0–5.6% of the time." (`03-findings/04-structured-routes.md: lines 30-31`).
- Nov 24 h: ≥4 legs traded in 0.3–8.3% of windows (`data/final/fills.txt: lines 5-12`).

## Why it does not work
Fill co-arrival plus the taker fee. Only the rows with 4+ maker fills pay. Those rows occur in at most 5.6% (Sept) or 8.3% (Nov) of windows. "The profitable region of this table is the region the market does not visit." (`03-findings/04-structured-routes.md: lines 31-32`).

## What would revive it
Leg co-arrival with 4 or more of 6 legs filling as maker in most windows, on a fresh capture. Not seen on Kalshi daily-high events.

## Evidence
- ~/kalshi/02-analysis/fills.py
- ~/kalshi/03-findings/04-structured-routes.md
- ~/kalshi/04-raw-outputs/fills-coarrival__20260921T170854.txt
- ~/kalshi/data/final/fills.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
