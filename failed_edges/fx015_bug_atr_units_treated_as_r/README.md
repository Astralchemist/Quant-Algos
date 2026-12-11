# FX-015 BUG: ATR units treated as R (weekly MR overstated ~3.5x)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-015 BUG: ATR units treated as R (weekly MR overstated ~3.5x): DEAD; failure mode BUG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | BUG |
| Market | FX: GBPCAD, EURCAD, AUDCAD (weekly MR) and all `scan.py` families |
| Horizon | Up to 36 H1 bars (weekly MR) |
| Tested | Found and fixed 2026-11-06 (07:25-07:37 file mtimes, RUNS.md: #20) |
| Pre-registered | no (correction of seen data; "EXPLORATORY", CORRECTION_2026-11-06.md: line 3) |
| Configs / comparisons | 1 rule re-scored; reports affected: REPORT.md, SMALL_ACCOUNT.md, MONTHLY_EA.md, small-account Monte Carlo (CORRECTION_2026-11-06.md: Bugs, item 1) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 3 CAD crosses · 2011-2026 · H1 · 2,534 trades (`results/final_eval_fixed.txt`: line 1) · in-sample |
| Latency design | H1 bar close · up to 36 h · market at next bar open · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The weekly MR earns +0.315 R per trade, 8%/yr at 0.2% risk (CORRECTION_2026-11-06.md: table, "Old claim").

## What it is about
A simulator unit error. `scan.simulate_z` returns P&L in ATR units, but the reports treated those as R (the amount risked). With a 3.5 ATR stop, 1 R = 3.5 ATR units.

## How it was tested
- `code/true_r_report.py`, `code/final_eval.py 3`, `ONLY=mrz code/small_account.py` re-run with R = ret / 3.5 and hourly mark-to-market (CORRECTION_2026-11-06.md: lines 3-5).
- Pre-correction originals are kept in `backup_2026-11-06/` (RUNS.md: "Stale documents").

## Result
- "+0.315R" is really "+0.09R before the swap fix" (AGENT_NOTES_CLAUDE.md: section 1, line 8).
- Mean per trade +0.315 "R" became +0.067 R. Return at 0.2% risk 8.0%/yr became ~2.0%/yr (CORRECTION_2026-11-06.md: table; includes the swap fix of FX-016).
- Small account, Cent $100: median final $132 became $107 (CORRECTION_2026-11-06.md: small-account table).
- Stress went from +0.186 "R" to +0.017 R, t 0.86 (CORRECTION_2026-11-06.md: table).

## Why it does not work
A bug. Reading ATR units as R made every R figure about 3.5x too large. Once fixed, the edge was +0.067 R and near zero under stress.

## What would revive it
Nothing; the bug is fixed in `code/mr_engine.py` ("R = multiples of the amount risked", line 4).

## Evidence
- ~/Development/algo-scan/CORRECTION_2026-11-06.md, AGENT_NOTES_CLAUDE.md, `backup_2026-11-06/`, `results/final_eval_fixed.txt`, `code/mr_engine.py`
- copies under [evidence/](evidence/)
