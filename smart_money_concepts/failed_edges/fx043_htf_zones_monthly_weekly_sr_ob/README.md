# FX-043 Higher-timeframe zones: monthly/weekly S/R and order blocks (P, S1, S2, S3)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-043 Higher-timeframe zones: monthly/weekly S/R and order blocks (P, S1, S2, S3): DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | 19 FX pairs; XAUUSD; 11 crypto (spot) |
| Horizon | W zones 28 days; M zones 60 days after the trigger |
| Tested | 2026-11-08 19:10 (RUNS.md: #54) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_htf.md`, sha256 d46acc1772bdf8d71f1def875d6c5b2c1fe6f83017bdfed85d36e3a4cba528c9). The monthly S/R hint was seen before (prereg: "Why this test") |
| Configs / comparisons | 4 hypotheses (Bonferroni z 2.24) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 (FX, gold), Binance spot M1 to H1 (crypto) · 31 instruments · FX 2007-2025, gold 2008-2025, crypto to 2026-11-07 · H1, resampled · n 288 / 1,437 / 364 / 1,739 zones (`protocol_2026-11-08/htf.out`: lines 35-38) · FX 2026 sealed |
| Latency design | H1 bar close at the trigger · 28-60 days · none (hold test, no trades) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Monthly S/R (primary), weekly S/R, monthly OB and weekly OB zones hold more often than random twin zones (prereg: "Hypotheses").

## What it is about
"Higher timeframe zones are stronger" is a core rule of S/R, ICT and SMC teaching. It is aimed at swing traders who mark weekly and monthly zones.

## How it was tested
- Zone code identical to the census; 20 random twins per zone; d = held real - held twin; cluster-robust t (prereg: "Zone definitions", "Hypotheses").
- Pass: d > 0, t > 2.24, both halves positive, n >= 100.

## Result
- P monthly S/R: held 0.375 vs twin 0.370, d +0.005, t +0.23, halves -0.033 / +0.028 => FAIL (`protocol_2026-11-08/htf.out`: line 35).
- S1 weekly S/R: 0.255 vs 0.272, d -0.017, t -1.65 => FAIL (line 36).
- S2 monthly OB: 0.646 vs 0.636, d +0.010, t +0.52 => FAIL (line 37).
- S3 weekly OB: 0.532 vs 0.531, d +0.001, t +0.14 => FAIL (line 38).
- "FAIL (the census hint vanished)" for P (PROTOCOL_REPORT.md: HTF table).

## Why it does not work
- No signal. Real zones hold as often as random zones (largest t +0.52).
- The census hint for monthly S/R was small-sample noise (n 118/189, z 1.1/1.3; prereg: "Why this test").
- Data caveat: gold before 2016 is daily bars loaded as H1 (RUNS.md: Inconsistencies, item 4).

## What would revive it
Nothing; closed. Stacking zones made it worse (FX-044).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`htf_zones`](../../../failed_edges/_data/htf_zones/): [metrics](../../../failed_edges/_data/htf_zones/metrics/), [reruns](../../../failed_edges/_data/htf_zones/reruns/), [models3d](../../../failed_edges/_data/htf_zones/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_htf.md, htf.sha256, htf.py, htf_build_crypto.py, htf.out
- copies under [evidence/](evidence/)


## 3D view
![FX-043](chart.png)

`surface_tf_x_zone_heldminus_twin.png` from the 3D model of this study.
