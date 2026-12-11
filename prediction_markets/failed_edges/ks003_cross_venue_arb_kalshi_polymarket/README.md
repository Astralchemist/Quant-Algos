# KS-003 Cross-venue arbitrage, Kalshi ↔ Polymarket

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-003 Cross-venue arbitrage, Kalshi ↔ Polymarket: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi and Polymarket binary contracts on the same event |
| Horizon | Held to settlement once both legs are on |
| Tested | 2026-09-21 (arithmetic only) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 4 illustrative YES/NO price pairs |
| Source repo | ~/kalshi |
| Sample data | No market data: a fee-arithmetic table · Kalshi + Polymarket binaries · not applicable · not applicable · 4 price pairs · not applicable |
| Latency design | when the two books disagree · to settlement · taker on both legs · latency sensitivity: s |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Buy YES on one venue and NO on the other when the two cost less than $1. The pair pays $1 at settlement, so the gap is riskless profit.

## What it is about
Classic cross-venue arbitrage between prediction markets. It is widely taught in prediction-market forums. It is aimed at retail traders with accounts on both venues.

## How it was tested
A cost table only. Gross edge = $1 minus (YES price + NO price). Net = gross minus taker fees on both legs at the 0.07·p·(1−p) rate (`04-raw-outputs/breakeven__20260921T150659.txt: lines 17-26`). No recorded cross-venue prices were used.

## Result
- YES 0.52 + NO 0.46: gross 2.00¢, costs both legs 4.49¢, net −2.49¢ (`00-premise/cost-structure.md: "Cross-venue arb" table`).
- YES 0.60 + NO 0.38: gross 2.00¢, costs 4.33¢, net −2.33¢ (same table).
- YES 0.95 + NO 0.04: gross 1.00¢, costs 1.60¢, net −0.60¢; YES 0.97 + NO 0.02: net −0.34¢ (same table).
- "Books must disagree by >4.5¢ at mid-prices before costs clear" (`00-premise/cost-structure.md: line 28`).

## Why it does not work
Fee floor. Two taker legs cost 4.3–4.5¢ near mid-price, against a typical 1–2¢ gross gap. (inference) Liquid events rarely diverge by 4.5¢ for long enough to fill both legs. Settlement-rule differences between venues add a basis risk not counted here.

## What would revive it
A much cheaper fee tier on both venues, or recorded gaps larger than 4.5¢ that persist long enough to fill. The vault lists "only on a much cheaper fee tier" (private notes `03-Resources/Dead Ends.md: Kalshi section`).

## Evidence
- ~/kalshi/00-premise/cost-structure.md
- ~/kalshi/04-raw-outputs/breakeven__20260921T150659.txt
- ~/kalshi/05-reference/open-questions.md ("Not worth revisiting")
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
