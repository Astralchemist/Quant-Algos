# FX-024 BUG: grid 1R normalisation (54 false survivors)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-024 BUG: grid 1R normalisation (54 false survivors): DEAD; failure mode BUG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | BUG |
| Market | FX: 19 pairs |
| Horizon | 72-240 h |
| Tested | 2026-11-08 (12:23 buggy run, then fixed; RUNS.md: #32) |
| Pre-registered | no |
| Configs / comparisons | 1,458 grid configs + twins |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · 1,282 trades/yr for the top false survivor (`mega_sweep/score_any_BUGGY.out`: line 57) · discovery 2007-16, check 2017-25 |
| Latency design | H1 bar close · up to 72-240 h · market legs · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
54 grid configs survive every gate: profitable in both periods and in every crisis window.

## What it is about
A simulator bug. `families.py` `grid_sim` summed the maximum loss over all legs, including legs beyond the hard stop that can never fill (mega_sweep/CONCLUSIONS.md: "Grid sim bug").

## How it was tested
- The fix counts only legs with `q*step < stop` (mega_sweep/CONCLUSIONS.md: "Grid sim bug").
- The buggy outputs are kept as `*_BUGGY.*`.

## Result
- Before the fix: REAL "SURVIVE 54", NULL "SURVIVE 62", best R/yr 2,414,177,856,598.65 (`mega_sweep/score_any_BUGGY.out`: lines 46-47).
- Top false survivor: R^2 0.991 in discovery, positive in all four crisis windows (`mega_sweep/score_any_BUGGY.out`: line 57).
- After the fix: "54 false survivors before the fix, 0 after" (mega_sweep/CONCLUSIONS.md: "Grid sim bug").
- Mechanism: the extra legs "added negative loss. That made 1R <= 0, so losses showed as gains" (mega_sweep/CONCLUSIONS.md: "Grid sim bug").

## Why it does not work
A bug. With 1R <= 0, every loss was divided by a negative number and became a gain. The random null "survived" too (62), a tell-tale sign.

## What would revive it
Nothing; fixed. The real grid result is FX-023.

## Evidence
- ~/Development/algo-scan/mega_sweep/score_any_BUGGY.out, families_BUGGY.py, CONCLUSIONS.md
- copies under [evidence/](evidence/)
