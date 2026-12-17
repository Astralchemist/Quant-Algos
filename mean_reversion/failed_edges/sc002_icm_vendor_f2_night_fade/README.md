# SC-002 IC Markets (Vendor-F2) night fade on IC ticks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="SC-002 IC Markets (Vendor-F2) night fade on IC ticks: PENDING (tick grid failed; multi-year normal-cost run mixed; forward demo running); failure mode COST (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | PENDING (tick grid failed; multi-year normal-cost run mixed; forward demo running) |
| Failure mode | COST (+ SELECT) |
| Market | FX crosses: GBPCAD, EURCAD, EURAUD, EURUSD (tick grid); plus USDCAD, AUDCAD (Dukascopy rerun) |
| Horizon | Entry 23:00 or 01:00 server, exit by TP/SL or 04:00 |
| Tested | 2026-11-02 09:33 (tick grid); 2026-11-03 12:12-13:43 ("ICM 23h" rule in the Dukascopy rerun) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 288 tick configs (`icm_grid.csv`); 1 rule x 5 pairs in `~/duka/full_test.out` |
| Source repo | ~/vendor-F1-research (and ~/duka for the multi-year rerun) |
| Sample data | IC MT5 ticks 2026-01..2026-10, fit Jan-Jun / test Jul-Oct; Dukascopy M1 2006-2025 (EURCAD/AUDCAD 2011-2025) · 1069-2252 trades per pair on Dukascopy · all in-sample/seen |
| Latency design | Decision at 23:00 (or 01:00) on a 15- or 60-min lookback · minutes to hours · market, TP 3-7 pips, SL 30-250 pips · s (tick replay) / bar-close (M1 rerun) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The IC Markets Vendor-F2 account fades the prior 60-minute move at night with a tiny target. Copying it at IC costs should pay.

## What it is about
IC Markets (Vendor-F2) is a 7.2-year real MyFxBook account, +39 %/yr with 20 % DD (`~/myfxbook-algos/README.md`). Its night entries fade the prior-60-minute move in 90 % of trades, with a 250-pip safety stop (`icm_research.py` docstring). It is a grid-style night scalp for EA followers.

## How it was tested
- `icm_research.py`: entry {23, 01} x lookback {15, 60} x min move {0, 3} x TP {3, 5, 7} x SL {30, 60, 250}; exit by 04:00.
- Uses `sim_ticks.py` costs: IC ticks, $7/lot, IC swap; sized to 3 % DD on fit, checked on test.
- `~/duka/sim_candles.py` rule "ICM 23h": lookback 15, min move 3, TP 5, SL 250, exit 04:00, entry 23:00.
- No null, no multiple-testing control, no holdout (`DATA_VALIDATION.md` D-12).

## Result
- Tick grid: 71 of 288 configs profitable on fit; 28 also profitable on test (counted from `icm_grid.csv`).
- EURAUD: 1 of 72 configs profitable on fit (counted from `icm_grid.csv`).
- First config GBPCAD 23:00/15/0/TP3/SL30: test return -3.71 % at fit lots (`icm_grid.csv` row 2).
- Dukascopy, normal costs, ann % at 3 % DD: GBPCAD 1.6 (15/19 years), EURAUD 0.4 (15/20), USDCAD 0.0 (11/20), EURCAD 3.2 (15/15), AUDCAD 1.1 (12/15) (`~/duka/full_test.out`: normal table).
- Dukascopy, stress spreads x5 and swap x2: 4/19, 2/20, 2/20, 2/15, 2/15 positive years (`~/duka/full_test.out`: stress table).

## Why it does not work
- Cost floor: the edge is under 1 pip per trade, so any spread widening removes it (x5 stress leaves 2-4 positive years).
- Selection: only 28 of 288 configs were positive in both halves, and 2026 test months were short (inference).
- The Dukascopy run is on seen data, picked after the vendor match, so it is not evidence of an edge (inference).
- Not shown dead: the normal-cost Dukascopy run is positive on most pairs. It has no pre-registered holdout.

## What would revive it
A pre-registered holdout of "ICM 23h" on untouched data at real IC costs, plus the forward demo (account <redacted>, books A/B/C per `~/duka/DATA_LEDGER.md`) staying net positive after costs.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`vf1_icm_grid`](../../../failed_edges/_data/vf1_icm_grid/): [metrics](../../../failed_edges/_data/vf1_icm_grid/metrics/), [models3d](../../../failed_edges/_data/vf1_icm_grid/models3d/)

## Evidence
- ~/vendor-F1-research/icm_research.py, ~/vendor-F1-research/icm_grid.csv, ~/vendor-F1-research/sim_ticks.py
- ~/duka/full_test.out, ~/duka/sim_candles.py, ~/duka/DATA_LEDGER.md
- copies: evidence/SC-002/icm_grid.csv


## 3D view
![SC-002](chart.png)

`test_ret_tp_x_sl.png` from the 3D model of this study.
