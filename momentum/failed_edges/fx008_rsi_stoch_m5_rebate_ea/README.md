# FX-008 RSI + stochastic M5 "rebate farming" EA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-008 RSI + stochastic M5 'rebate farming' EA: DEAD; failure mode NOSIG (+ COST, BUG)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST, BUG) |
| Market | FX: GBPCAD, EURCAD, AUDCAD |
| Horizon | Minutes to hours (M5 bars; ATR stop and target) |
| Tested | 2026-11-05 |
| Pre-registered | no (code review plus a backtest) |
| Configs / comparisons | 1 rule, plus its reverse |
| Source repo | ~/Development/algo-scan (review only; EA source "not in repo", RUNS.md: #13) |
| Sample data | M5 bars · 3 FX pairs · 2025-2026 · M5 · 2,386 trades · in-sample (no split recorded) |
| Latency design | M5 bar · minutes to hours · pending limit orders (per the review) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
RSI above 50 plus a stochastic oversold cross on M5 gives enough small wins to farm broker volume rebates profitably.

## What it is about
A "rebate farming" EA: trade often to collect per-lot rebates, using a common RSI/stochastic trigger.
This is a retail EA design, the kind sold or shared on MT4/MT5 forums (inference). It is aimed at small accounts on rebate programmes.

## How it was tested
- Code review of RebateFarmingEA_v2 found 10 critical bugs, including a time stop that closed every trade on the next tick (V2_REVIEW.md: "Critical bugs").
- After fixing the look-ahead, the signal was backtested on 2025-2026 M5 data across 3 pairs (V2_REVIEW.md: "Verdict").

## Result
- "-0.33R per trade over 2,386 trades" (V2_REVIEW.md: Verdict).
- "Reversing it is still negative (-0.23R)" (V2_REVIEW.md: Verdict).
- The RSI > 50 + oversold cross combination is "internally contradictory" (V2_REVIEW.md: Verdict).
- Whether this R figure used the ATR-unit convention later found buggy (FX-015) is not recorded.

## Why it does not work
- No signal: both directions lose (-0.33 R and -0.23 R). Only costs separate them.
- The trigger contradicts itself, and RSI was read on the forming bar (V2_REVIEW.md: "Design bugs").
- Frequent M5 trading pays the spread many times. Rebates were not shown to cover it (inference).

## What would revive it
Nothing; closed. "The shell is usable, the signal is not" (V2_REVIEW.md: Verdict).

## Evidence
- ~/Development/algo-scan/V2_REVIEW.md
- copies under [evidence/](evidence/)

## Engine cross-check (LEAN-V (custom-made model))
Long side only, base cost, robustness verdict FAIL on every pair. RSI50 + stochastic cross on H1 (M5 not available): -7.32% median, 0/5 pairs positive, DSR 0. Details: [LEAN-V/README.md](../../../failed_edges/_engines/leanv/README.md).
