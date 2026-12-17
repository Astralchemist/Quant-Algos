# DK-001 Night fade "A shared" / "B" books, multi-year Dukascopy test

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-001 Night fade 'A shared' / 'B' books, multi-year Dukascopy test: DEAD; failure mode COST (+ DECAY)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ DECAY) |
| Market | FX crosses: GBPCAD, EURAUD, USDCAD (main); EURCAD, AUDCAD (second check) |
| Horizon | Entry 23:00 server, exit by TP/SL or 04:00 server (up to 5 h) |
| Tested | 2026-11-02 ~13:20 (outcome not recorded, output overwritten); rerun 2026-11-03 12:12-13:43 |
| Pre-registered | no (exploratory, seen data) |
| Configs / comparisons | 5 rules ("A shared", "B GBPCAD", "B EURAUD", "B USDCAD", "ICM 23h") x 5 pairs, plus books A and B; normal and stress (spread x5.00, swap x2) |
| Source repo | ~/duka |
| Sample data | Dukascopy M1 mid candles · GBPCAD/EURAUD/USDCAD 2006-2025, EURCAD/AUDCAD 2011-2025 · M1 bars, IC 2026 per-minute spread profile · "A shared" 2519 GBPCAD / 2957 EURAUD / 2855 USDCAD trades; book A 3919 trades · in-sample (seen) |
| Latency design | Decision on the 23:00 M1 bar · minutes to 5 h · market order, TP/SL resting · bar-close (stop assumed first when TP and SL share a bar) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Fading the last 60 minutes of movement at 23:00 server time earns a small, steady profit. The target is 4 pips against a 45-pip stop.

## What it is about
It is a night-session mean-reversion scalp. It comes from the Vendor-F1-EURAUD vendor system on MyFxBook, reconstructed from public trades. Late New York is thin and quiet, so small moves often snap back. It is aimed at retail EA traders who want a high win rate and low drawdown.

## How it was tested
- Script: `sim_candles.py` (normal run and stress run), `diagnose_years.py` for per-year causes (`RUNS.md` §11).
- Price path: Dukascopy M1 mid; cost: IC Markets 2026 per-minute night spread, $7/lot commission, IC swap if held over 00:00 (`sim_candles.py` docstring).
- Rule "A shared": Mon-Thu 23:00, fade the prior 60 min if |move| >= 3 pips; TP 4, SL 45, flat by 04:00 (`sim_candles.py` RULES).
- Sizing: lots set so the worst drawdown over the span is 3 % of $10k (`sim_candles.py` docstring).
- Stress: IC spreads x5.00 (worst-month ratio 2006-2025) and swap x2 (`full_test.out`: "STRESS_SPREAD_MULT=5.00").
- No random-direction twin or permutation null was run on this rule. All years were already seen.

## Result
- Book A (3 pairs), normal costs: 3919 trades, win 0.78, ann 0.0 % at 3 % DD, 10/20 positive years (`full_test.out`: "book A" line).
- Book B: 3738 trades, ann 0.1 %, 10/20 positive years (`full_test.out`: "book B" line).
- "A shared" per pair, ann % at 3 % DD: GBPCAD 0.6 (12/19 years), EURAUD -0.1 (7/20), USDCAD -0.1 (5/20) (`full_test.out`: normal-cost table).
- Second-check pairs: "A shared" EURCAD 2.5 % (14/15 years); AUDCAD 0.2 % (10/15) (`full_test.out`: normal-cost table).
- Stress x5: "A shared" 0/19 GBPCAD, 0/20 EURAUD, 0/20 USDCAD, 0/15 EURCAD, 0/15 AUDCAD positive years (`full_test.out`: stress table).
- Gross after spread vs commission+swap, examples: GBPCAD 2024 gross 111, costs 176, net -66 pips; EURAUD 2008 gross -79, costs 190, net -268 (`full_test.out`: "== diagnosis" table).
- Mean result after spread 2011-2025: +1.32 pips/trade; commission ~1.0 pip plus swap ~0.3 pip "consume it" (`PREREGISTERED_cost_variants.md`: Context).
- Correlation of net pips across pair-years: stops -0.49, continuation -0.47, night range -0.24, costs +0.04 (`full_test.out`: "correlation across pair-years").
- Vendor match: 81-90 % same side on shared nights, EURAUD/AUDCAD 2023-2025 (`full_test.out`: "Vendor-F1-EURAUD vendor vs our 'A shared' rule").

## Why it does not work
- Cost floor: after spread the rule earns about +1.32 pips/trade, and commission plus swap cost about 1.3 pips (`PREREGISTERED_cost_variants.md`).
- So the net edge is near zero: book A annualises 0.0 % at 3 % drawdown.
- Regime: losing years line up with trending nights and stop-outs (correlation -0.47 and -0.49), not with costs (+0.04).
- 2006-2009 lose on every main pair in the diagnosis table; a 4/45 payoff cannot absorb a few extra stops (inference).
- EURCAD looks positive, but it was picked after seeing all pairs; one good pair of five is weak evidence (inference).

## What would revive it
A clearly lower all-in cost (commission + swap well under 1 pip) on a venue with the same night spreads. Or a pre-registered filter that cuts stop-outs, passed on fresh data. DK-002 and DK-003 tried both and failed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_night_fade`](../../../failed_edges/_data/duka_night_fade/): [reruns](../../../failed_edges/_data/duka_night_fade/reruns/), [models3d](../../../failed_edges/_data/duka_night_fade/models3d/)
- [`duka_night_fade_books`](../../../failed_edges/_data/duka_night_fade_books/): [metrics](../../../failed_edges/_data/duka_night_fade_books/metrics/)

## Evidence
- ~/duka/full_test.out, ~/duka/diagnosis.csv, ~/duka/candle_results.csv (stress run), ~/duka/sim_candles.py, ~/duka/diagnose_years.py, ~/duka/RUNS.md §3 and §11
- copies: evidence/DK-001/full_test.out, evidence/DK-001/diagnosis.csv, evidence/DK-001/candle_results.csv


## 3D view
![DK-001](chart.png)

`cost_x_tp_meanR.png` from the 3D model of this study.
