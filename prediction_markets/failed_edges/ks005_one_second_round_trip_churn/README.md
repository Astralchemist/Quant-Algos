# KS-005 One-second round-trip churn

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-005 One-second round-trip churn: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi (and Polymarket) short-horizon binaries |
| Horizon | About 1 s per round trip |
| Tested | 2026-09-21 (arithmetic) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3 price levels |
| Source repo | ~/kalshi |
| Sample data | No market data: best-case cost arithmetic · Kalshi binaries · not applicable · not applicable · 3 price levels · not applicable |
| Latency design | every second · ~1 s · taker both legs · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
High-frequency in-and-out trading inside one second, riding the visible volume, can be profitable.

## What it is about
The study's first question: could 1-second round-trip volume on Kalshi and Polymarket be traded, and could volume markers be reverse-engineered (`00-premise/question.md: "Where it started"`). It is aimed at retail scalpers attracted by visible high volume.

## How it was tested
Best case: taker on both legs, one tick crossed each way, zero adverse selection. Count round trips until $10 is gone (`00-premise/cost-structure.md: "The 1-second round-trip fantasy"`).

## Result
- Price 0.50: fee 0.7000 + spread 0.4000 = 1.1000 per round trip; 9 round trips; yield −99.0% (`00-premise/cost-structure.md: churn table`).
- Price 0.90: total 0.3622 per round trip, 27 round trips, −97.8%; price 0.99: 0.2160, 46 round trips, −99.4% (same table).
- "$10 of capital is gone inside four hours even when every single trade breaks even on price." (`00-premise/cost-structure.md: lines 41-42`).

## Why it does not work
Fee floor. Each round trip pays two taker fees plus the spread, and nothing comes back even with perfect price luck. Churn is the whole loss (`00-premise/cost-structure.md: line 42`).

## What would revive it
Nothing; closed.

## Evidence
- ~/kalshi/00-premise/cost-structure.md
- ~/kalshi/00-premise/question.md
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
