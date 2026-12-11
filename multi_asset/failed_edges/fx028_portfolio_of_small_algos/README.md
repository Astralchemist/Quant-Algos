# FX-028 Portfolio of many small algos ("they reach 5%/yr combined")

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-028 Portfolio of many small algos ('they reach 5%/yr combined'): DEAD; failure mode NOSIG (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | FX: 19 pairs (all four mega-sweep families) |
| Horizon | Hours to days; monthly scoring |
| Tested | 2026-11-08 16:02 (RUNS.md: #42) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_portfolio.md`, sha256 ec0e16340c0ce4dadbad2e50555af35ec549ed549716ce0bed1d78dedb01c86a). Disclosed: written after `audit.out` was seen |
| Configs / comparisons | 3 cost modes; picks from 47,163 eligible (gross), 9,294 (data), 4 (prior) (`protocol_2026-11-08/portfolio.out`: lines 4, 15, 26) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1/M1 · 19 FX pairs · 2007-2025 · H1 · 9 check years · selection 2007-16 (in-sample), score 2017-25 (out-of-sample) |
| Latency design | H1 bar close · hours to days · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Each algo need not earn much. A diversified portfolio of many low-return algos reaches >= 5% a year (prereg: "Question").

## What it is about
"Many small edges add up" is a popular idea in retail algo communities and some quant marketing. The prereg states the arithmetic first: combining lowers volatility but "does not raise the average" (prereg: "Arithmetic").

## How it was tested
- Eligible on 2007-16, ranked by Newey-West t, greedy pick with correlation <= 0.5, K = 20 judged (prereg: "Selection").
- Pass: check return >= 5%/yr, t > 2.39, real > random-direction portfolio (prereg: "PASS").

## Result
- Gross, K=20: +7.56%/yr, t +2.11; random-direction portfolio +12.68%/yr, t +3.78 (`protocol_2026-11-08/portfolio.out`: lines 4, 6).
- Data (spread only), K=20: -9.11%/yr, t -2.39, maxDD 74.3% (`protocol_2026-11-08/portfolio.out`: line 15).
- Prior: 1 pick, -6.85%/yr, t -2.18 (`protocol_2026-11-08/portfolio.out`: line 26).
- FAIL in all three modes (`protocol_2026-11-08/portfolio.out`: lines 12, 23, 34).
- "Combining did diversify: check correlation 0.04-0.16, N_eff 5-16.5" (PROTOCOL_REPORT.md: portfolio section).

## Why it does not work
- Diversification averages the parts. The parts were ~0 before cost and negative after, so the mix was too.
- A random-direction portfolio beat the real one gross (+12.68% vs +7.56%), so gross gains were drift exposure, not signal.

## What would revive it
"components with a positive out-of-sample net mean" (PROTOCOL_REPORT.md: portfolio section).

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_portfolio.md, portfolio.sha256, portfolio.py, portfolio.out
- copies under [evidence/](evidence/)
