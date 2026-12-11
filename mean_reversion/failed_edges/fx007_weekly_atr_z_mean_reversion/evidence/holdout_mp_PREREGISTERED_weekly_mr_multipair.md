# PRE-REGISTRATION: weekly ATR-z MR, multi-pair breadth holdout

Frozen 2026-11-06, BEFORE any holdout file was downloaded. Run ONCE.
Scoring: holdout_mp/mp_eval.py + code/mr_engine.py + code/scan.py (sha256 in prereg_mp.sha256).

## Question
The 3-pair candidate earns ~+0.085 R/trade, ~1.1 R/month, monthly mean/sd 0.28
(true stop-R, seen data). Does the SAME rule, unchanged, keep a positive edge on
pairs it was never built on, and does breadth raise monthly R enough for a
one-month prop challenge?

## Holdout data (fresh)
Dukascopy H1 bid/ask candles, 2007-01-01 .. 2025-12-31, converted to IC server
time (New York + 7 h). 16 pairs, fixed list, chosen for liquidity, NOT for any
result:

EURUSD GBPUSD USDJPY USDCHF AUDUSD NZDUSD EURGBP EURJPY GBPJPY AUDJPY EURCHF
AUDNZD GBPAUD NZDCAD EURNZD GBPCHF

Seen status: none of these pair-years has been evaluated for this rule.
(2026 IC bars of 9 of them were seen in a cross-instrument check, so 2026 is
excluded.) GBPCAD/EURCAD/AUDCAD/EURAUD/USDCAD are NOT in the holdout.

## Rule (unchanged from candidate.md; no parameter is chosen on this data)
z = (close - SMA168)/STD168 on completed H1 bars; z >= 2.5 sell, z <= -2.5 buy
at next open; stop 3.5 ATR14; exit at bar close when |z| <= 0.1 or after 36
bars; one position per symbol; no portfolio cap.

Variants (Holm across 2):
- V1 base rule.
- V2 ENVIRONMENT core: V1 + ATR14/price >= 0.12% and |z| <= 3.2 at the signal bar.

## Costs
- Spread: fixed per-pair IC-Raw-style estimate (pips), set before any data:
  EURUSD 0.2, USDJPY 0.3, GBPUSD 0.4, AUDUSD 0.3, USDCHF 0.4, NZDUSD 0.5,
  EURGBP 0.5, EURJPY 0.5, EURCHF 0.6, AUDJPY 0.6, GBPJPY 1.0, AUDNZD 1.0,
  GBPAUD 1.1, NZDCAD 1.0, EURNZD 1.5, GBPCHF 1.1. (A decoder check on seen
  GBPCAD showed the Dukascopy feed spread at ~4.8 pips vs IC ~0.4, so the feed
  spread is not used for scoring.) Descriptive extra: the same run with the
  Dukascopy bar spread (mean of ask-bid at open and close).
- Commission $7/lot round trip, converted with fixed USD-per-pip-per-lot:
  USD-quote 10, JPY 6.7, CHF 12.5, GBP 13.4, AUD 6.5, NZD 5.8, CAD 7.2.
- Slippage 0.15 pip per side.
- Swap: IC spec for EURGBP, EURUSD, NZDCAD (MT5 sign, credits kept); all
  others -1.0 pip per night on both sides, x3 on Wednesday.
- Stress: spread and commission x2, slippage 0.5 pip per side, swap costs x2
  and swap credits removed.

## Pass criteria (edge exists), per variant, all must hold
1. Portfolio monthly R series (16 pairs, equal risk): mean > 0 with one-sided
   t-test p < 0.05 after Holm across V1/V2.
2. Stress mean R per trade > 0.
3. Positive R in >= 60% of calendar years (2007-2025).
4. >= 10 of 16 pairs net positive at base costs.

## Prop feasibility (pre-registered goal, reported for every variant)
Target: monthly R mean/sd >= 0.5, AND for some risk per trade in
{0.25, 0.5, 0.75, 1.0}%: 30-day challenge pass >= 50% with fail <= 20%
(10% target, 10% max loss, 5% daily loss on hourly MTM equity, start every
week). Also reported: max DD, worst intraday day loss, days >= 3% / 5%,
max concurrent positions, average pairwise daily correlation.

## Also reported, labelled EXPLORATORY
19-pair book (16 holdout + 3 seen candidate pairs, 2011-2025).

## Rules after the run
Failing variants are dropped, not tuned. Any change gets a new
pre-registration and new data.

## Code fixes made before this freeze (2026-11-06)
- scan.simulate_z returns ATR units; R = ret / 3.5 (mr_engine.py).
- scan.simulate never charged swap; fixed.
- Swap sign: stored in MT5 sign (positive = credit) but was subtracted as a
  cost; both simulators now add it.
