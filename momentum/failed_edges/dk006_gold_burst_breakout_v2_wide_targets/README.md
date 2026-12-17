# DK-006 Gold burst breakout v2 (wide targets, minutes-long holds)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-006 Gold burst breakout v2 (wide targets, minutes-long holds): DEAD; failure mode REVERSED (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | REVERSED (+ COST) |
| Market | XAUUSD |
| Horizon | Minutes: max hold 10-30 min |
| Tested | 2026-11-03 12:43-12:45 |
| Pre-registered | yes (`PREREGISTERED_gold_burst_v2.md` sha256 4b1470042e9dc5ccb50b8974da6a5cdc28ff0771250af7df09e92d697ae8d8d5; `gold_burst2_eval.py` dab3ede86c1121d7ca4457ce4490ca0a9f315505e8fc2380a4351500d46de5c1) |
| Configs / comparisons | 8 = X {2.0, 3.0 $} x exits E4-E7; Holm across 8 |
| Source repo | ~/duka |
| Sample data | Octa MT5 demo ticks · XAUUSD · 2016-07-13..2022-12-31 · ticks (98,323,911 exported) · 234 or 489 trades per variant · out-of-sample (one-shot holdout, spent) |
| Latency design | Trigger on a tick · 10-30 min · market (Octa mid ± IC half spread), 250 ms latency · ms (stress 1000 ms) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The burst breakout fails at small targets only because costs are large. With targets about 5x the cost ($2-5/oz) and holds of minutes, it should pay.

## What it is about
This is a follow-up to DK-004/DK-005, keeping the Vendor-G1 burst entry. IC gold costs about $0.25-0.35/oz per trade, so the target was widened (`PREREGISTERED_gold_burst_v2.md`). It is aimed at a trader who wants holds of seconds to minutes.

## How it was tested
- Rule: mid above running day high and up >= X $ in 10 s (mirror for sells); one per side per day (`PREREGISTERED_gold_burst_v2.md`).
- Exits: E4 TP 2/SL 2/10 min; E5 TP 3/SL 3/20 min; E6 TP 5/SL 3/30 min; E7 stop 2.4 with break-even and 1.0 trail, 30 min.
- Cost: IC half spread by hour, $8/lot round trip, no swap.
- Pass: net > 0, >= 5/7 positive years, Holm p < 0.05, stress net > 0, 5-40 trades/month.
- Hash check OK (`gold_v2.out` lines 3-4).

## Result
- All 8 FAIL. Net -8763 to -21761 $/lot; per trade -37.45 to -52.85 $ (`gold_v2.out` lines 9-16).
- Win rates 35-40 %; 0/7 positive years in six variants, 1/7 in two (`gold_v2.out` lines 9-16).
- Stress: all 8 FAIL, -11265 to -23569 $/lot (`gold_v2.out` lines 22-29).
- Follow-up diagnostic on the same spent data: after a burst, price moved the other way over 30-120 s "in ~62-70 % of cases, ~$0.25-0.37/oz before costs" (`PREREGISTERED_silver_fade.md`: Origin; script `diag_hold_curve.py`, output not saved).

## Why it does not work
- Reversed: on this data a 10-second burst through the day extreme tends to snap back, not continue.
- The diagnostic shows 62-70 % reversal, so the breakout side loses before costs. No t-statistic was recorded.
- Costs of about $25-35/lot per trade then add to the loss.
- With symmetric TP and SL, a 35-40 % win rate means the gross is negative (inference).

## What would revive it
Nothing for the breakout direction; closed. The fade direction was tested on silver in DK-007 and also failed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_burst_stored`](../../../failed_edges/_data/duka_burst_stored/): [reruns](../../../failed_edges/_data/duka_burst_stored/reruns/)
- [`duka_gold_burst_v2`](../../../failed_edges/_data/duka_gold_burst_v2/): [metrics](../../../failed_edges/_data/duka_gold_burst_v2/metrics/), [models3d](../../../failed_edges/_data/duka_gold_burst_v2/models3d/)

## Evidence
- ~/duka/PREREGISTERED_gold_burst_v2.md, ~/duka/prereg_gold_v2.sha256, ~/duka/gold_burst2_eval.py, ~/duka/gold_v2_trigger.sh, ~/duka/gold_v2.out, ~/duka/diag_hold_curve.py
- copies: evidence/DK-006/PREREGISTERED_gold_burst_v2.md, evidence/DK-006/prereg_gold_v2.sha256, evidence/DK-006/gold_v2.out


## 3D view
![DK-006](chart.png)

`cost_x_exit_usd_per_trade.png` from the 3D model of this study.
