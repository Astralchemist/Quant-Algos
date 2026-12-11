# FX-027 "A cheaper broker (cost < 0.5 pip) would fix it"

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-027 'A cheaper broker (cost < 0.5 pip) would fix it': DEAD; failure mode NOSIG." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG |
| Market | FX: 19 pairs (H1 sweep families) |
| Horizon | Hours to days |
| Tested | 2026-11-08 (audit 15:54, breakeven2 15:56; RUNS.md: #39-#40) |
| Pre-registered | no (audit of stored results) |
| Configs / comparisons | 164,082 per cost mode, 492,246 over 3 modes (PROTOCOL_REPORT.md: "Inputs and alignment") |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · top-1% sets of 589 (sweep) and 856 (sweep2) configs (`protocol_2026-11-08/breakeven2.out`: lines 1, 5) · discovery 2007-16, check 2017-25 |
| Latency design | H1 bar close · hours to days · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The mega sweep failed only because of worst-case cost. At an all-in cost below ~0.5 pip the families would work (mega_sweep/CONCLUSIONS.md: Caveat).

## What it is about
"Find a better broker" is the usual answer when a backtest loses to spread. This entry tests whether cost alone was the problem.

## How it was tested
- "data" cost mode: observed quoted spread only, no commission, slippage or swap. EURUSD median spread 0.4 pip (PROTOCOL_REPORT.md: claim 3).
- Breakeven check on the top-1% discovery configs (`protocol_2026-11-08/breakeven2.py`).

## Result
- Data mode, best discovery t: 3.68 (sweep) and 2.86 (sweep2), below the Bonferroni bars 4.79 and 4.88 (`protocol_2026-11-08/audit.out`: lines 58, 69).
- Top-1% configs graded 2017-25 at data cost: net -0.0389 and -0.0368 R per trade (`protocol_2026-11-08/breakeven2.out`: lines 1, 5).
- Their gross check edge: -0.0001 and +0.0029 R per trade (`protocol_2026-11-08/breakeven2.out`: lines 1, 5).
- Verdict: claim 3 "Contradicted": "a cheaper broker won't unlock these families" (PROTOCOL_REPORT.md: claim 3).

## Why it does not work
The selected configs have about zero gross edge out of sample (-0.0001 R). Removing cost cannot create an edge that is not there.

## What would revive it
"the same at a sub-0.2-pip spread with a check-positive top decile" (PROTOCOL_REPORT.md: claim 3). Minute patterns are different: see FX-038.

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/audit.out, breakeven2.out, PROTOCOL_REPORT.md
- copies under [evidence/](evidence/)
