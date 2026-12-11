# PRE-REGISTRATION: higher-timeframe break as CONFLUENCE for INTRADAY trades (15-minute bars)

Frozen 2026-11-08 before any result of this rule was computed. Script: `intraday.py`. The sha256 of this file,
the script and the M15 files is in `intraday.sha256`. One run, with the holdout step inside it.

## Idea (user, 2026-11-08)
- Weekly and daily breaks of prior highs / lows set the BIAS.
- All trades are intraday and closed the same day. Multi-day holding is irrelevant.
- `continuation.py` showed positive weekly-break results for gold and crypto (seen data, reported only).
  This test checks whether the break works as a filter for same-day entries.

## Data (`data_m15/`, built by `m15_build.py`)
| Instruments | Source | Clock | Period | Role |
|---|---|---|---|---|
| Gold XAUUSD | Dukascopy BID+ASK raw bi5: mid OHLC + median bar spread | server time (NY+7) | 2011-2025 | judged |
| 11 crypto | Binance SPOT: mid OHLC, no spread data | UTC | each from its start to 2026-11-07 | judged; 2026 = holdout |
| 5 FX (USDCAD GBPCAD EURAUD AUDCAD EURCAD) | Dukascopy M1 bid/ask | server time | 2006/2011-2025 | REPORTED only |

## Levels and bias (each instrument's own clock; a day = a calendar day; a week starts Monday)
- **Levels:** PDH / PDL = the previous day's high / low. PWH / PWL = the previous week's high / low.
- **ATR_D:** the 14-day mean true range of the previous days.
- **Weekly bias at bar k:**
  - +1 if a bar of the current week BEFORE k closed above PWH; -1 if one closed below PWL.
  - If both, the most recent break wins.
- **Daily bias:** the same, with PDH / PDL within the current day.

## Cells (long shown; short is the mirror). At most one long and one short per cell per day.
| Cell | Name | Condition | Entry trigger | Stop |
|---|---|---|---|---|
| C1 | W-bias + PWH retest | weekly bias +1 | the first bar with low <= PWH + 0.1 ATR_D and close > PWH | PWH - 0.25 ATR_D |
| C2 | W-bias + PDH break | weekly bias +1 | the first bar of the day closing > PDH | PDH - 0.25 ATR_D |
| C3 | D-bias + PDH retest | daily bias +1 | low <= PDH + 0.1 ATR_D and close > PDH | PDH - 0.25 ATR_D |
| C4 | PDH break, NO higher-timeframe filter | none | as C2 | as C2 |

- C4 is the baseline. Comparing C2 with C4 shows the weekly filter's value.
- **Entry:** the next bar's open, only if it is the same day and not the day's last bar.
  The signal is skipped if the risk is < 0.05 ATR_D.
- **Exit:** 2R target, or the stop, or the close of the day's last bar. The stop is checked first, and a bar opening beyond the stop exits at its open.

## Costs per round trip (judged)
| Instruments | Cost | Status |
|---|---|---|
| Gold / FX | the entry bar's median spread + the commission field of `data/h1_XAUUSD.npz` / `data/h1f_<FX>.npz` | spread = data; commission = broker spec |
| Crypto | 0.05% per side x price | PRIOR; also reported at 0.10% |

## Periods
- DISCOVERY: before 2024-01-01.
- VALIDATION: 2024-01-01 .. 2025-12-31.
- HOLDOUT: crypto 2026-01-01 .. 2026-11-07, scored once.
- Disclosure: crypto H1 data including 2026 was used by `htf.py` and `continuation.py` (weekly-level statistics and
  multi-day breakout returns). This intraday rule has never been evaluated on it.

## Controls (combined discovery + validation)
- **Random-direction twin:** the same entries, a random side, and the stop and target mirrored.
- **Pseudo-level twin:** the whole pipeline re-run with the previous-period levels shifted by a random offset of
  ±U(0.5, 1.5) x ATR_D, one offset per day (D levels) / per week (W levels), applied to both the high and the low.
  This tests whether the REAL levels matter.
- Seed: 20261108.

## PASS (each cell; gold + crypto pooled; judged costs)
1. n_disc >= 200 and n_val >= 100.
2. Mean R > 0 in discovery AND in validation.
3. Day-clustered t (discovery + validation) > 2.50 (Bonferroni over 4 cells).
4. Mean R (discovery + validation) > the random-direction twin AND > the pseudo-level twin.

## Holdout (inside the run)
- Passing cells are scored on crypto 2026.
- **PASS:** n >= 30, mean R > 0, and t > the Bonferroni z for the number of cells taken.

## Reported, not judged
- Gold and crypto separately.
- FX 5 pairs.
- Crypto at 0.10% fee.
- Win rate.
