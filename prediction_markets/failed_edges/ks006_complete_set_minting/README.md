# KS-006 Complete-set minting (all six buckets as maker)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-006 Complete-set minting (all six buckets as maker): DEAD; failure mode STRUCT." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | STRUCT |
| Market | Kalshi daily-high temperature events (6 buckets per city-date) |
| Horizon | All 6 legs filled inside a 60 s window, then held to settlement |
| Tested | 2026-09-21 (3.2 h); re-measured 2026-11-06 on the 24 h capture |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 8 events per capture, one 60 s window rule |
| Source repo | ~/kalshi |
| Sample data | Kalshi public API trade prints · 8 events (MIA, LAX, TATL, NY, two dates each) · 2026-09-21 and 2026-11-05/06 · trade timestamps in 60 s windows · 153–1,200 trades per event (Sept), 544–1,131 (Nov) · in-sample |
| Latency design | resting maker bids on all 6 legs · until all fill, then to settlement · maker (limit) · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Rest maker bids on every bucket of an event so the six fills cost under $1. A full set pays exactly $1 at settlement.

## What it is about
"Minting" a complete set is a standard prediction-market idea: the buckets of one event must sum to $1. Buying all of them below $1 locks a profit. It is aimed at market makers and arbitrage bots.

## How it was tested
`02-analysis/fills.py` counts how many distinct legs print a trade inside each 60 s window. A maker set can only complete if all 6 legs trade in the window (`02-analysis/README.md: "fills.py"`).

## Result
- Sept: legs per 60 s window 1.33–1.60; all-6 windows 0.0–5.6%; ≥4 legs 0.0–5.6% (`04-raw-outputs/fills-coarrival__20260921T170854.txt: lines 4-12`).
- Nov 24 h: legs per window 1.20–1.79; all-6 windows 0.0–4.8%; ≥4 legs 0.3–8.3% (`data/final/fills.txt: lines 4-12`).
- "Roughly 1.5 legs arrive per 60s window. You need 6. The set essentially never completes." (`03-findings/04-structured-routes.md: line 17`).

## Why it does not work
Fill co-arrival. Flow is spread thinly across buckets, so only about 1.2–1.8 of 6 legs trade in any minute. The set stays incomplete and the maker holds one-sided inventory instead. (inference) Our own maker fills would be rarer still than these print counts, because queue position is ignored.

## What would revive it
A venue or event type where most legs trade within the same minute. The vault says "needs a venue with tighter leg co-arrival" (private notes `03-Resources/Dead Ends.md: Kalshi section`).

## Evidence
- ~/kalshi/02-analysis/fills.py
- ~/kalshi/03-findings/04-structured-routes.md
- ~/kalshi/04-raw-outputs/fills-coarrival__20260921T170854.txt
- ~/kalshi/data/final/fills.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
