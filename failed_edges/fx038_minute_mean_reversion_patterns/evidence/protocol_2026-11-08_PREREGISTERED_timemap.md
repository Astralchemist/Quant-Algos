# PRE-REGISTRATION: "time and neighbours" map (hourly candles) + minute patterns

Frozen 2026-11-08 before any statistic of this map was computed. Script: `timemap.py`. The sha256 of this file,
the script and the sealed holdout files is in `timemap.sha256`. One run. The 2026 holdout step is inside the same
run and fires only for survivors.

## Idea (user, 2026-11-08)
- Test every hourly candle's direction against the time of day and the day of the week.
- Test whether one pair's candle predicts the next candle of a related pair.
- Add minute patterns.
- "Strategic edges appear in weird places", so the search is wide and the correction is strict.

## Data (local)
- **H1:** 19 pairs, Dukascopy mid, server time (New York + 7 h), 2007-2025. Loaded with `mp_eval.load` / `scan.load`, SURR=1.
- **M1:** `~/duka/npz/duka_{USDCAD,GBPCAD,EURAUD,AUDCAD,EURCAD}.npz`, mid = (bid + ask) / 2, already in server time.
  Covers 2006-2025 for the first three pairs and 2011-2025 for the last two.
- **Cost per trade (pips, round trip on mid) = spread + commission. Both are JUDGED.**
  - **Spread:**
    - Where the pair has `data/h1f_*.npz`: the broker's 2026 median spread for that server hour.
      This is the IC MT5 bar spread field. It is flat across hours and 0.0 for EURUSD, so it is likely the
      minimum within the bar: an optimistic spread.
    - Otherwise: the pair's Dukascopy median spread for that server hour, 2021-25.
  - **Commission:**
    - The `comm` field of `h1f_*.npz` (broker symbol spec, about 0.7 pip round trip) where it exists.
    - Otherwise the `comm` field of the H1 file (the $7/lot conversion: a PRIOR).
  - No swap: holds are under 1 day.
  - Edit note: this cost line was changed from "spread only, commission reported" BEFORE any statistic was computed,
    after seeing that the broker spread field is 0.0 for EURUSD.

## Alignment rule (explicit)
- **One trade per hourly candle:** enter at the bar OPEN, exit at the same bar's CLOSE.
- **Signals use only completed earlier bars:** the previous hourly candle, the same pair or the neighbour, from
  the bar ending at this bar's open. The previous bar must be exactly 1 h earlier.
- **Minute events:** the signal uses minutes up to and including minute i. Entry is at minute i's mid close,
  exit at the mid close of minute i + h. Every minute in between must exist.

## Cells (direction or follow/fade is chosen on DISCOVERY only)
| Part | What is tested | Cells |
|---|---|---|
| A, time of day | pair x server hour x weekday: the candle's direction | 19 x 24 x 5 = 2,280 |
| B, momentum by hour | pair x hour: does the previous candle's sign predict this candle (follow or fade)? | 19 x 24 = 456 |
| C, neighbours | pair A's previous candle sign -> pair B's candle, A != B, by session (server hours 0-7, 8-13, 14-19, 20-23) | 19 x 18 x 4 = 1,368 |
| D, minute patterns | 5 pairs x 8 signals x horizons {5, 15, 60} min | 120 |

Part D signals (each is a raw sign; follow or fade is chosen on discovery):
- **spike5:** |5-min return| > 3 x the std of 5-min returns over the prior 600 minutes. Sign = the spike's sign.
- **break15 / break60:** close above the prior 15 / 60-minute high (+1) or below the low (-1).
- **z60:** z of the mid against the prior 60-minute mean and std. z > 2 gives +1, z < -2 gives -1.
- **lon15:** the sign of the 10:00 -> 10:15 server move (London open), taken at 10:15.
- **ny15:** the sign of the 15:30 -> 15:45 server move (US data / New York morning), taken at 15:45.
- **rn00 / rn50:** the mid crosses a 100-pip level, or a 50-pip level that is not also a 100-pip level, from the
  previous minute. Sign = the cross direction.
- Events are greedy and non-overlapping per cell: after an event, the next one starts after the horizon ends.

**Total: 4,224 cells.**

## Statistics per cell
- **Periods:** DISCOVERY 2007-01 .. 2016-12, CHECK 2017-01 .. 2025-12.
- **Direction:** d = sign of the discovery mean gross pips per trade.
- **Net discovery** = d x discovery mean - mean cost.
- **Check:**
  - y = d x gross - cost per trade.
  - t_chk = the t of y, clustered by calendar day (daily sums, iid across days).
- **PASS (survivor):**
  - n_disc >= 200 and n_chk >= 200;
  - net discovery > 0 and mean(y) > 0;
  - t_chk > the one-sided 5% Bonferroni z for 4,224 cells (= 4.24).

## Controls
- **Matched noise:** the whole map is re-run with every trade's gross outcome multiplied by an independent random ±1
  (same sizes, same costs, no structure). 3 draws, seed 20261108. The pass count should be 0.
- **Power (analytic):** each cell's minimum detectable net edge, MDE = bar x the cell's check daily-sum sd /
  (sqrt(days) x trades per day), in pips. The median MDE is reported next to the median cost. This tells
  "no edge" apart from "not detectable here".

## Sealed 2026 holdout (one shot, inside the same run)
- **Eligible survivors:** parts A-C whose pairs (both pairs for part C) are among the 10 sealed pairs:
  AUDNZD AUDUSD EURCAD EURCHF EURGBP EURUSD GBPAUD GBPCAD GBPUSD NZDCAD.
  - At most the top 5 by t_chk are taken.
  - 2026 H1 bars come from `data/h1f_*.npz`, with the same cost table.
- **Holdout PASS per survivor:**
  - n_2026 >= 30;
  - mean y > 0;
  - day-clustered t > the one-sided 5% Bonferroni z for the number taken.
- **Part D survivors** have no 2026 minute data. They are reported as "survivor, needs forward paper data".
