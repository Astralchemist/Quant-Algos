# KS-010 Bucket-sum taker arbitrage (buy-all / sell-all)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-010 Bucket-sum taker arbitrage (buy-all / sell-all): DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi daily-high temperature events (6 buckets per city-date) |
| Horizon | Instant (one 30 s snapshot), then held to settlement |
| Tested | 2026-11-08 13:14 UTC |
| Pre-registered | no (exploratory; discovery window only) |
| Configs / comparisons | 2 directions (buy-all, sell-all), taker fees on every leg |
| Source repo | ~/kalshi |
| Sample data | Kalshi cross-section snapshots (`xsec.py`) · 21 city-date events, 6 buckets each · 2026-11-06 06:09 → 11-08 13:14 UTC · 30 s snapshots · 59,382 snapshots · discovery window of the 7-day capture (the sealed holdout was not touched) |
| Latency design | each 30 s snapshot · to settlement · taker on all 6 legs · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
When the six bucket asks sum to less than $1, buy them all. When the bids sum to more than $1, sell them all. Either locks a riskless profit.

## What it is about
Dutch-book or "overround" arbitrage on mutually exclusive outcomes. It is a standard check in betting and prediction-market circles. It is aimed at arbitrage bots and retail traders scanning for mispriced sets.

## How it was tested
`02-analysis/bucket_sum.py` on discovery-window cross-section snapshots. Gross gap per $1 set, then net of taker fees 0.07·p·(1−p) per contract (`03-findings/06-bucket-sum.md: lines 3-11`).

## Result
- Sum of mids: median 1.020 (`04-raw-outputs/bucket_sum_1108_1314.txt: line 3`).
- Buy-all gross > 0 in 840 snapshots (1.41%), max 4.00¢; net of fees > 0 in 7 snapshots (0.01%), 3 events, max 0.46¢ (`same file: lines 7-8`).
- Persistence: median 1 snapshot, max 4 (~2 min) (`same file: line 9`).
- Sell-all: every leg bid in only 7,420 of 59,382 snapshots; gross > 0 in 404; net > 0 in 0 (`same file: lines 18-21`).
- Not counted, all adverse: fees round up to 1¢ per order, unknown depth, legging risk across 6 orders (`03-findings/06-bucket-sum.md: lines 10-11`).

## Why it does not work
Fee floor. The buckets carry about a 2¢ overround from the spread. Gross gaps of 1–4¢ almost never survive six taker fees. The best net gap was 0.46¢ before the per-order 1¢ fee rounding, which alone costs at least 6¢ on small orders (`03-findings/06-bucket-sum.md: line 10`).

## What would revive it
Nothing as a taker; closed. Any edge here belongs to a maker resting bids that sum to < $1. That is the adverse-selection question in Study 2 (pending) (`03-findings/06-bucket-sum.md: lines 13-15`).

## Evidence
- ~/kalshi/02-analysis/bucket_sum.py
- ~/kalshi/03-findings/06-bucket-sum.md
- ~/kalshi/04-raw-outputs/bucket_sum_1108_1314.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
