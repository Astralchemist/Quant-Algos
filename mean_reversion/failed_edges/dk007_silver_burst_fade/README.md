# DK-007 Silver burst fade

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="DK-007 Silver burst fade: DEAD; failure mode COST (+ NOSIG)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ NOSIG) |
| Market | XAGUSD (spot silver CFD) |
| Horizon | Seconds: time exit after 30, 60 or 120 s |
| Tested | 2026-11-03 13:49-13:52 |
| Pre-registered | yes (`PREREGISTERED_silver_fade.md` sha256 f696fb88a099ae1406403bdf863266b748a9a1811aa531708f5889b5b74c6359; `silver_fade_eval.py` cff22e8eafecb989f1699ce7c218e5735df8dccb38cf89f365c49ab9ab92a857) |
| Configs / comparisons | 6 = X {0.12 %, 0.20 %} x H {30, 60, 120 s}; Holm across 6 |
| Source repo | ~/duka |
| Sample data | Octa MT5 demo ticks · XAGUSD · 2016-07-14..2026-10-31 · ticks (116,383,443 exported) · 878 or 1689 trades per variant · out-of-sample (silver never looked at before; one-shot) |
| Latency design | Trigger on a tick · 30-120 s · market (mid ± IC half spread), 250 ms latency, protective stop 0.30 % · ms (stress 1000 ms) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
After a fast burst to a new day high or low, silver snaps back over the next 30-120 seconds. Fading the burst should pay.

## What it is about
It turns the gold breakout around. On spent gold data, bursts reversed in about 62-70 % of cases by $0.25-0.37/oz before costs (`PREREGISTERED_silver_fade.md`: Origin). Silver was chosen as fresh data. It is a short-term mean-reversion scalp for tick-level retail traders.

## How it was tested
- Rule: mid makes a new day high (low) and rose (fell) >= X % in 10 s; then sell (buy) (`PREREGISTERED_silver_fade.md`).
- Exit after H seconds or at a 0.30 % loss.
- Costs: IC XAGUSD half spread by hour from the 20 latest days, plus $7/lot; 1 lot = 1000 oz (`DATA_VALIDATION.md` §3; `xag_costs/ic_xag_spec.csv`).
- Pass: net > 0, >= 60 % positive years, Holm p < 0.05, stress net > 0, 5-40 trades/month.
- Hash check OK (`silver.out` lines 2-3).

## Result
- All 6 FAIL. Net -4648 to -25564 $/lot; -0.95 to -3.80 bp per trade (`silver.out` lines 7-12).
- Best X0.20%-H120s: 878 trades, win 44 %, -5.29 $/trade, 2/11 positive years (`silver.out` line 12).
- X0.12%-H30s: 1689 trades, win 21 %, -15.14 $/trade, 0/11 years (`silver.out` line 7).
- Stress: all 6 FAIL, -15442 to -43730 $/lot (`silver.out` lines 17-22).
- IC half spread 08-17 server: $0.0045-0.0060 per oz (`xag_costs/ic_xag_spread.csv`, hours 8-17).

## Why it does not work
- Cost floor (inference): a full spread of about $0.010/oz is about $10 per 1000-oz lot, plus $7 commission, so about $17/lot per trade.
- Net per trade is -5.29 to -15.14 $/lot, so the gross is roughly +2 to +12 $/lot, smaller than the cost (inference).
- Longer holds lose less (H120 beats H30 in each X), so the snap-back is slow and small (inference).
- 2026 is positive in 4 of 6 variants, but that is one partial year among 11 (`silver.out` lines 7-12).

## What would revive it
A venue with silver round-trip cost well under $5/lot, then a new pre-registration on fresh data. Otherwise closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`duka_burst_stored`](../../../failed_edges/_data/duka_burst_stored/): [reruns](../../../failed_edges/_data/duka_burst_stored/reruns/)
- [`duka_silver_fade`](../../../failed_edges/_data/duka_silver_fade/): [metrics](../../../failed_edges/_data/duka_silver_fade/metrics/), [models3d](../../../failed_edges/_data/duka_silver_fade/models3d/)

## Evidence
- ~/duka/PREREGISTERED_silver_fade.md, ~/duka/prereg_silver.sha256, ~/duka/silver_fade_eval.py, ~/duka/silver_trigger.sh, ~/duka/silver.out, ~/duka/xag_costs/
- copies: evidence/DK-007/PREREGISTERED_silver_fade.md, evidence/DK-007/prereg_silver.sha256, evidence/DK-007/silver.out, evidence/DK-007/ic_xag_spread.csv, evidence/DK-007/ic_xag_spec.csv


## 3D view
![DK-007](chart.png)

`cost_x_hold_usd_per_trade.png` from the 3D model of this study.
