# PRE-REGISTRATION: higher-timeframe zones (weekly / monthly S/R and order blocks) vs random, FX + gold + crypto

Frozen 2026-11-08 before any statistic of this test was computed. Script: `htf.py`. The sha256 of this file, the
script and the crypto H1 files is in `htf.sha256`. One run.

## Why this test, and what is already known
- The phase-1 census (`poi_census.py`, FX only) found monthly S/R holding about 8 points more often than random
  twins in both periods. It used n = 118 / 189 and z = 1.1 / 1.3, which is not significant.
- Weekly and monthly cells had little power, so this test adds instruments and longer windows.
- The hint was SEEN before this test. Only the new instruments (gold, crypto) and the new windows are unseen.
  That is stated as a limitation.

## Data
| Instruments | Source | Period |
|---|---|---|
| 19 FX pairs | Dukascopy H1 mid, server time | 2007-2025 |
| XAUUSD | `data/h1_XAUUSD.npz` | 2008-2025 |
| 11 crypto | Binance SPOT M1 -> H1, UTC (`data_crypto_h1/*.npz`, built by `htf_build_crypto.py`) | each from its start to 2026-11-07 |

- The FX 2026 bars stay sealed and are not used.

## Zone definitions
- Identical to `poi_census.py`: FVG, SR, LIQ_EQ, SD, OB, LIQ_PREV, with the same thresholds.
- Built on D / W / M / Y bars resampled from H1 on each instrument's own clock.
- Same validity rule (a zone must lie entirely on its side of price at creation).

## Changes from the census (fixed now)
- **Life of a zone** (calendar time): D 120 days, W 365 days, M 1,095 days, Y 3,650 days.
- **Horizon after the trigger** (calendar time): D 10 days, W 28 days, M 60 days, Y 180 days.
- **Held** = no H1 close beyond the far edge within the horizon. For levels: a close back on the original side within 3 H1 bars.
- **Twins:** 20 random twins per zone, each with the same width and side, created at the same time. Each twin's
  distance is drawn from the shuffled distances of the same (instrument, TF, type) group.
  - twin_held = the mean held over the twins that triggered.
  - Zones are compared only when the real zone triggered and >= 1 twin triggered.

## Hypotheses (one-sided; Bonferroni over 4, z bar 2.24)
| | Zone | Claim |
|---|---|---|
| **P (primary)** | Monthly S/R | holds more often than its random twins |
| S1 | Weekly S/R | holds more often than its random twins |
| S2 | Monthly OB | holds more often than its random twins |
| S3 | Weekly OB | holds more often than its random twins |

- **Statistic:** d_i = held_real_i - twin_held_i. Mean d with a cluster-robust t (clusters = instrument x trigger month).
- **PASS (each):**
  - mean d > 0 and t > 2.24;
  - mean d > 0 in BOTH halves (each instrument split at the midpoint of its own date range);
  - n >= 100.

## Reported, not judged
- Every D / W / M / Y x type cell: n, held real vs twin, d, t, and reaction (MFE - MAE in ATR) real vs twin.
- The same split by asset class (FX, gold, crypto).
