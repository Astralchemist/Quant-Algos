# PRE-REGISTRATION: ICT rulebook (FVG, IFVG, liquidity sweep, sweep + FVG, killzones)

Frozen 2026-11-08 before any ICT setup was computed. Script: `ict.py`. The sha256 of this file, the script and
the sealed holdout files is in `ict.sha256`. One run, with the 2026 holdout step inside it.

## Source of the rules
- ICT concepts as commonly taught, written down ONCE here with fixed numbers chosen now. No numbers are tuned on data.
- **Quantopian:** contributes method (walk-forward, multiple testing), which is already the protocol.
- **Jane Street:** has no published FX trading rule, so nothing is encoded under its name.

## Time (server = New York + 7 h, from the data files)
| Window | Server time | New York time |
|---|---|---|
| Asia range | 02:00-06:59 | 19:00-23:59 |
| London killzone (KZ) | 09:00-11:59 | 02:00-04:59 |
| New York killzone (KZ) | 14:00-16:59 | 07:00-09:59 |

## Setups (bullish shown; bearish is the mirror). k = the third candle of the pattern.
1. **FVG retrace**
   - **FVG:** low[k] > high[k-2], gap >= 0.25 x ATR14. Zone = [high[k-2], low[k]], CE = the zone midpoint.
   - **Entry:** within 24 bars, the first bar j with low <= CE and close >= the zone bottom. Long at open[j+1].
   - **Invalidation:** a close below the zone bottom before the touch.
   - **Stop:** low[k-2].
2. **IFVG**
   - A bullish FVG is violated: within 48 bars, a bar v closes below the zone bottom. The zone becomes resistance.
   - **Entry:** within 24 bars after v, the first bar j with high >= the zone bottom and close <= the zone top.
     Short at open[j+1].
   - **Stop:** the highest high of bars v..j.
3. **SWEEP (Judas swing)**
   - In a killzone, a bar j with high > the Asia high and close < the Asia high. Short at open[j+1].
   - **Stop:** high[j].
   - At most one sweep trade per side per server day.
4. **SWEEP + FVG (market structure shift)**
   - After a sweep bar j, a bearish FVG forms at k in j+2 .. j+12.
   - **Entry:** retrace into its CE within 24 bars (as in setup 1). Short.
   - **Stop:** the highest high from j up to the entry bar.

## Common to all setups
- **Target:** 2R.
- **Time stop:** 48 bars, exit at close.
- **Stop check first:** if the stop and the target are hit in the same bar, the stop is taken. If the bar opens beyond the stop, the exit is at the open.
- **Minimum risk:** 0.25 x ATR14 (smaller-risk setups are skipped).
- **Positions:** one at a time per pair. Entries during an open trade are skipped.
- **R** = signed move / risk - cost / risk.
- **Cost (pips, round trip)** = spread + commission, the same table as `timemap.py`:
  - spread = the broker h1f hourly median where available, else the Dukascopy hourly median 2021-25;
  - commission = the broker `comm` field, else the $7/lot PRIOR.

## Cells
- FVG (all hours), FVG (KZ entries only), IFVG (all), IFVG (KZ), SWEEP, SWEEP+FVG = 6 cells per track.
- Long and short are pooled.

## Track 1, CONFIRMATORY: H1, 19 pairs
- Periods: DISCOVERY 2007-16, CHECK 2017-25.
- Bonferroni over 6 cells: t = 2.39.
- **PASS:**
  - n_disc >= 100 and n_chk >= 100;
  - mean R > 0 in both periods;
  - check day-clustered t > 2.39;
  - check mean R > the mean R of a random-direction twin. The twin uses the same entry bars and the same risk distance mirrored to the random side.
- **Holdout:** survivors are scored ONCE on 2026 H1 (`h1f`) of the 10 sealed pairs.
  - PASS: n >= 30, mean R > 0, t > the Bonferroni z for the number of survivors.

## Track 2, EXPLORATORY: M5 bars built from Dukascopy M1 mid, 5 pairs (USDCAD GBPCAD EURAUD AUDCAD EURCAD)
- Same 6 cells and the same stats.
- There is no 2026 minute data, so it is reported only.
- SWEEP is the "fade at a liquidity level, in a killzone" confluence version of the minute fade.
