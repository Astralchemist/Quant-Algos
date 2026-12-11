# FX-017 BUG: fade family never charged swap

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-017 BUG: fade family never charged swap: DEAD; failure mode BUG (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | BUG (+ COST) |
| Market | FX: the 5 pairs of the first scan |
| Horizon | Up to 72 h |
| Tested | Found and fixed 2026-11-06 (RUNS.md: #20) |
| Pre-registered | no (correction) |
| Configs / comparisons | 54,432 fade configs were gated before the fix and not re-scored (CORRECTION_2026-11-06.md: Bugs, item 3) |
| Source repo | ~/Development/algo-scan |
| Sample data | As FX-001 · 5 FX pairs · 2006-2026 · H1 · n not recorded · in-sample |
| Latency design | H1 bar close · up to 72 h · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The 02:00 fade earns +0.074 R per trade at base cost (AGENT_NOTES.md: line 46).

## What it is about
`scan.simulate` computed swap and never used it, so multi-night fade trades paid nothing for being held.

## How it was tested
Swap is now charged in `scan.simulate`; the fade trades were rebuilt in `small_account` (CORRECTION_2026-11-06.md: Bugs, item 3; AGENT_NOTES_CLAUDE.md: section 4).

## Result
- Before: "+0.074R base" (AGENT_NOTES.md: line 46).
- After: "with correct swap the fade is +0.047R/trade" (AGENT_NOTES_CLAUDE.md: section 4, line 37).
- "The 59k scan gates were run before this fix; the fade survivors' numbers are not re-scored here" (CORRECTION_2026-11-06.md: Bugs, item 3).

## Why it does not work
A bug. Missing swap made the fade look about 0.027 R per trade better than it was (my subtraction of the two cited figures).

## What would revive it
Nothing; fixed. The fade itself is closed in FX-001.

## Evidence
- ~/Development/algo-scan/CORRECTION_2026-11-06.md, AGENT_NOTES_CLAUDE.md, AGENT_NOTES.md
- copies under [evidence/](evidence/)
