# Prior-day / prior-week break continuation: LEAN vs our simulator

**Rule:** after a break of the prior day's (D) or week's (W) high or low, trade in the break direction. Exit on time or at a 2R target (pre-registered, `~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_continuation.md`).
**Pairs:** 19 FX pairs. **LEAN runs:** 2007-2025, 0.02% risk per trade.
**Algorithm:** `continuation/*.cs` in the build list + `common/FeBase.cs`. Swap is the worse side's cost every night, credits ignored, as the source (`continuation.py:39`).

## The four pre-registered cells
### D time
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (sealed h1f broker spread where available) | 28,791 / 27,319 | not reported | -0.044 / -0.067 R | 0.43 | not reported | `~/Development/algo-scan/protocol_2026-11-08/continuation.out:3` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.058 / -0.085 R | not reported | not reported | `~/failed-edges/reruns/continuation/REPRODUCTION.md:7` |
| Source rerun, full period, same fallback cost, 1% risk | 56,110 | -100% at 1% risk (-3993 R) | -0.07115 R | 43.2% | -100% at 1% risk (-4025 R) | `~/failed-edges/metrics/continuation/D_time_FX/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 56,110 | closed-trade -55.1% | -0.071 R | 43.2% | 55.3% | `variants/D_time_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 56,327 | -72.664% (closed-trade -72.6%) | -0.115 R | 42.7% | 72.700% (closed-trade 72.6%) | `variants/D_time_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 56,327 | -59.654% (closed-trade -59.6%) | -0.080 R | 42.7% | 59.800% (closed-trade 59.7%) | `variants/D_time_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### D 2R
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (sealed h1f broker spread where available) | 29,371 / 27,802 | not reported | -0.045 / -0.065 R | 0.44 | not reported | `~/Development/algo-scan/protocol_2026-11-08/continuation.out:7` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.059 / -0.083 R | not reported | not reported | `~/failed-edges/reruns/continuation/REPRODUCTION.md:10` |
| Source rerun, full period, same fallback cost, 1% risk | 57,174 | -100% at 1% risk (-4033 R) | -0.07054 R | 43.37% | -100% at 1% risk (-4045 R) | `~/failed-edges/metrics/continuation/D_2R_FX/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 57,173 | closed-trade -55.4% | -0.071 R | 43.4% | 55.5% | `variants/D_2R_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 57,345 | -72.864% (closed-trade -72.8%) | -0.113 R | 42.9% | 72.900% (closed-trade 72.8%) | `variants/D_2R_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 57,345 | -59.790% (closed-trade -59.7%) | -0.079 R | 42.9% | 59.800% (closed-trade 59.8%) | `variants/D_2R_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### W time
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (sealed h1f broker spread where available) | 6,290 / 5,996 | not reported | -0.059 / -0.104 R | 0.42 | not reported | `~/Development/algo-scan/protocol_2026-11-08/continuation.out:11` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.067 / -0.112 R | not reported | not reported | `~/failed-edges/reruns/continuation/REPRODUCTION.md:13` |
| Source rerun, full period, same fallback cost, 1% risk | 12,286 | -100% at 1% risk (-1085 R) | -0.08832 R | 42.63% | -100% at 1% risk (-1130 R) | `~/failed-edges/metrics/continuation/W_time_FX/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 12,286 | closed-trade -19.7% | -0.089 R | 42.6% | 20.2% | `variants/W_time_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 12,312 | -23.988% (closed-trade -23.9%) | -0.111 R | 42.4% | 24.500% (closed-trade 24.3%) | `variants/W_time_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 12,312 | -20.561% (closed-trade -20.5%) | -0.093 R | 42.4% | 21.200% (closed-trade 21.0%) | `variants/W_time_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |
### W 2R
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source ledger, 2007-16 / 2017-25 (sealed h1f broker spread where available) | 6,412 / 6,117 | not reported | -0.056 / -0.092 R | 0.42 | not reported | `~/Development/algo-scan/protocol_2026-11-08/continuation.out:15` |
| Source rerun, h1f-free fallback cost, 2007-16 / 2017-25 | see ledger | not reported | -0.063 / -0.101 R | not reported | not reported | `~/failed-edges/reruns/continuation/REPRODUCTION.md:16` |
| Source rerun, full period, same fallback cost, 1% risk | 12,530 | -100% at 1% risk (-1023 R) | -0.08166 R | 42.97% | -100% at 1% risk (-1037 R) | `~/failed-edges/metrics/continuation/W_2R_FX/metrics.md:6,14,18,21,22,29,30` |
| Our sim replayed on LEAN's bars | 12,529 | closed-trade -18.6% | -0.082 R | 43.0% | 18.7% | `variants/W_2R_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 12,551 | -23.032% (closed-trade -23.0%) | -0.104 R | 42.7% | 23.200% (closed-trade 23.1%) | `variants/W_2R_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 12,551 | -19.484% (closed-trade -19.4%) | -0.086 R | 42.7% | 19.700% (closed-trade 19.6%) | `variants/W_2R_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## Verdict
- **LEAN agrees on the sign in all four cells.** Every engine says the rule loses after costs.
- LEAN loses more per trade: D time -0.115 R vs -0.071 R in our replay.
- Our replay reproduces the source's own fallback-cost rerun: 56,110 trades and -0.071 R, against 56,110 and -0.07115 R in `metrics.md`.
- The ledger figures (-0.044 / -0.067 R for D time) are less negative. They used the sealed h1f broker spread where a pair had one.

## Why the numbers differ
1. **Stop fills (largest).** Matched stopped trades lose -1.149 R in LEAN and -1.038 R in ours (D time).
| Variant | LEAN default mean R | LEAN stop-at-price mean R | ours mean R | matched stops R, LEAN default / ours |
|---|---:|---:|---:|---|
| D_time_obs | -0.115 | -0.080 | -0.071 | -1.149 / -1.038 |
| D_2R_obs | -0.113 | -0.079 | -0.071 | -1.148 / -1.037 |
| W_time_obs | -0.111 | -0.093 | -0.089 | -1.091 / -1.040 |
| W_2R_obs | -0.104 | -0.086 | -0.082 | -1.091 / -1.040 |

2. **Spread model.** LEAN pays each bar's own spread. Our replay charges the 2021-25 hourly median of that spread (`tools/oursim.py:183-185`), as the source fallback does.
   LEAN's cost (observed minus zero-cost mean R) is slightly larger than ours. Most of the gap remains at zero cost, so fills dominate.
3. **Cost line of the ledger.** The ledger used the sealed h1f broker spread where available (`continuation.py:28`). That cannot be loaded here, so the ledger is not matched exactly (`REPRODUCTION.md:3`).
4. **Entry reference.** LEAN measures risk and target from the signal bar's mid close. Ours measures from the next bar's open. LEAN cannot know the next open when it sends the order.
5. **Trade counts.** LEAN has 56,327 trades and ours 56,110. Earlier stop-outs free a pair sooner.
6. **Accounting check.** Without the USD sweep of closed P&L, LEAN's Sharpe moved from -4.20 to -1.49. That came from FX drift on balances held in quote currencies (`runs_test/cont_D_time_nosweep_risk0.0002/*-summary.json`).

## Cost sensitivity (D time)
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero | D_time_zero | -0.042 | -0.007 | -38.119% |
| observed | D_time_obs | -0.115 | -0.071 | -72.664% |
| 2x spread + 0.5 pip/side | D_time_x2 | -0.176 | -0.119 | -86.407% |

The source's gross rerun was -0.003 / -0.012 R for D time (`REPRODUCTION.md:7`). Our zero-cost replay gives -0.007 R, consistent with it.

## LEAN-only extensions
Stop distance, hold, target R and the faded direction have no source twin. All 14 lose money in LEAN (Net Profit -62.334%, -93.736%, -41.071%, -75.878%, -71.817%, -17.236%, -41.122%, -10.375%, -22.972%, -21.163%, -74.582%, -72.257%, -23.474%, -22.953%).
The faded direction loses too (`D_time_fade` -62.334%), so this is not a sign-flip edge.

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
| D_time_obs | existing | obs | 56,327 | 56,110 | 99.4% | -0.115 | -0.071 | 42.7% | -72.664% | -4.199 | 72.700% | -1.149 / -1.038 |
| D_2R_obs | existing | obs | 57,345 | 57,173 | 99.4% | -0.113 | -0.071 | 42.9% | -72.864% | -4.434 | 72.900% | -1.148 / -1.037 |
| W_time_obs | existing | obs | 12,312 | 12,286 | 99.5% | -0.111 | -0.089 | 42.4% | -23.988% | -4.29 | 24.500% | -1.091 / -1.040 |
| W_2R_obs | existing | obs | 12,551 | 12,529 | 99.5% | -0.104 | -0.082 | 42.7% | -23.032% | -4.606 | 23.200% | -1.091 / -1.040 |
| D_time_obs_stopprice | extension | obs | 56,327 | 56,110 | 99.4% | -0.080 | -0.071 | 42.7% | -59.654% | -3.557 | 59.800% | -1.051 / -1.038 |
| D_2R_obs_stopprice | extension | obs | 57,345 | 57,173 | 99.4% | -0.079 | -0.071 | 42.9% | -59.790% | -3.768 | 59.800% | -1.051 / -1.037 |
| W_time_obs_stopprice | extension | obs | 12,312 | 12,286 | 99.5% | -0.093 | -0.089 | 42.4% | -20.561% | -4.13 | 21.200% | -1.045 / -1.040 |
| W_2R_obs_stopprice | extension | obs | 12,551 | 12,529 | 99.5% | -0.086 | -0.082 | 42.7% | -19.484% | -4.43 | 19.700% | -1.045 / -1.040 |
| D_time_zero | extension | zero | 56,103 | 56,110 | 99.9% | -0.042 | -0.007 | 45.3% | -38.119% | -2.507 | 38.700% | -1.106 / -1.006 |
| D_time_x2 | extension | x2 | 56,620 | 56,110 | 98.8% | -0.176 | -0.119 | 40.5% | -86.407% | -5.541 | 86.400% | -1.185 / -1.055 |
| D_time_fade | extension | obs | - | - | - | - | - | - | -62.334% | -4.077 | 62.400% | - |
| D_time_stop0.25 | extension | obs | - | - | - | - | - | - | -93.736% | -4.643 | 93.800% | - |
| D_time_stop1.0 | extension | obs | - | - | - | - | - | - | -41.071% | -4.904 | 41.300% | - |
| D_time_hold12 | extension | obs | - | - | - | - | - | - | -75.878% | -5.215 | 75.900% | - |
| D_time_hold48 | extension | obs | - | - | - | - | - | - | -71.817% | -3.768 | 71.900% | - |
| W_time_fade | extension | obs | - | - | - | - | - | - | -17.236% | -4.795 | 17.800% | - |
| W_time_stop0.25 | extension | obs | - | - | - | - | - | - | -41.122% | -3.389 | 41.300% | - |
| W_time_stop1.0 | extension | obs | - | - | - | - | - | - | -10.375% | -6.872 | 10.500% | - |
| W_time_hold60 | extension | obs | - | - | - | - | - | - | -22.972% | -5.327 | 23.100% | - |
| W_time_hold240 | extension | obs | - | - | - | - | - | - | -21.163% | -3.003 | 21.500% | - |
| D_1R | extension | obs | - | - | - | - | - | - | -74.582% | -5.297 | 74.600% | - |
| D_3R | extension | obs | - | - | - | - | - | - | -72.257% | -4.215 | 72.300% | - |
| W_1R | extension | obs | - | - | - | - | - | - | -23.474% | -5.461 | 23.600% | - |
| W_3R | extension | obs | - | - | - | - | - | - | -22.953% | -4.376 | 23.200% | - |
| W_time_zero | extension | zero | 12,279 | 12,286 | 99.9% | -0.040 | -0.022 | 44.7% | -9.526% | -3.509 | 10.800% | -1.050 / -1.002 |
| W_time_x2 | extension | x2 | 12,355 | 12,286 | 99.2% | -0.141 | -0.112 | 41.3% | -29.469% | -4.61 | 29.700% | -1.107 / -1.048 |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.
