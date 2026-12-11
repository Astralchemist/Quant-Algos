# EA-001 Basket-and-hedge recovery for an MT5 Expert Advisor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="EA-001 Basket-and-hedge recovery for an MT5 Expert Advisor: DEAD (ruled out by argument; never backtested); failure mode STRUCT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD (ruled out by argument; never backtested) |
| Failure mode | STRUCT (+ COST) |
| Market | Retail FX via MetaTrader 5 (the EA trades M1 reversals; EURUSD and GBPUSD named in the audit) |
| Horizon | Until the basket's total P&L returns to breakeven or better |
| Tested | 2026-09-26 (design review only) |
| Pre-registered | no (not tested) |
| Configs / comparisons | none; one proposal reviewed against arithmetic |
| Source repo | private notes `01-Projects/Trading-Strategy-Library/Expert Advisor Audit.md` (EA code: GitHub Astralchemist/Expert-Advisor-trading-bot, `bot.mq5`); nothing on the research server |
| Sample data | none (no backtest or live data was used) · not applicable · not applicable · not applicable · 0 trades · not applicable |
| Latency design | on each tick of open positions · minutes to days · market orders (add, close, hedge) · latency sensitivity: none |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
With several positions open, add to the winner, close the losers, hedge the winner, and close the whole basket at breakeven or better. This "recovers" losses.

## What it is about
Basket recovery and hedging-to-recover are common in retail MT5 Expert Advisors and grid or martingale systems sold to retail traders. It was proposed on 2026-09-26 as the EA's kill condition (`Expert Advisor Audit.md: lines 91-94`). It is aimed at retail FX traders running vendor-style EAs.

## How it was tested
Not tested. It was reviewed against position arithmetic and existing notes. The equity basis was kept as a daily limit and drawdown kill switch (`Expert Advisor Audit.md: lines 96-97`).

## Result
- No trading numbers: not recorded.
- "A same-pair hedge locks P&L in place … It recovers nothing and costs spread plus overnight swap" (`Expert Advisor Audit.md: lines 100-103`).
- "Closing at breakeven or better doesn't add edge. It swaps occasional losses for many small wins and a rare large loss" (`same file: lines 104-105`).
- Comparison cited there: a disclosed martingale with a 77% win rate and 2.13% max drawdown. The drawdown is low only because losses were unrealised (private notes `03-Resources/Smoothness Hides the Tail.md: line 24`).
- Adding to trades undoes the one-position limit from PR #2 (`Expert Advisor Audit.md: lines 108-110`).

## Why it does not work
Mechanics, not signal. A same-pair hedge freezes P&L: it cannot recover anything and adds spread and swap costs. On a netting account it just shrinks the position. Timing the exit at breakeven changes the shape of returns, not their mean. It trades many small wins for a rare large loss. (inference) The mean per trade is still set by the entry signal, which the hedge does not touch.

## What would revive it
Only as a separately counted variant, judged on its worst basket, not its win rate (`Expert Advisor Audit.md: lines 111-112`). It would need a backtest with a kill condition written first.

## Evidence
- private notes `01-Projects/Trading-Strategy-Library/Expert Advisor Audit.md` ("Rejected: the basket-and-hedge recovery plan")
- private notes `03-Resources/Dead Ends.md` ("Quant — from Expert Advisor Audit")
- private notes `03-Resources/Smoothness Hides the Tail.md`
- copies under [evidence/](evidence/)
