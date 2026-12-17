# FX-049 JP/US holiday overlay on gotobi days

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-049 JP/US holiday overlay on gotobi days: SHELVED (power); failure mode POWER." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | SHELVED (power) |
| Failure mode | POWER |
| Market | FX: USDJPY |
| Horizon | 08:00 to 10:00 JST |
| Tested | 2026-11-09 (RUNS.md: #61) |
| Pre-registered | no (calendar counts and analytic MDE only; no returns read) |
| Configs / comparisons | 4 subset comparisons (`gotobi_2026-11-09/overlay_calendar.out`: lines 20-23) |
| Source repo | ~/Development/algo-scan |
| Sample data | `holidays` 0.108 JP + US calendars · USDJPY · 2007-2025 · H1 (noise from power.out) · 53 / 304 / 55 event days by subset (`gotobi_2026-11-09/overlay_calendar.out`: lines 16-17) · no returns read |
| Latency design | H1 bar at 23:00 UTC · 2 h · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Gotobi days that collide with a US holiday, or whose spot date is pushed by a holiday, carry a stronger fix flow than other gotobi days.

## What it is about
A refinement of FX-048 using the T+2 settlement calendar. It comes from market convention about spot settlement (`overlay_calendar.py`: docstring).

## How it was tested
`gotobi_2026-11-09/overlay_calendar.py`: counts of calendar states, then analytic MDE for each subset using sd 17.06 bp and cost 0.579 bp from FX-048.

## Result
- Gotobi on a US holiday (same date): n 53, MDE 7.10 bp = 12.3x cost (`gotobi_2026-11-09/overlay_calendar.out`: line 21).
- Spot pushed out by a holiday: n 304, MDE 3.21 bp = 5.6x cost (line 22).
- JP-holiday nominal gotobi (placebo): n 55, MDE 6.97 bp = 12.0x cost (line 23).
- RUNS.md: "Subset MDEs 5.6x-12.3x cost: all untestable on H1" (RUNS.md: #61).

## Why it does not work
Not testable. The subsets are small (53-304 days), so only an edge of 5.6-12.3x cost could be detected on H1.

## What would revive it
Lower-noise minute data for the fix window (as FX-048), plus many more years of events (inference).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`gotobi`](../../../failed_edges/_data/gotobi/): [metrics](../../../failed_edges/_data/gotobi/metrics/), [reruns](../../../failed_edges/_data/gotobi/reruns/), [models3d](../../../failed_edges/_data/gotobi/models3d/)

## Evidence
- ~/Development/algo-scan/gotobi_2026-11-09/overlay_calendar.py, overlay_calendar.out
- copies under [evidence/](evidence/)
