# FX-044 Stacked higher-timeframe zones reinforce each other

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-044 Stacked higher-timeframe zones reinforce each other: DEAD; failure mode REVERSED." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | REVERSED |
| Market | 19 FX pairs; XAUUSD; 11 crypto (spot) |
| Horizon | D 10, W 28, M 60 days after the trigger (as htf.py) |
| Tested | 2026-11-08 19:12 (RUNS.md: #55) |
| Pre-registered | rules in the script docstring before running, hashed in `protocol_2026-11-08/htf_stack.sha256` (htf_stack.py 7c44b4649758c00af7db2831253d74c33bb5ed4fde5e74019b825f6e629a239c); no PREREGISTERED file |
| Configs / comparisons | 2 tests (Bonferroni z 1.96) |
| Source repo | ~/Development/algo-scan |
| Sample data | As FX-043 · 31 instruments · H1 · e.g. 14,198 single and 12,179 stacked-3+ zones (`protocol_2026-11-08/htf_stack.out`: lines 5, 7) · same data as htf.py |
| Latency design | H1 bar close at the trigger · days to weeks · none (hold test) · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Where several zones overlap ("confluence"), the zone holds better than a single zone.

## What it is about
Stacking zones from several timeframes is common SMC/ICT and S/R advice. It is aimed at traders who look for "A+ setups".

## How it was tested
- Stack count = 1 + other fresh same-side zones containing the touch price; d = held real - mean held of 20 twins (`htf_stack.py`: docstring).
- Pre-stated test: d(stack 3+) - d(stack 1) > 0, also in both halves.

## Result
- By zones at the touch price: d(3+) - d(1) = -0.014, t -3.11, halves -0.027 / -0.004 => FAIL (`protocol_2026-11-08/htf_stack.out`: line 8).
- By distinct timeframes: -0.022, t -2.37, halves -0.038 / -0.013 => FAIL (`protocol_2026-11-08/htf_stack.out`: line 14).
- Single zones hold slightly better than random: +0.006 (t +2.27) and +0.008 (t +3.65) (`protocol_2026-11-08/htf_stack.out`: lines 5, 11).
- A by-asset-class printout crashed after the tests (`protocol_2026-11-08/htf_stack.out`: lines 16-19).

## Why it does not work
- The effect is reversed. Stacked zones hold worse than single ones (t -3.11), in both halves.
- This matches the census: areas where many zones cluster get run through more often (PROTOCOL_REPORT.md: stacked section).

## What would revive it
Nothing; closed.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`htf_zones`](../../../failed_edges/_data/htf_zones/): [metrics](../../../failed_edges/_data/htf_zones/metrics/), [reruns](../../../failed_edges/_data/htf_zones/reruns/), [models3d](../../../failed_edges/_data/htf_zones/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/htf_stack.py, htf_stack.sha256, htf_stack.out
- copies under [evidence/](evidence/)


## 3D view
![FX-044](chart.png)

`surface_tf_x_zone_heldminus_twin.png` from the 3D model of this study.
