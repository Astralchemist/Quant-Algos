# FX-047 Month-end USD hedge-rebalancing flow (London 16:00 fix)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-047 Month-end USD hedge-rebalancing flow (London 16:00 fix): SHELVED (power); failure mode POWER." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | SHELVED (power) |
| Failure mode | POWER |
| Market | FX: EURUSD, GBPUSD, AUDUSD, NZDUSD, USDJPY, USDCHF (USD basket) |
| Horizon | 10:00 to 16:00 London on the month's last business day |
| Tested | 2026-11-09 (RUNS.md: #58) |
| Pre-registered | yes (`month_end_2026-11-09/PREREGISTERED_month_end.md`, sha256 56bf9ea0ad6423b2dbc320a9bd42f24185feb3ec7aa4032e632a07c0125fb2e0) |
| Configs / comparisons | 0 real tests; 7 planted-edge levels + 1 post-hoc calibration + 4 noise windows (`month_end_2026-11-09/RESULT.md`: Claims) |
| Source repo | ~/Development/algo-scan |
| Sample data | Dukascopy H1 mid + spread; S&P 500 daily (Yahoo, FRED-checked) · 6 USD pairs · 2007-2025 · H1 · 228 monthly events (`month_end_2026-11-09/power.out`: lines 2-3) · real pairing never computed |
| Latency design | H1 bar at 10:00 London · 6 h · market · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
After US equities rise over a month, foreign hedgers sell USD into the month-end London fix; after they fall, they buy (prereg: "Hypothesis").

## What it is about
A flow-based "someone must trade" edge from public market commentary. Hedgers rebalance on mandate around the WM/Reuters fix (prereg: section 1). It is aimed at macro and execution desks.

## How it was tested
A power gate ran first, on data with the real pairing destroyed. The real test could run only if power >= 0.50 at 1x cost and false-pass <= 0.03 (`month_end_2026-11-09/power.out`: section E).

## Result
- USD basket sd 36.01 bp per event; median round-trip cost 0.944 bp (`month_end_2026-11-09/power.out`: lines 15-16).
- MDE (80% power): 7.08 bp net = 7.50x median cost (`month_end_2026-11-09/power.out`: line 17).
- Power at 1x cost: 0.141 (need >= 0.50). Pass rate at E=0: 0.080 (need <= 0.03). "GATE: FAIL" (`month_end_2026-11-09/power.out`: lines 35-37).
- Post-hoc: the E=0 level was mis-specified; with nothing planted the pass rate is 0.035 (`month_end_2026-11-09/diag_posthoc.out`: line 2).
- Narrower 15:00-16:00 window: MDE 3.87 bp = 4.1x cost (`month_end_2026-11-09/diag_posthoc.out`: line 13).
- A 6-pair basket barely diversifies: mean pairwise corr 0.54, basket sd 36.0 bp (`gotobi_2026-11-09/feasibility.out`: line 3).

## Why it does not work
- Not testable. Window noise is about 38x the cost, so only an edge of ~7 bp net per month-end could be found (RESULT.md: Reading).
- Nothing is claimed about the effect itself: "The month-end hedge effect is absent: Unsupported (not tested)" (RESULT.md: Claims).

## What would revive it
"Order-of-magnitude more events (e.g. daily fix flows) or a much lower-noise window" (`month_end_2026-11-09/RESULT.md`: Claims).

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`month_end`](../../../failed_edges/_data/month_end/): [metrics](../../../failed_edges/_data/month_end/metrics/), [reruns](../../../failed_edges/_data/month_end/reruns/), [models3d](../../../failed_edges/_data/month_end/models3d/)

## Evidence
- ~/Development/algo-scan/month_end_2026-11-09/ (PREREGISTERED_month_end.md, prereg.sha256, me_lib.py, power.py, power.out, diag_posthoc.py, diag_posthoc.out, RESULT.md)
- copies under [evidence/](evidence/)
