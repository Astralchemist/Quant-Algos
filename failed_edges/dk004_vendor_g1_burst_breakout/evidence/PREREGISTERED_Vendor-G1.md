# Pre-registered: Vendor-G1 "burst breakout" reconstruction

Frozen 2026-11-03, before any 2023-2024 XAUUSD data (ticks or candles) was
downloaded (count of 2023-2024 gold files on the research server at freeze time: 0).
Discovery data used to find the rule: IC M1 bars 2025-01..2026-10 and IC ticks
2026-04..2026-10, labelled with the vendor's trades from 2025-01 onward
(systems/Vendor-G1/crack_filter.py, crack_ticks.py). The vendor's 2024 trades
were never used.

## Rule (all variants)

- XAUUSD, Monday-Thursday, server time 08:00:00-17:59:59 (server = New York + 7 h).
- Day high/low: bid, from 00:00 server that day (00:00-07:59 from M1 bid candles,
  from 08:00 updated tick by tick).
- Buy trigger: a tick whose bid exceeds the running day high AND whose mid has
  risen >= X dollars over the previous 10 seconds. Sell trigger: mirror (new low,
  mid fell >= X in 10 s).
- Pause condition (if P > 0): the running high (low) had not been raised for at
  least P minutes before the trigger tick.
- At most one buy and one sell per day (the first trigger of each side).
- Execution: entry at the first tick at least 250 ms after the trigger (latency),
  buy at ask, sell at bid. Prices = Dukascopy mid plus/minus half the IC gold
  spread (median per server hour from IC 2026 ticks).
- Exit: TP or SL in dollars, or at the max hold time, whichever comes first,
  measured on the closing side (bid for longs, ask for shorts).
- Costs: $8 per lot round trip (as observed on the live IC account), 1 lot = 100 oz.
  No swap (all trades close the same day).

## Frozen variants (3 x 2 x 2 = 12; every one is reported)

- X (10-second burst): 1.5, 2.0, 2.5 dollars
- P (pause): 0, 15 minutes
- Exit E1: TP 0.50, SL 2.50, max 60 s.  Exit E2: TP 0.75, SL 2.50, max 300 s.

## Holdout and pass criteria

Holdout: 2023-01-01 .. 2024-12-31, Dukascopy ticks 08-18 server + M1 candles
for the pre-08:00 range. Run once.

A variant passes only if ALL hold:
1. Net P&L after spread and commission > 0.
2. Net positive in both 2023 and 2024.
3. One-sided t-test of daily net P&L > 0, p < 0.05 after a Holm correction across the 12 variants.
4. Stress (spread x 2 AND latency 1000 ms): net > 0.
5. Between 5 and 40 trades per month.

Reported, not pass/fail: win rate, worst year % at 3%-max-DD sizing (the
user's flexible goal: >= -1.2 %), overlap with the vendor's real trades of
2024-06..2024-12 (same day and side; the vendor's account starts 2024-06).
