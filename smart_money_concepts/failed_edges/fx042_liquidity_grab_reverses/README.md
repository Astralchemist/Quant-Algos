# FX-042 "Liquidity grab reverses" at prior highs/lows and equal highs/lows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-042 'Liquidity grab reverses' at prior highs/lows and equal highs/lows: DEAD; failure mode REVERSED." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | REVERSED |
| Market | 19 FX pairs; XAUUSD; 11 crypto (spot, H1) |
| Horizon | Close back inside within 3 H1 bars |
| Tested | 2026-11-08 19:05 (census) and 19:10 (HTF test; RUNS.md: #53-#54) |
| Pre-registered | partly: reported (not judged) inside `protocol_2026-11-08/PREREGISTERED_htf.md`, sha256 d46acc1772bdf8d71f1def875d6c5b2c1fe6f83017bdfed85d36e3a4cba528c9; census had no prereg |
| Configs / comparisons | 6 liquidity cells reported in htf.out; census ~84 comparisons |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 (FX, gold), Binance spot H1 (crypto) · 31 instruments · 2007/2008-2025 (FX, gold), crypto to 2026-11-07 · H1 · e.g. 239,054 prior-day level events (`protocol_2026-11-08/htf.out`: line 44) · gold and crypto new relative to the census |
| Latency design | H1 bar close · 3 bars · none (descriptive, no trades) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
When price takes out a prior high or low ("liquidity"), it reverses more often than at an arbitrary level: the stop hunt then the turn.

## What it is about
The ICT/SMC "liquidity grab" or "stop hunt" teaching. It is aimed at retail traders who fade the sweep of a prior high or low.

## How it was tested
- Held = an H1 close back on the original side within 3 bars. 20 random twins per level at shuffled distances (prereg: "Changes from the census").
- Cluster-robust t by instrument x month.

## Result
- Census, prior-day levels held 74.4% vs twins 76.3% (z -9.7) in 2007-16; 75.6% vs 76.9% (z -6.4) in 2017-25 (PROTOCOL_REPORT.md: census).
- HTF test, real minus twin: prior day -0.022 (t -24.0, n 239,054); prior week -0.029 (t -13.2); prior month -0.034 (t -7.2); prior year -0.065 (t -3.4) (`protocol_2026-11-08/htf.out`: lines 44, 50, 56, 62).
- Equal highs/lows: daily -0.049 (t -6.2), weekly -0.063 (t -3.1) (`protocol_2026-11-08/htf.out`: lines 43, 55).
- Prior-week levels by class: FX -0.019, gold -0.066, crypto -0.064 (PROTOCOL_REPORT.md: HTF section).

## Why it does not work
- The data shows the opposite. Real liquidity levels reverse less often than random levels (t -24.0 at the prior day).
- Taking out a level leads to slightly more continuation. The size is 1-2 points (PROTOCOL_REPORT.md: census).
- The continuation side did not pay after costs in FX either (FX-045).

## What would revive it
Nothing; closed. "The ICT 'liquidity grab and reverse' is CONTRADICTED" (PROTOCOL_REPORT.md: HTF section).

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/poi_census.out, htf.out, PREREGISTERED_htf.md, htf.sha256
- copies under [evidence/](evidence/)
