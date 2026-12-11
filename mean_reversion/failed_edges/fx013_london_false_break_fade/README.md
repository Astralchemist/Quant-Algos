# FX-013 London false-break fade

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-013 London false-break fade: DEAD; failure mode COST (+ POWER, SELECT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ POWER, SELECT) |
| Market | FX: the 5 CAD/AUD pairs of the first scan (inference; script not identified, RUNS.md: #18) |
| Horizon | Not recorded |
| Tested | 2026-11-06 (06:55 file mtime, RUNS.md: #18) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 1,350 (inference from `results/intraday_brk.log`: line 1, "1350 maxfit 2.975...") |
| Source repo | ~/Development/algo-scan (script not identified, RUNS.md: Inconsistencies, item 11) |
| Sample data | Dukascopy H1 (as RUNS.md #2) · pairs not recorded · 2006-2025 · H1 · top rows 305-384 trades (`results/intraday_brk.log`: column `n`) · fit / validation / test |
| Latency design | H1 bar close at 07:00 server (`results/intraday_brk.log`: column `hour`) · not recorded · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
When London's first hour breaks the Asian range and fails, fading the false break earns money.

## What it is about
The "London fake-out" or "Judas swing" teaching: early London pushes through the overnight range to trigger stops, then reverses. It is common in retail and ICT-style courses. It is aimed at intraday FX traders.

## How it was tested
- Script not identified; output `results/intraday_brk.csv` and `.log` (RUNS.md: #18).
- Gates and costs not recorded in a report.

## Result
- Best "maxfit" across the grid: 2.975 (`results/intraday_brk.log`: line 1). The log does not label the statistic; a t-value is likely (inference).
- Top rows: hour 7, n 305-384, columns fit 1.58-1.75, val 0.46-0.95, test 0.32-0.81 (`results/intraday_brk.log`: lines 3-5).
- "1.6 trades/month, +0.18R base, negative at 3x. Too rare." (AGENT_NOTES.md: "Current open questions", lines 79-80).
- The original agent agreed it "goes negative at 3x cost, so it does not contradict" the no-intraday-edge finding (AGENT_NOTES.md: reply of 08:35, "Accepted").
- Whether +0.18R was in ATR units (the bug in FX-015) is not recorded.

## Why it does not work
- Cost floor. It is positive only at base cost and negative at 3x cost.
- Too rare to trust: 1.6 trades a month, and the best of 1,350 configs.
- The pre-registered ICT sweep test later found the same setup carries no direction (FX-040).

## What would revive it
Nothing; closed by FX-040.

## Evidence
- ~/Development/algo-scan/`results/intraday_brk.log`, `results/intraday_brk.csv`, AGENT_NOTES.md
- copies under [evidence/](evidence/)
