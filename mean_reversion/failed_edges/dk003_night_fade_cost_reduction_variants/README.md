# DK-003 Night fade cost-reduction variants (exit before rollover, limit entry, lower commission)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-003 Night fade cost-reduction variants (exit before rollover, limit entry, lower commission): DEAD; failure mode COST (+ DECAY)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ DECAY) |
| Market | FX crosses: GBPCAD, EURAUD, USDCAD |
| Horizon | Entry 23:00 server; exit 04:00 (X4) or 23:58 before rollover (XR) |
| Tested | 2026-11-03 01:14-05:29 |
| Pre-registered | yes (`PREREGISTERED_cost_variants.md` sha256 c560c1d3694ae687074c17097eb9b9117a51a5eefdaa8662b8a67422850feb52; `cost_eval.py` 2c9b132e6e8093f78d9d7d1f1131de5506cad6b48053a45c68d8f6694d01b64b) |
| Configs / comparisons | 18 = 2 exits x 3 entries (market, limit 0.2, limit 0.5 pip) x 3 commissions ($7, $5, $3.5/lot) |
| Source repo | ~/duka |
| Sample data | Dukascopy M1 candles · GBPCAD/EURAUD/USDCAD · holdout 2006-2010, seen 2011-2025 · M1 bars, IC 2026 spread profile · 1618-1775 holdout trades per variant · out-of-sample (spent) + seen |
| Latency design | Decision on the 23:00 M1 bar · minutes to 5 h · market or 15-min limit (fill on M1 low/high ± half IC spread) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The signal is fine; costs kill it. Cheaper execution (no swap, limit entry, lower commission) would turn the night fade net positive.

## What it is about
After DK-002, the base rule's spread-adjusted profit was known to be eaten by commission and swap. These variants change only execution, never the signal. They test whether a better broker deal or smarter order type is enough. The audience is a trader who can negotiate commission.

## How it was tested
- Same signal as DK-001 "A shared" (`PREREGISTERED_cost_variants.md`).
- Fresh holdout 2006-2010, run once; 2011-2025 reported as "seen".
- Pass: net > 0, >= 4/5 positive years, net > 0 at stress spread, and net > 0 on 2011-2025.
- Stress spread multiple measured on 2006-2010: 2.75 (`cost_holdout.out` line 10).
- Hash check OK (`cost_holdout.out` lines 5-6).
- Data caveat: GBPCAD 2006-2009 is thin (9088 to 137195 minutes per year vs ~375k) (`DATA_VALIDATION.md` §2).

## Result
- Holdout, all 18 net negative. Best X4-M-C3.5: -20 pips, -0.01 pips/trade, 3/5 years (`cost_holdout.out` line 25).
- Base X4-M-C7: -894 pips, -0.50 pips/trade, 1/5 years; break-even commission $3.43/lot (`cost_holdout.out` line 23).
- Worst XR-L2-C7: -1424 pips, 0/5 years (`cost_holdout.out` line 35).
- Stress x2.75: all 18 negative, 0/5 positive years each (`cost_holdout.out` lines 53-70).
- Seen 2011-2025: X4-M-C7 +916 (0.14 pips/trade, 9/15 years); X4-M-C3.5 +4139; XR-M-C7 -3759 (`cost_holdout.out` lines 83, 85, 92).
- Exiting before rollover (XR) lowers break-even commission to $0.97-$2.92/lot, worse than X4 (`cost_holdout.out` lines 32-40, 92-100).

## Why it does not work
- Cost floor: at IC's $7/lot the holdout break-even commission is $3.43/lot, half the real fee (`cost_holdout.out` line 23).
- Even a $3.5 commission only reaches -20 pips on 1775 trades, i.e. zero.
- Skipping swap by closing at 23:58 also gives up the trades' profit, so XR is worse (inference from lower break-even).
- Limit entries fill 85-95 % of the time and lose the best fills, so they do not help (inference from fill column).
- Regime: 2011-2025 is mildly positive at $7 (0.14 pips/trade), 2006-2010 is negative; the edge is not stable.

## What would revive it
Nothing at retail FX costs; closed. Only a venue with commission below about $3/lot and the same night spreads could reopen it, tested on new data.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_night_fade`](../../../failed_edges/_data/duka_night_fade/): [reruns](../../../failed_edges/_data/duka_night_fade/reruns/), [models3d](../../../failed_edges/_data/duka_night_fade/models3d/)
- [`duka_night_fade_cost`](../../../failed_edges/_data/duka_night_fade_cost/): [metrics](../../../failed_edges/_data/duka_night_fade_cost/metrics/)

## Evidence
- ~/duka/PREREGISTERED_cost_variants.md, ~/duka/prereg_cost.sha256, ~/duka/cost_eval.py, ~/duka/cost_holdout.out, ~/duka/DATA_VALIDATION.md §2
- copies: evidence/DK-003/PREREGISTERED_cost_variants.md, evidence/DK-003/prereg_cost.sha256, evidence/DK-003/cost_holdout.out


## 3D view
![DK-003](chart.png)

`cost_x_tp_meanR_spreadexact.png` from the 3D model of this study.
