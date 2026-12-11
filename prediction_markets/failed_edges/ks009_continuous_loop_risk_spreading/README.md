# KS-009 Continuous-loop risk spreading

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="KS-009 Continuous-loop risk spreading: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | Kalshi daily-high market making (the argument is general) |
| Horizon | Repeated round trips, 12 per hour in the example |
| Tested | 2026-09-21 (analytic) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 2 edge signs (markout 0.30¢ and 0.54¢), 5 iteration counts, 3 capital levels |
| Source repo | ~/kalshi |
| Sample data | No new data: random-walk arithmetic using the measured markout · Kalshi KXHIGH* · 2026-09-21 · not applicable · up to 1,000,000 simulated iterations · not applicable |
| Latency design | continuous · minutes per round trip · maker · latency sensitivity: none |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Keep cycling positions in a continuous loop so risk is spread out. "As long as the loop doesn't stop we don't get bit."

## What it is about
A user proposal from the study (`03-findings/04-structured-routes.md: lines 49-51`). It echoes retail "keep the machine running" and martingale-style thinking. It is aimed at traders who expect frequency to average away losses.

## How it was tested
Analytically. After n iterations, E[PnL] = n·μ and sd[PnL] = √n·σ (`04-raw-outputs/loop-refutation__20260921T162816.txt: lines 4-5`). It was evaluated with the measured markout either side of the 0.50¢ breakeven. A ruin date was computed from cost per round trip.

## Result
- Markout 0.54¢ (edge negative): P(profit) 34.2% at 100 iterations, 9.8% at 1,000, 0.0% at 10,000 (`04-raw-outputs/loop-refutation__20260921T162816.txt: lines 15-21`).
- At 1,000,000 iterations: E[PnL] −400.00, sd 9.80 (`same file: line 21`).
- Cost 0.2160 per round trip: $100 lasts 463 iterations, 1.6 days at 12 per hour; $10,000 lasts 160.8 days (`same file: lines 28-31`).

## Why it does not work
Drift vs √n. Expected loss grows linearly with iterations; noise grows only with the square root. A negative per-trip edge therefore becomes a near-certain loss. The loop cannot change the sign of the edge (`03-findings/04-structured-routes.md: lines 53-54`). The loss also lands on the price move, not at resolution (`same file: lines 75-78`).

## What would revive it
Nothing; closed. The vault calls it "a proof" (private notes `03-Resources/Dead Ends.md: Kalshi section`). A positive per-trip edge must exist first; looping only scales it.

## Evidence
- ~/kalshi/03-findings/04-structured-routes.md
- ~/kalshi/04-raw-outputs/loop-refutation__20260921T162816.txt
- copies in <https://github.com/Astralchemist/kalshi>


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/kalshi>.
