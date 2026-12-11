# Pre-registered: cost-reduction variants of the night fade rule

Frozen 2026-11-03, before any 2006-2010 data was downloaded or seen, and before
any of these variants was simulated on any year.

Context: the 2011-2019 holdout rejected all volume-caution filters
(HOLDOUT_RESULT_2026-11-02.txt). The base rule's result after spread is positive
in all 15 years 2011-2025 (mean +1.32 pips/trade), and commission ($7/lot RT,
~1.0 pip) plus swap (~0.3 pip) consume it. These variants change only costs and
execution, never the signal.

## Signal (identical in every variant)

Mon-Thu at 23:00 server: fade the move of the previous 60 min if |move| >= 3 pips.
TP 4 pips, SL 45 pips. Pairs: GBPCAD, EURAUD, USDCAD (combined).

## Variants: every combination is reported; none is chosen after the fact

- Exit: X4 = flat by 04:00 (base); XR = flat at 23:58, before the 00:00 rollover (never pays swap).
- Entry: M = market at 23:00; L2 = limit 0.2 pip better than the 23:00 price;
  L5 = limit 0.5 pip better. A limit lives 15 minutes; an unfilled limit is no trade, with no cost.
  Fill rule on M1 candles: a buy fills in the first minute whose low ask (mid low + half IC
  spread) <= the limit; a sell fills in the first minute whose high bid (mid high - half IC
  spread) >= the limit. TP/SL are measured from the fill price, starting in the fill minute.
- Commission (USD per lot round trip): C7 (IC Raw today), C5, C3.5.

That's 2 x 3 x 3 = 18 variants. Costs otherwise as sim_candles.py: IC 2026 per-minute
spread profile, IC swap (x3 Wednesday) only if open at 00:00.

## Data and evaluation

- Fresh holdout: 2006-01 .. 2010-12, Dukascopy M1 candles, the same three pairs, run once.
- 2011-2025 is reported alongside, labelled "seen", because the base rule's yearly
  results there are already known.

## Pass criteria (per variant, on the 2006-2010 holdout, three pairs combined)

1. Net pips after commission and swap > 0.
2. Net positive in at least 4 of the 5 holdout years.
3. Still net > 0 with spreads x the worst-month ratio measured on 2006-2010 (stress).
4. The same variant is also net > 0 on 2011-2025 ("seen" data, consistency check).

Also reported, not used to pass or fail: break-even commission per lot for each
exit/entry pair, limit fill rate, trades per month, worst year % at 3%-max-DD sizing
(the user's flexible goal: no year below -1.2 %, outer -1.9 %).
