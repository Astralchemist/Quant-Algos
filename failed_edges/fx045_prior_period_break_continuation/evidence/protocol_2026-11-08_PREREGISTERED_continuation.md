# PRE-REGISTRATION: break of previous-day / previous-week high or low -> continuation (trading test)

Frozen 2026-11-08 before any return of this rule was computed. Script: `continuation.py`. The sha256 of this file,
the script and the sealed holdout files is in `continuation.sha256`. One run, with the 2026 holdout step inside it.

## Where the idea came from (seen data, disclosed)
- `poi_census.py` and `htf.py` showed that real prior-period highs and lows are swept-and-reversed LESS often than
  random levels. The gap was 2-7 points, t up to -24, the same sign in FX, gold, crypto and both halves.
- That is a descriptive effect. This test asks whether it PAYS after costs.
- The FX 2007-25 data was already used for the description, so the sealed 2026 FX bars are the real confirmation.

## Data
- FX: 19 pairs, Dukascopy H1 mid, server time, 2007-2025.
- Gold and crypto were already used in `htf.py` and have weaker cost data, so they are REPORTED, not judged:
  - gold `data/h1_XAUUSD.npz` 2008-2025;
  - 11 crypto spot H1 `data_crypto_h1`, start to 2026-11-07.

## Rule (all fixed)
- **Levels:** the previous server-day's high / low (D), and the previous week's high / low (W, Monday to Sunday,
  server time). Known from the first H1 bar of the current day / week.
- **Signal:** the first H1 bar of the period that CLOSES beyond the level: above the high means long, below the
  low means short. At most one long and one short signal per level per period.
- **Entry:** the next H1 bar's open, in the break direction. One open position per pair per cell; signals during
  an open trade are skipped.
- **Stop:** back through the level by 0.5 x ATR14 of the level's timeframe, measured on the previous D / W bars.
  Long stop = level - 0.5 ATR. If the risk (entry - stop) < 0.1 ATR, the signal is skipped.
- **Exit variants:**
  - "time": no target, exit at the close of H1 bar entry + 24 (D) or entry + 120 (W);
  - "2R": the same time stop plus a 2R target.
  - The stop is checked before the target in the same bar. A bar opening beyond the stop exits at its open.
- **Cells:** {D, W} x {time, 2R} = 4. Bonferroni one-sided: z = 2.50.

## Costs (FX, judged)
- **Spread + commission per round trip:** the same table as `timemap.py`:
  - the broker h1f hourly median spread + the broker `comm`, where available;
  - else the Dukascopy hourly median spread + the $7/lot `comm` field (a PRIOR).
- **Swap:** each night held costs the worse side's broker swap from the data file. Credits are ignored and
  Wednesday counts 3 nights. This is a PRIOR, as in `search_r2.py`.
- **Gold (reported):** its data spread + comm fields.
- **Crypto (reported):** 0.10% per side fee, a PRIOR (spot taker), and no swap.

## Null
- **Random-direction twin:** the same entry bars and the same risk distance, but a random side.
  The stop is mirrored, the target too.

## PASS (FX, each cell)
1. n >= 200 in each period (2007-16, 2017-25).
2. Mean R > 0 in both periods.
3. 2017-25 day-clustered t > 2.50.
4. Mean R (2017-25) > the twin's mean R (2017-25).

## Holdout (one shot, inside the run)
- Passing cells are scored on the 2026 H1 bars (`data/h1f_*.npz`) of the 10 sealed pairs:
  AUDNZD AUDUSD EURCAD EURCHF EURGBP EURUSD GBPAUD GBPCAD GBPUSD NZDCAD.
- Indicators are warmed up on 2025.
- **PASS:** n >= 30, mean R > 0, and t > the Bonferroni z for the number of cells taken.
