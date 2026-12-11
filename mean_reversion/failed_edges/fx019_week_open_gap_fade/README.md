# FX-019 Week-open gap fade (with delayed entry)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-019 Week-open gap fade (with delayed entry): DEAD; failure mode STRUCT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | STRUCT (+ COST) |
| Market | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD |
| Horizon | 60-240 minutes after the Sunday open |
| Tested | 2026-11-06 (08:13 file mtime, RUNS.md: #22) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | Not recorded (`atlas/gap_delay_disc.csv` is 4.1 MB, not read) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy M1 · 5 FX pairs · discovery 2011-18 only · M1 · ~2.6 trades/month at >= 2 sigma (AGENT_NOTES_CLAUDE.md: section 6); atlas GAP 2-sigma cell n 248-249 (`atlas/atlas.out`: lines 16-19) · in-sample only |
| Latency design | Weekly open minute or 60-120 min later · 60-240 min · market · s (the open minute is the issue) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The Sunday-open gap tends to fill, so fading it earns money.

## What it is about
"Gaps always fill" is a popular retail FX belief about the weekend gap. It is aimed at traders who can be at the screen when the market reopens.

## How it was tested
- Atlas GAP family: gap >= k sigma x horizon, fade or follow (`atlas/PLAN.md`: Families).
- `atlas/gap_delay.py`: the same fade entered later, to wait for normal spreads (RUNS.md: #22).

## Result
- Atlas GAP 2-sigma fade, discovery: gross +13.41 pips vs cost 8.20 at 240 min (net t +2.3); +9.39 vs 8.72 at 60 min (`atlas/atlas.out`: lines 18-19). No GAP cell passed validation (`atlas/atlas.out`: line 2).
- "+11 to +15 pips gross if entered at the open, but that is the widest-spread minute (~8 pips IC median)" (AGENT_NOTES_CLAUDE.md: section 6).
- "The Dukascopy open quote may not be executable" (AGENT_NOTES_CLAUDE.md: section 6).
- "Waiting 60-120 min for normal spreads leaves ~1-4 pips gross, ~0 net. Only ~2.6 trades/month" (AGENT_NOTES_CLAUDE.md: section 6).

## Why it does not work
- Market structure. The gap is largest at the open, when the spread is ~8 pips and the quote may not be tradable.
- Waiting for a normal spread leaves ~1-4 pips gross and ~0 net.

## What would revive it
Executable tick quotes at the Sunday open showing a fill price that keeps > 2 pips net. Not on disk.

## Evidence
- ~/Development/algo-scan/`atlas/gap_delay.py`, `atlas/atlas.out`, AGENT_NOTES_CLAUDE.md
- copies under [evidence/](evidence/)
