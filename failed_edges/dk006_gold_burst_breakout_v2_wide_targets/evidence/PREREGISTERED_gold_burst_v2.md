# Pre-registered: gold burst breakout v2 (bigger targets, minutes-long holds)

Frozen 2026-11-03, BEFORE any Octa XAUUSD tick from 2016-2022 was exported or evaluated.
(The Octa MT5 tick cache for XAUUSD exists on the research server because a spec probe asked for the
first tick; nothing from it has been read, exported or analysed.)

Why this design (from data already spent, see DATA_LEDGER.md):
- the burst entry copies the Vendor-G1 vendor (70 % of its 2024-H2 days), but at
  $0.50-0.75 targets it was about break-even before costs and lost after costs on
  2023-2024 (all 18 v1 variants failed);
- IC gold costs are about $0.25-0.35 per oz per trade, so a target must be about 5x
  that ($1.5-2+); the user wants holds of seconds to minutes, not hours.
v1 variants stay rejected; this is a new hypothesis with a new holdout.

## Rule (all variants)
- XAUUSD, Mon-Thu, server 08:00:00-17:59:59 (server = New York + 7 h, as at IC and Octa).
- Day high/low on mid prices from 00:00 server (00:00-07:59 computed in MT5 from ticks,
  updated tick by tick from 08:00).
- Buy: a tick whose mid exceeds the running day high AND mid rose >= X $ over the previous
  10 s. Sell: mirror. At most one buy and one sell per day (first trigger of each side).
- Entry at the first tick >= 250 ms after the trigger. Price = Octa mid +/- half the IC gold
  spread (median per server hour from IC 2026 ticks). Exit on the closing side the same way.
- Cost: $8 per lot round trip (IC, measured live), 1 lot = 100 oz. No swap (all intraday).

## Frozen variants (2 x 4 = 8, all reported)
- X (10 s burst): 2.0, 3.0 $
- E4: TP 2.0, SL 2.0, max 10 min
- E5: TP 3.0, SL 3.0, max 20 min
- E6: TP 5.0, SL 3.0, max 30 min
- E7: SL 2.4; once the peak reaches +1.0 the stop moves to +0.10; once the peak reaches
      +2.0 the stop trails 1.0 behind the peak; max 30 min.

## Holdout and pass criteria
Data: Octa demo ticks XAUUSD 2016-07-13 .. 2022-12-31, run once.
A variant passes only if ALL hold:
1. Net P&L after spread and commission > 0.
2. Net positive in at least 5 of the 7 calendar years (2016 counts as a year).
3. One-sided t-test of daily net P&L > 0, p < 0.05 after Holm across the 8 variants.
4. Stress (spread x2, latency 1000 ms): net > 0.
5. 5-40 trades per month.
Also reported: win rate, median hold, worst year % at 3%-max-DD sizing (user goal,
flexible), result per year.
