# FX-048 Gotobi-day Tokyo-fix USD buying in USDJPY

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-048 Gotobi-day Tokyo-fix USD buying in USDJPY: SHELVED (power); failure mode POWER." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | SHELVED (power) |
| Failure mode | POWER |
| Market | FX: USDJPY (EURJPY, GBPJPY, AUDJPY as hedge legs) |
| Horizon | 08:00 to 10:00 JST |
| Tested | 2026-11-09 (RUNS.md: #59-#60) |
| Pre-registered | yes (`gotobi_2026-11-09/PREREGISTERED_gotobi.md`, sha256 3912a5d2752f4a93dbb29a0e74dbbc81c7c748df0cc341e7633ba02882fc6888) |
| Configs / comparisons | 0 real tests; 6 planted levels on control days only (`gotobi_2026-11-09/RESULT.md`: Claims) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 mid + spread; `holidays` 0.108 JP calendar · USDJPY · 2007-2025 · H1 · 4,648 JP business days, 1,362 gotobi (`gotobi_2026-11-09/power.out`: lines 2-3) · real gotobi returns never read |
| Latency design | H1 bar at 23:00 UTC · 2 h · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
On gotobi days (5th, 10th ... month-end), Japanese importers buy USD into the 09:55 JST fix, so USDJPY rises more from 08:00 to 10:00 JST (prereg: "Hypothesis").

## What it is about
A known Tokyo market folklore about corporate settlement flows. It comes from public commentary (prereg: section 1). It is aimed at Asia-session FX traders.

## How it was tested
- Power gate first: planted differences on control days, gate needs power >= 0.50 at 2x cost and false-pass <= 0.03 (`gotobi_2026-11-09/power.out`: section D).
- Feasibility check of noise and cost, and of JPY-cross hedges (`gotobi_2026-11-09/feasibility.out`).

## Result
- Control-day sd 17.06 bp; median cost 0.579 bp; MDE 1.94 bp = 3.36x cost (`gotobi_2026-11-09/power.out`: lines 9-10).
- Power at 2x cost: 0.310 (need 0.50); false-pass 0.006 (OK). "GATE: FAIL" (`gotobi_2026-11-09/power.out`: lines 22-24).
- Hedging with JPY crosses cuts sd to 10.45 bp but raises cost to 1.548 bp (`gotobi_2026-11-09/feasibility.out`: line 7).
- The full 8-pair hedge leaves 0.50 bp, which is the cross-rate identity and "removes any signal too" (RUNS.md: #59).
- Design flaw: gotobi days are Friday-heavy, 586 of 1,362 (`gotobi_2026-11-09/power.out`: line 5).

## Why it does not work
- Not testable on H1. A 2-hour window is too noisy: detection needs ~3x cost gross (RESULT.md: Reading).
- Nothing is claimed about the effect: "A gotobi effect is absent: Unsupported (not tested)" (RESULT.md: Claims).

## What would revive it
M1 USDJPY for a narrow window before 00:55 UTC with measured sd <= ~9 bp (`gotobi_2026-11-09/RESULT.md`: Claims). A redesign needs weekday-matched controls.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`gotobi`](../../../failed_edges/_data/gotobi/): [metrics](../../../failed_edges/_data/gotobi/metrics/), [reruns](../../../failed_edges/_data/gotobi/reruns/), [models3d](../../../failed_edges/_data/gotobi/models3d/)

## Evidence
- ~/Development/algo-scan/gotobi_2026-11-09/ (PREREGISTERED_gotobi.md, prereg.sha256, gt_lib.py, power.py, power.out, feasibility.py, feasibility.out, RESULT.md)
- copies under [evidence/](evidence/)
