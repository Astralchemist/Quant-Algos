---
tags: [finding]
date: 2026-09-26
confidence: medium
domain: quant
---

# Expert Advisor Audit

The MT5 Expert Advisor in `Expert-Advisor-trading-bot` (`bot.mq5`) was checked on
2026-09-26, after an outside bug report. It turned out to trade a different strategy from
the one its README describes.

## Claim
Before 2026-09-26, the EA on `main` read its price and MACD arrays oldest-first. It
therefore **sold on bullish MACD crosses**. Its break-even never ran, and if it had run it
would have been measured the wrong way for sells. Pending sell limits could stack without
limit, and the daily loss limit was not daily. **Any backtest or live result from that code
is a result of the opposite signal**, not of the strategy in the README.

**Confidence is medium.** Every bug was found by reading the code against the MQL5
documentation. None of the MQL5 has been compiled or run in the Strategy Tester, because
this Mac has no MetaTrader.

## How it came up
- **Issue [#1](https://github.com/Astralchemist/Expert-Advisor-trading-bot/issues/1),**
  opened 2026-08-07 by arakas4488-cmd, who found it by reading the code. Its title: "Pending
  sell-limit orders can stack without bound (no OrdersTotal() check); daily loss limit never
  resets".
- **Answered 2026-09-26, seven weeks late.** The reply apologised for the delay, confirmed
  both claims and pointed to PR #2. It was posted as one continuous plain paragraph.
- **Both claims hold.** The reporter's "roughly every candle" overstates the first one,
  because a new order also needs a fresh MACD cross. The second is worse than reported:
  a restart or a timeframe change resets the day's loss count, and resting orders can still
  fill after the limit trips.
- **The audit continued past the issue** using the general notes in `03-Resources`, which
  found the other bugs below.

## Evidence: each bug, how it was established, and its fix
| # | bug | how it was established | fix | commit |
|---|---|---|---|---|
| 1 | Pending sell limits stack: `OnTick` checks only `PositionsTotal()`, never `OrdersTotal()`, and orders have no expiry | issue #1, code read | one resting sell limit at a time (`CountPendingOrders`); unfilled ones cancelled after `PendingExpiryMinutes` = 30; all cancelled when the daily limit trips | `671e644` (PR #2) |
| 2 | The daily loss limit is set once in `OnInit` and never resets; once tripped, trading stays off until a manual restart | issue #1, code read | `ResetDailyBalanceIfNewDay` resets at the start of each server day and turns trading back on | `671e644` (PR #2) |
| 3 | **Arrays read oldest-first.** `CheckMACD` and `DetectBearishZone` treat `[0]` as the current bar, but without `ArraySetAsSeries` index 0 is the oldest. The MACD check fires on a bullish cross and the candle pattern is read backwards | code read, confirmed in the MQL5 docs | read newest first | `da4df75` |
| 4 | Break-even risk distance has the wrong sign for sells: once running, it would move the stop to entry on the first tick of profit | found while fixing 5 | sign fixed, in its own commit before 5 | `5bad67f` |
| 5 | Break-even never runs: `ManagePositions()` sits at the end of `OnTick`, which returns early whenever a position is open | code read | runs first on every tick | `42c7a8d` |
| 6 | The daily loss baseline lives only in memory, so a restart or timeframe change wipes the day's losses | [[Alerts Must Not Fire on the Past]], rule 2 | saved in MT5 terminal global variables | `384191f` |
| 7 | `ORDER_FILLING_IOC` hard-coded on pending orders; some brokers reject it | [[Trust the Live System Over the Schema]]. **Not verified live** | uses a filling mode the symbol allows | `4437027` |
| 8 | README claims what the code lacks: a configurable timeframe (fixed at M1), trailing stops, volume confirmation on the fair value gap, configurable spread and 5% risk caps (both hard-coded), duplicate-order prevention. `config.json` is never read | [[Scope the Promise, Not the Code]] | README rewritten to match the code; warns that `test-function.py` places real orders | `576ef9b` |
| 9 | A PyPI publish workflow with no Python package in the repo, so any release fails | repo has no `pyproject.toml` or `setup.py` | workflow removed | `85f7d87` |
| 10 | `test-function.py` sends market orders on whatever account is logged in | code read | refuses unless `trade_mode == ACCOUNT_TRADE_MODE_DEMO` (0, confirmed from the package). The check sits inside `place_test_order()`, so importers are covered | `246856c` |

**Added, not fixes:**
| change | detail | commit |
|---|---|---|
| Daily loss limit on **equity** | open losses now count, and open positions are closed when it trips, not only pending orders | `bf8e092` |
| **Drawdown kill switch** | `MaxDrawdownPercent`, default 15% below peak equity. It stays tripped across restarts and new days. To reset, delete both `…_KillSwitch` and `…_PeakEquity` in Tools → Global Variables (F3), then restart. Deleting only the first trips it again at once. Withdrawals count as drawdown | `d6d50f2` |
| **MIT licence** | the README claimed MIT but no file existed. "Copyright (c) 2024 Astralchemist": 2024 is the first publish, and all code came from that account | `f37d377` (PR #4) |

## Where it stands (2026-09-26)
| where | contents | state |
|---|---|---|
| Issue #1 | the report | open. Closes automatically when PR #2 merges ("Fixes #1") |
| PR [#2](https://github.com/Astralchemist/Expert-Advisor-trading-bot/pull/2) `fix/pending-orders-and-daily-reset` | bugs 1–2, one commit | open, **not compiled** |
| PR [#3](https://github.com/Astralchemist/Expert-Advisor-trading-bot/pull/3) `fix/audit-followups` | bugs 3–10 plus equity limit and kill switch, 10 commits, one fix per commit, each pushed on its own | open, **not compiled**, stacked on #2 |
| PR [#4](https://github.com/Astralchemist/Expert-Advisor-trading-bot/pull/4) | MIT licence | **merged** as `f37d377` |

PRs #2 and #3 together change 4 files, +351 / −132 lines, mostly `bot.mq5`. Local clone:
`~/Development/Expert-Advisor-trading-bot`.

## Caveats
- **Nothing in MQL5 has been compiled.** The only change that has run in any form is the
  demo guard in `test-function.py`, and that ran against a stub `MetaTrader5` module
  (the real package is Windows-only). A demo account passed, while real, contest and
  unreadable accounts sent no orders.
- **Fix 3 changes which trades the bot takes.** It is the largest behaviour change and the
  first thing to watch in the Strategy Tester.
- **The new position-closing code** (`bf8e092`, `d6d50f2`) is the riskiest new code.
- **15% is a placeholder,** not a registered number.
- **What would overturn the claim:** a Strategy Tester run on the old `main` showing sells
  on bearish crosses. That would mean the arrays were already series-ordered through
  something the code read missed.

## Implication
- **Keep old results; don't overwrite them.** If anyone ran the old code (the repo has 23
  stars), their results measure the flipped signal. Record them as that.
  → [[Negative Results Are Results]]
- **The EA has no automated tests.** A known-answer test on the MACD cross direction would
  have caught bug 3 on day one. → [[Flipped Inputs Pass Silently]]

## Rejected: the basket-and-hedge recovery plan
**The proposal (2026-09-26):** base the kill condition on equity. With several positions
open, add to the one doing well, close the others, hedge the winner to win back the losses,
and close when total P&L is at or above breakeven.

**Kept:** the equity basis. It became the equity daily limit and the drawdown kill switch
above.

**Rejected, and why:**
- **A same-pair hedge locks P&L in place.** A buy against a winning sell cancels out. It
  recovers nothing and costs spread plus overnight swap, and closing the winner does the
  same thing more cheaply. On a netting account the opposite order simply shrinks the
  position.
- **Closing at breakeven or better doesn't add edge.** It swaps occasional losses for many
  small wins and a rare large loss when a basket never recovers.
  → [[Why Looping Does Not Fix a Negative Edge]] · [[Smoothness Hides the Tail]] (the
  Dutch High-Vol martingale: 77% win rate, 2.13% drawdown)
- **Adding to trades means more open risk.** It undoes the one-position limit from PR #2.
  Pyramiding suits trend-following, but this EA sells reversals at resistance with a fixed
  target.
- **If it's ever tried:** as a separate variant, counted as another trial and judged on its
  worst basket, not its win rate.

**Kill switch vs kill condition.** A kill switch is live risk control. A kill condition is
a rule written before backtesting that decides whether the strategy is retired. The EA now
has the first but not the second. → [[Pre-Registered Kill Conditions]]

## Still open
- [ ] Install MetaTrader 5 for macOS (metatrader5.com, includes MetaEditor) so PRs #2 and #3 can be compiled from the command line #blocking
- [ ] Strategy Tester run of PRs #2 + #3 on "every tick based on real ticks", on a demo account you log into yourself
- [ ] Merge PR #2, then PR #3; issue #1 closes with #2
- [ ] Write the retirement kill condition before any backtest. Examples: equity 15% below peak; profit factor under 1.2 after 200 trades; doesn't beat the same rules with the signal flipped
- [ ] Licence holder: keep "Astralchemist", or use a legal or company name?

**The rest of the 2026-09-26 advancement list, not acted on yet:**
- [ ] Count every MT5 optimizer run as a trial and publish the count beside any backtest. This public repo is the most visible place to start. → [[Count Your Own Trials]] · [[The Deflated Sharpe Ratio]]
- [ ] Skip trades where the spread eats the target. The filter allows 3 pips, but the M1 support-to-resistance gap can be only a few pips, so set a minimum stop-distance-to-spread ratio. → [[Maker vs Taker Economics]]
- [ ] Log price 1, 5, 15 and 60 minutes after each fill. A sell limit at resistance fills exactly when price breaks through. → [[Adverse Selection]] · [[Markout]]
- [ ] Report the largest loss, the worst losing streak and maximum adverse excursion beside the win rate. → [[Smoothness Hides the Tail]]
- [ ] Register the splits (EURUSD vs GBPUSD, and each session) before looking. → [[Single-Regime Evidence]] · [[Pooled Numbers Hide Sign Flips]]
- [ ] Regime filter from `Expert-Advisor-v0.5.1`: trade the reversal only when Hurst < 0.5. It counts as another trial
- [ ] Independent backtest outside MT5. LEAN's limit fills are optimistic, so treat them as a best case. → [[LEAN — Orders, Fills and Fees]]
