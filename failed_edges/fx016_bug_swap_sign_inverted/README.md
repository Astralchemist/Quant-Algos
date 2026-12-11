# FX-016 BUG: swap sign inverted (CAD-cross shorts credited instead of charged)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-016 BUG: swap sign inverted (CAD-cross shorts credited instead of charged): DEAD; failure mode BUG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | BUG |
| Market | FX: GBPCAD, AUDCAD, USDCAD shorts (and any pair with an IC swap spec) |
| Horizon | Overnight holds |
| Tested | Found and fixed 2026-11-06 (RUNS.md: #20) |
| Pre-registered | no (correction) |
| Configs / comparisons | All `scan.py` simulations; weekly MR re-scored |
| Source repo | ~/Development/algo-scan |
| Sample data | IC Markets symbol swap specs + Dukascopy H1 · 3 CAD crosses · 2011-2026 · H1 · 2,534 trades · in-sample |
| Latency design | H1 bar close · overnight holds · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Short CAD-cross trades held overnight earn swap, adding to the weekly MR return.

## What it is about
IC swap figures are stored in MT5 sign, where positive means a credit. `scan.py` subtracted them as a cost, so a charge became a credit.

## How it was tested
Swap is now added instead of subtracted, and the weekly MR re-scored (CORRECTION_2026-11-06.md: Bugs, item 2).

## Result
- "GBPCAD/AUDCAD/USDCAD shorts were paid ~0.8-1.3 pips a night instead of paying it" (CORRECTION_2026-11-06.md: Bugs, item 2).
- After the unit fix alone the weekly MR was ~+0.09 R (AGENT_NOTES_CLAUDE.md: section 1). After the swap fix too it was +0.067 R (CORRECTION_2026-11-06.md: table). The drop of ~0.02 R attributed to swap is my subtraction (inference).

## Why it does not work
A bug. A cost was booked as income on the short side, about 0.8-1.3 pips a night.

## What would revive it
Nothing; fixed.

## Evidence
- ~/Development/algo-scan/CORRECTION_2026-11-06.md, AGENT_NOTES_CLAUDE.md, `backup_2026-11-06/scan.py`
- copies under [evidence/](evidence/)
