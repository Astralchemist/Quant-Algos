# ICT FVG / IFVG / sweep cells (H1): LEAN vs our simulator

**Rule:** the six pre-registered Track 1 cells of `~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_ict.md`: fair-value gap (FVG), inverted FVG, liquidity sweep, with and without kill zones.
**Pairs:** 19 FX pairs. **LEAN runs:** 2007-2025, 0.01% risk per trade. No swap, as the source.
**Algorithm:** `ict/*.cs` in the build list + `common/FeBase.cs`.

## The six cells
### FVG
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 36,599 / 36,026 | not reported | -0.061 / -0.103 R | 0.34 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:4` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.092 / -0.151 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:7` |
| Source rerun, full period, fallback cost, 1% risk | 72,631 | -100% at 1% risk (-8800 R) | -0.1212 R | 34.64% | -100% at 1% risk (-8853 R) | `~/failed-edges/metrics/ict/FVG/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 72,625 | closed-trade -58.5% | -0.121 R | 34.6% | 58.8% | `variants/FVG_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 73,356 | -84.215% (closed-trade -84.2%) | -0.251 R | 33.3% | 84.200% (closed-trade 84.2%) | `variants/FVG_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 73,356 | -61.845% (closed-trade -61.8%) | -0.131 R | 33.3% | 62.000% (closed-trade 62.0%) | `variants/FVG_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### FVG_KZ
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 15,524 / 16,211 | not reported | -0.066 / -0.094 R | 0.34 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:5` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.088 / -0.127 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:8` |
| Source rerun, full period, fallback cost, 1% risk | 31,736 | -100% at 1% risk (-3427 R) | -0.108 R | 34.25% | -100% at 1% risk (-3471 R) | `~/failed-edges/metrics/ict/FVG_KZ/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 31,735 | closed-trade -29.0% | -0.108 R | 34.2% | 29.4% | `variants/FVG_KZ_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 31,809 | -56.571% (closed-trade -56.6%) | -0.262 R | 33.0% | 56.600% (closed-trade 56.6%) | `variants/FVG_KZ_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 31,809 | -31.716% (closed-trade -31.7%) | -0.120 R | 33.0% | 31.900% (closed-trade 31.9%) | `variants/FVG_KZ_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### IFVG
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 37,579 / 37,109 | not reported | -0.126 / -0.171 R | 0.33 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:6` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.175 / -0.242 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:9` |
| Source rerun, full period, fallback cost, 1% risk | 74,691 | -100% at 1% risk (-1.556e+04 R) | -0.2084 R | 33.23% | -100% at 1% risk (-1.557e+04 R) | `~/failed-edges/metrics/ict/IFVG/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 74,688 | closed-trade -78.9% | -0.208 R | 33.2% | 78.9% | `variants/IFVG_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 75,499 | -95.441% (closed-trade -95.4%) | -0.409 R | 30.9% | 95.400% (closed-trade 95.4%) | `variants/IFVG_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 75,499 | -82.428% (closed-trade -82.4%) | -0.230 R | 30.9% | 82.400% (closed-trade 82.4%) | `variants/IFVG_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### IFVG_KZ
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 13,246 / 13,613 | not reported | -0.077 / -0.139 R | 0.34 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:7` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.113 / -0.192 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:10` |
| Source rerun, full period, fallback cost, 1% risk | 26,861 | -100% at 1% risk (-4099 R) | -0.1526 R | 34.14% | -100% at 1% risk (-4127 R) | `~/failed-edges/metrics/ict/IFVG_KZ/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 26,859 | closed-trade -33.7% | -0.153 R | 34.1% | 33.8% | `variants/IFVG_KZ_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 26,933 | -66.523% (closed-trade -66.5%) | -0.406 R | 32.3% | 66.500% (closed-trade 66.5%) | `variants/IFVG_KZ_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 26,933 | -36.367% (closed-trade -36.4%) | -0.168 R | 32.3% | 36.400% (closed-trade 36.4%) | `variants/IFVG_KZ_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### SWEEP
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 34,436 / 32,122 | not reported | -0.123 / -0.155 R | 0.33 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:8` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.172 / -0.219 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:11` |
| Source rerun, full period, fallback cost, 1% risk | 66,564 | -100% at 1% risk (-1.295e+04 R) | -0.1946 R | 33.2% | -100% at 1% risk (-1.296e+04 R) | `~/failed-edges/metrics/ict/SWEEP/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 66,558 | closed-trade -72.7% | -0.195 R | 33.2% | 72.7% | `variants/SWEEP_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 66,775 | -96.456% (closed-trade -96.5%) | -0.500 R | 30.9% | 96.500% (closed-trade 96.5%) | `variants/SWEEP_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 66,775 | -77.140% (closed-trade -77.1%) | -0.221 R | 30.9% | 77.100% (closed-trade 77.1%) | `variants/SWEEP_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### SWEEP_FVG
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (h1f broker spread where available) | 8,570 / 8,512 | not reported | -0.050 / -0.056 R | 0.37 | not reported | `~/Development/algo-scan/protocol_2026-11-08/ict.out:9` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.073 / -0.090 R | not reported | not reported | `~/failed-edges/reruns/ict/REPRODUCTION.md:12` |
| Source rerun, full period, fallback cost, 1% risk | 17,084 | -100% at 1% risk (-1397 R) | -0.08178 R | 36.87% | -100% at 1% risk (-1408 R) | `~/failed-edges/metrics/ict/SWEEP_FVG/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 17,082 | closed-trade -13.1% | -0.082 R | 36.9% | 13.1% | `variants/SWEEP_FVG_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 17,130 | -26.567% (closed-trade -26.6%) | -0.180 R | 35.8% | 26.600% (closed-trade 26.6%) | `variants/SWEEP_FVG_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 17,130 | -14.741% (closed-trade -14.7%) | -0.093 R | 35.8% | 14.800% (closed-trade 14.8%) | `variants/SWEEP_FVG_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## Verdict
- **LEAN agrees on the sign in all six cells.** Every engine says every cell loses.
- LEAN roughly doubles the loss per trade: FVG -0.251 R vs -0.121 R in our replay.
- Our replay reproduces the source's fallback-cost rerun: FVG 72,625 trades and -0.121 R, against 72,631 and -0.1212 R.

## Why the numbers differ
1. **Stop fills (largest, and larger here than anywhere else).** Stops sit at the far side of a 3-bar gap or a sweep extreme, so they are tight.
   An hour that closes beyond a tight stop costs a large fraction of R.
| Variant | LEAN default mean R | LEAN stop-at-price mean R | ours mean R | matched stops R, LEAN default / ours |
|---|---:|---:|---:|---|
| FVG_obs | -0.251 | -0.131 | -0.121 | -1.274 / -1.053 |
| FVG_KZ_obs | -0.262 | -0.120 | -0.108 | -1.294 / -1.041 |
| IFVG_obs | -0.409 | -0.230 | -0.208 | -1.398 / -1.084 |
| IFVG_KZ_obs | -0.406 | -0.168 | -0.153 | -1.471 / -1.073 |
| SWEEP_obs | -0.500 | -0.221 | -0.195 | -1.547 / -1.086 |
| SWEEP_FVG_obs | -0.180 | -0.093 | -0.082 | -1.215 / -1.033 |

2. **Spread model.** LEAN pays each bar's spread. Ours charges the 2021-25 hourly median, as the source fallback (`tools/oursim.py:183-185`). LEAN's cost (observed minus zero-cost mean R) is slightly larger than ours.
3. **Cost line of the ledger.** The ledger used the sealed h1f broker spread for the 13 pairs that have one. That is why the ledger is less negative than both engines (`REPRODUCTION.md:3`).
4. **Trade counts.** LEAN has 73,356 FVG trades and ours 72,625. Earlier stop-outs free a pair for later gaps.

## Cost sensitivity (FVG)
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero | FVG_zero | -0.127 | -0.013 | -60.277% |
| observed | FVG_obs | -0.251 | -0.121 | -84.215% |
| 2x spread + 0.5 pip/side | FVG_x2 | -0.382 | -0.237 | -94.118% |

The source's gross rerun was -0.003 / -0.022 R for FVG (`REPRODUCTION.md:7`). Our zero-cost replay gives -0.013 R.

## LEAN-only extensions
- The `_fade` twins trade the opposite side with a mirrored stop. All six lose too (e.g. `FVG_fade` -84.977%). There is no hidden reverse edge.
- SWEEP_FVG with 1R or 3R targets, or a minimum risk of 0.5 or 1.0 ATR, still loses (Net Profit -24.717%, -26.900%, -26.517%, -24.396%).

## How to read the numbers
- **Mean per trade (R)** is the like-for-like number. R = net USD of a trade / USD risked at entry.
- **Net return and max drawdown depend on the risk per trade**, which differs between the source and LEAN. Compare them only within one row's risk level.
- LEAN "Net Profit" and "Drawdown" are LEAN's own statistics (account equity, daily). The "closed-trade" figures compound each trade's R at the run's risk (`tools/compare.py`). They are computed the same way for both engines.
- "Our sim replayed" is the source simulator, imported read-only by `tools/oursim.py`. It runs on exactly the bars and cost level LEAN sees: no sealed h1f bars, no 2026.
- The `_stopprice` LEAN runs change one thing: a triggered stop fills at the stop price, or at the open if the bar gaps through. That is the source simulators' rule.

## Difference checklist (common to all six ports)
| Factor | LEAN | Our simulators | Effect here |
|---|---|---|---|
| Stop fill | Default: a triggered stop fills at the worse of stop and bar close (`Lean/Common/Orders/Fills/FillModel.cs:374-391`) | At the stop, or at the open on a gap | Dominant. See the fill table above. |
| Entry price | Market order fills at the signal bar's closing bid/ask | Next bar's open plus half that bar's spread | Small, except next to the 00:00 server rollover bar and weekend gaps |
| Bid/ask vs mid | Quote bars: bid = mid - s/2, ask = mid + s/2 (`tools/convert.py:12`) | Mid prices plus a spread charge | Stops trigger on the bid/ask path in LEAN, on mid in ours |
| Spread model | Per-bar spread inside the quote bars | Same per-bar field, except continuation/ICT, which charge a 2021-25 hourly median (`tools/oursim.py:183-185`) | Small |
| Commission | $3.5 per side per 100k (`common/FeBase.cs:8`) | Same $7/lot from the data file | None |
| Swap | Booked at each server day change, x3 after Wednesday (`common/FeBase.cs:9`) | Same rule (`scan.py:157-160`) | None found |
| Sizing | Whole units at a fixed fraction of current equity | Fixed R per trade | Removed by measuring in R |
| Time zone | Bars carry IC server time; market hours set to UTC so `Time.Hour` = server hour (`INSTALL.md`, step 5) | Server time | None: 94-100% of LEAN trades match ours on pair and entry hour |
| Look-ahead | Decision at the signal bar close | ATR shifted one bar; entry next open | None found |

## Appendix: every variant run

Ours = `tools/oursim.py` on the same bars and cost level. A dash means LEAN-only (no source twin).

| Variant | src | cost | LEAN trades | ours trades | matched | LEAN mean R | ours mean R | LEAN win | LEAN Net Profit | LEAN Sharpe | LEAN Drawdown | matched stops R, LEAN / ours |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FVG_obs | existing | obs | 73,356 | 72,625 | 97.7% | -0.251 | -0.121 | 33.3% | -84.215% | -8.273 | 84.200% | -1.274 / -1.053 |
| FVG_KZ_obs | existing | obs | 31,809 | 31,735 | 99.4% | -0.262 | -0.108 | 33.0% | -56.571% | -7.853 | 56.600% | -1.294 / -1.041 |
| IFVG_obs | existing | obs | 75,499 | 74,688 | 97.5% | -0.409 | -0.208 | 30.9% | -95.441% | -11.184 | 95.400% | -1.398 / -1.084 |
| IFVG_KZ_obs | existing | obs | 26,933 | 26,859 | 99.1% | -0.406 | -0.153 | 32.3% | -66.523% | -9.381 | 66.500% | -1.471 / -1.073 |
| SWEEP_obs | existing | obs | 66,775 | 66,558 | 98.8% | -0.500 | -0.195 | 30.9% | -96.456% | -11.279 | 96.500% | -1.547 / -1.086 |
| SWEEP_FVG_obs | existing | obs | 17,130 | 17,082 | 99.2% | -0.180 | -0.082 | 35.8% | -26.567% | -8.823 | 26.600% | -1.215 / -1.033 |
| FVG_obs_stopprice | extension | obs | 73,356 | 72,625 | 97.7% | -0.131 | -0.121 | 33.3% | -61.845% | -6.27 | 62.000% | -1.087 / -1.053 |
| FVG_KZ_obs_stopprice | extension | obs | 31,809 | 31,735 | 99.4% | -0.120 | -0.108 | 33.0% | -31.716% | -6.483 | 31.900% | -1.075 / -1.041 |
| IFVG_obs_stopprice | extension | obs | 75,499 | 74,688 | 97.5% | -0.230 | -0.208 | 30.9% | -82.428% | -9.069 | 82.400% | -1.134 / -1.084 |
| IFVG_KZ_obs_stopprice | extension | obs | 26,933 | 26,859 | 99.1% | -0.168 | -0.153 | 32.3% | -36.367% | -7.965 | 36.400% | -1.114 / -1.073 |
| SWEEP_obs_stopprice | extension | obs | 66,775 | 66,558 | 98.8% | -0.221 | -0.195 | 30.9% | -77.140% | -8.723 | 77.100% | -1.142 / -1.086 |
| SWEEP_FVG_obs_stopprice | extension | obs | 17,130 | 17,082 | 99.2% | -0.093 | -0.082 | 35.8% | -14.741% | -8.065 | 14.800% | -1.066 / -1.033 |
| FVG_zero | extension | zero | 72,771 | 72,625 | 99.2% | -0.127 | -0.013 | 35.0% | -60.277% | -5.577 | 60.500% | -1.199 / -0.999 |
| FVG_x2 | extension | x2 | 74,195 | 72,625 | 96.1% | -0.382 | -0.237 | 31.4% | -94.118% | -10.407 | 94.100% | -1.355 / -1.111 |
| FVG_fade | extension | obs | - | - | - | - | - | - | -84.977% | -8.967 | 85.000% | - |
| FVG_KZ_fade | extension | obs | - | - | - | - | - | - | -56.254% | -8.254 | 56.300% | - |
| IFVG_fade | extension | obs | - | - | - | - | - | - | -94.521% | -11.305 | 94.500% | - |
| IFVG_KZ_fade | extension | obs | - | - | - | - | - | - | -68.027% | -10.121 | 68.000% | - |
| SWEEP_fade | extension | obs | - | - | - | - | - | - | -96.557% | -11.246 | 96.600% | - |
| SWEEP_FVG_fade | extension | obs | - | - | - | - | - | - | -26.596% | -8.788 | 26.700% | - |
| SWEEP_FVG_1R | extension | obs | - | - | - | - | - | - | -24.717% | -10.767 | 24.800% | - |
| SWEEP_FVG_3R | extension | obs | - | - | - | - | - | - | -26.900% | -7.85 | 27.000% | - |
| SWEEP_FVG_minrisk0.5 | extension | obs | - | - | - | - | - | - | -26.517% | -8.823 | 26.600% | - |
| SWEEP_FVG_minrisk1.0 | extension | obs | - | - | - | - | - | - | -24.396% | -8.802 | 24.500% | - |
| SWEEP_FVG_zero | extension | zero | 17,073 | 17,082 | 99.7% | -0.087 | -0.002 | 37.5% | -13.753% | -7.403 | 13.900% | -1.160 / -0.998 |
| SWEEP_FVG_x2 | extension | x2 | 17,201 | 17,082 | 98.9% | -0.279 | -0.168 | 33.9% | -38.161% | -10.108 | 38.200% | -1.277 / -1.071 |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.
