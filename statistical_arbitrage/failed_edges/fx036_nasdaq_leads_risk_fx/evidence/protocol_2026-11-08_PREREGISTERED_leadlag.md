# PRE-REGISTRATION: cross-market lead-lag into FX (oil -> CAD, equities -> risk currencies)

Frozen 2026-11-08 before any lead-lag statistic was computed. Script: `leadlag.py` (sha256 in `leadlag.sha256`).
One run. Two hypotheses, so each is judged at a one-sided Bonferroni t bar of 2.24.

## Idea (user, 2026-11-08)
Use information from another market to trade FX: an information edge, not a chart pattern.

## Data (local)
- **FRED daily closes** (`../data_fred`, hashed): DCOILBRENTEU (Brent spot) and NASDAQCOM (Nasdaq Composite).
- **FX:** the same 19 Dukascopy H1 series as before. FX day = server day, ending 17:00 New York.

## Alignment rule (explicit)
- **Signal day d** = a FRED observation date d:
  - The Nasdaq close is at 16:00 New York.
  - The Brent spot assessment is published earlier in the day.
  - Both are therefore known before the FX day-d close at 17:00 New York.
- **Position:** entered at the FX close of server day d and held to the FX close of the next server day d+1.
- **Stale pricing:** the FX close comes up to 1 h after the equity close, so most same-day information is already
  in the FX price. This test asks whether ANY of it is left for the next day.
- Days with no FRED value (holidays) carry no signal. The FX position is flat on those days.

## Hypotheses and rules
| Hypothesis | Signal | Rule | Pairs |
|---|---|---|---|
| H1 oil -> CAD | Brent log return on day d | Brent up -> CAD up -> SHORT XXXCAD. Brent down -> LONG XXXCAD. | GBPCAD, EURCAD, AUDCAD, NZDCAD, USDCAD |
| H2 equities -> risk FX | Nasdaq log return on day d | Nasdaq up -> LONG the risk currency. Nasdaq down -> SHORT it. | AUDJPY, EURJPY, GBPJPY, AUDUSD, NZDUSD |

- **Sizing:** w = sign x 0.10 / sigma60 (annualised, the pair's past 60 daily returns), capped at |w| <= 4.
  Rebalanced daily.
- **Cost:** |dw| x observed spread / price. This is the median Dukascopy spread, or the measured spread for
  the CAD crosses. USDCAD uses `data/h1_USDCAD.npz` and its measured spread.
- **Swap:** not charged. Positions last one day and flip often.
- **Period:** 2008-01 .. 2025-12. Each hypothesis's portfolio = equal-weight mean of its pairs.

## Nulls (200 draws, seed 20261108)
- Timing null: the signal series is circularly shifted by a random 60..(n-60) days.
- Reported only: the same-day correlation (FX day d vs signal day d) shows whether the link exists at all.

## PASS (each hypothesis)
1. Daily-returns Newey-West t (lag 5) > 2.24, with costs.
2. Annual return > the 95th percentile of the timing null.
3. Positive in both halves: 2008-16 and 2017-25.

Reported: gross, per pair, by year, maxDD, and whether the result is >= 5%/yr.
