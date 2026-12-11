# FX-014 Satellite portfolio (weekly MR + 02:00 fade + London false-break)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-014 Satellite portfolio (weekly MR + 02:00 fade + London false-break): DEAD; failure mode COST (+ SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ SELECT) |
| Market | FX: CAD crosses and the 5-pair scan set |
| Horizon | Hours to days; monthly risk cycle |
| Tested | 2026-11-06 (RUNS.md: #19) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | "80% + 15% + 5%" weights with a monthly cycle; other weightings not recorded (AGENT_NOTES.md: "Portfolio attempt") |
| Source repo | ~/Development/algo-scan (script not identified, RUNS.md: #19) |
| Sample data | Trade lists of FX-001, FX-007, FX-013 · 3-5 FX pairs · 20 years · H1 · n not recorded · in-sample |
| Latency design | H1 bar close · hours to days · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Adding weakly correlated "satellite" strategies to the weekly MR core raises the portfolio Sharpe.

## What it is about
Core-satellite portfolio building, a standard asset-management idea. It was aimed at a monthly prop-challenge book.

## How it was tested
- MR 80%, 02:00 fade 15%, London false-break 5%, monthly cycle (AGENT_NOTES.md: "Portfolio attempt").
- Script and output file not identified (RUNS.md: #19).

## Result
- "Correlation 0.02-0.05, but satellites are weaker; portfolio Sharpe 0.94-1.07 vs MR alone 1.29. Satellites did not earn their slots" (AGENT_NOTES.md: "Portfolio attempt").
- "With correct swap the fade is ~0.047R/trade; correlation weighting cannot rescue it. MR-only is the book." (AGENT_NOTES.md: reply of 08:35, "Accepted").
- The Sharpe 1.29 was computed in overstated units; it "should be re-scored in true R" (AGENT_NOTES_CLAUDE.md: section 4).

## Why it does not work
- Low correlation does not help if the parts have no edge. The fade earns ~0.047 R a trade, about the cost (FX-001).
- The core later failed its holdout (FX-007), so the whole book was built on selection.
- The same lesson recurs in the pre-registered portfolio test (FX-028).

## What would revive it
Components that each pass out of sample first; closed for these three.

## Evidence
- ~/Development/algo-scan/AGENT_NOTES.md, AGENT_NOTES_CLAUDE.md
- copies under [evidence/](evidence/)
