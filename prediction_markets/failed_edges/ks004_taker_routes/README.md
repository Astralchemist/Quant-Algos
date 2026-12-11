# KS-004 Taker routes on Kalshi daily-high buckets

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-004 Taker routes on Kalshi daily-high buckets: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi binary contracts (daily-high temperature; the arithmetic is venue-wide) |
| Horizon | Any; the fee is paid per contract on entry |
| Tested | 2026-09-21 (arithmetic); the one empirical taker rule is KS-013 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 5 price levels |
| Source repo | ~/kalshi |
| Sample data | No market data: fee and half-spread arithmetic · Kalshi binaries · not applicable · not applicable · 5 price levels · not applicable |
| Latency design | any · any · taker (market order) · latency sensitivity: none (cost is fixed) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A trader with a view can profit by crossing the spread when a contract looks mispriced.

## What it is about
The default retail approach to prediction markets: form an opinion, hit the ask. It is aimed at retail traders using market orders.

## How it was tested
A table of the edge a taker needs to break even: fee per side 0.07·p·(1−p) plus a 0.50¢ half-spread (`04-raw-outputs/breakeven__20260921T150659.txt: lines 1-8`).

## Result
- Price 0.50: fee 1.75¢, half-spread 0.50¢, breakeven edge 2.25¢, 4.50% of price (`00-premise/cost-structure.md: "Breakeven edge as a TAKER" table`).
- Price 0.90: breakeven 1.13¢; price 0.99: 0.57¢ (same table).
- "At mid-prices you must be right by 2.25 cents of probability just to break even." (`00-premise/cost-structure.md: line 14`).
- "The cost tables (`cost-structure.md`) killed every taker route outright." (`00-premise/question.md: "Second mutation"`).

## Why it does not work
Fee floor. Near mid-price the taker pays about 2.25¢ before being right about anything. Few public views are that much better than the market (inference). The one taker rule tested on data, KS-013, lost 2.62¢ per contract on its holdout.

## What would revive it
A forecast shown, on pre-registered data, to beat the market price by more than the breakeven edge at its price level. KS-013 tried this and failed.

## Evidence
- ~/kalshi/00-premise/cost-structure.md
- ~/kalshi/00-premise/question.md
- ~/kalshi/04-raw-outputs/breakeven__20260921T150659.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
