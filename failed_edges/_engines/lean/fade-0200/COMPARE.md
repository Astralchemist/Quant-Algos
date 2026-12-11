# 02:00 time-of-day fade: LEAN vs our simulator

**Rule:** at 02:00 server time, fade the previous 3-hour move if it exceeded 0.5 ATR. Target 2.5 ATR, stop 1.5 or 2.5 ATR, max hold 72 hours (`~/Development/algo-scan/REPORT.md:71-72`).
**Pairs:** GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD. XAUUSD is excluded, as in the source metrics (`metrics/scan_1105_fade0200/metrics.md:87`).
**LEAN runs:** 2007-2025, 0.2% risk per trade. Spread = the data files' `spread` field, IC's 2026 median by minute (`tools/convert.py:5`).
**Algorithm:** `scan-bracket/ScanBracket.cs` (family `fade`) + `common/FeBase.cs`.

## Survivor config (mx 0, SL 1.5), the one scored in the source metrics
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source, 11-05 scan rerun, 2006-2025, IC spread table + commission + swap, 1% risk | 5,414 | +1750% at 1% risk (338.4 R) | +0.063 R (0.06251) | 40.93% | -45.96% at 1% risk (-58.57 R) | `~/failed-edges/metrics/scan_1105_fade0200/metrics.md:6,10,14,18,21,22,29,30,86,88` |
| Our sim replayed on LEAN's bars | 5,293 | closed-trade +80.9% | +0.058 R | 40.8% | 11.1% | `variants/mx0_sl1.5_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 5,295 | -41.345% (closed-trade -40.8%) | -0.048 R | 40.6% | 47.200% (closed-trade 46.8%) | `variants/mx0_sl1.5_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 5,295 | 61.244% (closed-trade +62.4%) | +0.048 R | 40.6% | 11.300% (closed-trade 11.6%) | `variants/mx0_sl1.5_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## Small-account candidate (mx 2, SL 1.5; `small_account.py:23`)
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source, after the swap fix, 2006-2026 | not reported | not reported | +0.047 R | not reported | not reported | `~/Development/algo-scan/AGENT_NOTES_CLAUDE.md:37` |
| Source, before the swap fix | not reported | not reported | +0.074 R | not reported | not reported | `~/Development/algo-scan/AGENT_NOTES.md:46` |
| Our sim replayed on LEAN's bars | 5,091 | closed-trade +63.8% | +0.050 R | 40.5% | 11.8% | `variants/mx2_sl1.5_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 5,092 | -44.540% (closed-trade -44.1%) | -0.055 R | 40.4% | 50.000% (closed-trade 49.6%) | `variants/mx2_sl1.5_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 5,092 | 47.230% (closed-trade +48.1%) | +0.040 R | 40.4% | 13.200% (closed-trade 13.5%) | `variants/mx2_sl1.5_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

The source Sharpe for the survivor is 0.6365, annualised from monthly, with no risk-free rate (`metrics.md:25`). LEAN's Sharpe is -0.897 (`variants/mx0_sl1.5_obs/STATISTICS.txt`).

## Verdict
- **LEAN disagrees on the sign. This is a finding.**
- Our simulator, replayed on LEAN's own bars, gives +0.058 R per trade, close to the source's +0.063 R.
- LEAN with its default stop fill gives -0.048 R on the same trades (99.8% matched).
- All six survivor configs flip sign in LEAN. With stop-at-price fills, all six turn positive again.
- So the fade's edge exists only if stops fill at the stop price on the H1 path. The truth lies between the two H1 engines. Only an M5 or M1 replay can settle it.

## Why the numbers differ
1. **Stop fills (decisive here).** 59.2% of LEAN's trades end at the stop (`variants/mx0_sl1.5_obs/trades.csv`, `reason`). Matched stopped trades lose -1.197 R in LEAN and -1.016 R in ours.
   That extra loss per stop is larger than the whole edge.
| Variant | LEAN default mean R | LEAN stop-at-price mean R | ours mean R | matched stops R, LEAN default / ours |
|---|---:|---:|---:|---|
| mx0_sl1.5_obs | -0.048 | +0.048 | +0.058 | -1.197 / -1.016 |
| mx2_sl1.5_obs | -0.055 | +0.040 | +0.050 | -1.197 / -1.017 |
| mx3_sl1.5_obs | -0.046 | +0.048 | +0.058 | -1.195 / -1.017 |
| mx0_sl2.5_obs | -0.009 | +0.039 | +0.047 | -1.128 / -1.009 |
| mx2_sl2.5_obs | -0.013 | +0.036 | +0.044 | -1.129 / -1.009 |
| mx3_sl2.5_obs | -0.009 | +0.039 | +0.047 | -1.128 / -1.009 |

   The 2.5 ATR stop variants lose less to the fill model, because each overshoot is a smaller share of the risk.
2. **Spread at the rollover hour.** The 5-pair files carry IC's 2026 spread by minute, which spikes at 00:00 server. EURAUD shows 20 pips on the 2007-03-19 00:00 bar (`~/Development/algo-scan/data/h1_EURAUD.npz`, `spread` field).
   LEAN fills an entry at the signal bar's close quote. Ours fills at the next bar's open.
   This matters for the `hour1` variant: entries are decided on the 00:00 bar's close.
   Example: EURAUD short 2007-03-19 filled at 1.67247, 10 pips below mid (`variants/hour1/trades.csv`). LEAN was stopped at 03:00; ours hit the target at 12:00.
   In `hour1`, 307 of 3,766 matched LEAN stop-outs end above -0.5 R in ours (from `variants/hour1/trades.csv` and `ours.csv`). This is why `hour1` shows ours +0.042 R vs LEAN -0.200 R.
   At 02:00 the signal bar is the 01:00 bar (2.2 pips on that day for EURAUD), so the base config is barely affected.
3. **Cost line of the source.** The source charged IC's spread table, commission and swap, no slippage (`metrics.md:88`). Its cost was 0.04692 R per trade, mostly commission (`metrics.md:68`).
   The LEAN runs charge the same commission and swap, and the data files' `spread` field. The cost lines look close; the zero-cost twin below confirms costs are not the cause.
4. **Period.** The source metrics include 2006 (5,414 trades). LEAN trades from 2007 (5,295 trades).
5. **Exact survivors.** The exact four surviving tuples were not saved. The six-config grid contains every tuple matching the description (`specs/fade_existing.py`, header comment).

## Cost sensitivity (mx 2, SL 1.5)
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero | mx2_sl1.5_zero | -0.001 | +0.094 | -4.067% |
| observed | mx2_sl1.5_obs | -0.055 | +0.050 | -44.540% |
| 2x spread + 0.5 pip/side | mx2_sl1.5_x2 | -0.111 | +0.012 | -68.504% |

At zero cost LEAN is still at -0.001 R. The source's gross figure was +0.1094 R (`metrics.md:63`). Under LEAN's fill rule the gross edge is gone.

## Sweeps (LEAN-side)
- Entry hours 0, 1, 3, 4, 22 and 23 are all negative in LEAN. Of these, ours is positive only at hour 1 (see cause 2).
- Following the move instead of fading loses in both engines: LEAN -0.268 R, ours -0.147 R.
- Longer lookbacks (6, 12 h), higher thresholds, shorter holds and other targets are all negative in LEAN.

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
| mx2_sl1.5_obs | existing | obs | 5,092 | 5,091 | 99.8% | -0.055 | +0.050 | 40.4% | -44.540% | -0.972 | 50.000% | -1.197 / -1.017 |
| mx2_sl2.5_obs | existing | obs | 4,868 | 4,867 | 99.8% | -0.013 | +0.044 | 52.9% | -13.180% | -0.869 | 20.500% | -1.129 / -1.009 |
| mx0_sl1.5_obs | existing | obs | 5,295 | 5,293 | 99.8% | -0.048 | +0.058 | 40.6% | -41.345% | -0.897 | 47.200% | -1.197 / -1.016 |
| mx0_sl2.5_obs | existing | obs | 5,062 | 5,061 | 99.8% | -0.009 | +0.047 | 53.0% | -10.480% | -0.81 | 18.200% | -1.128 / -1.009 |
| mx3_sl1.5_obs | existing | obs | 5,245 | 5,244 | 99.8% | -0.046 | +0.058 | 40.6% | -40.206% | -0.89 | 46.100% | -1.195 / -1.017 |
| mx3_sl2.5_obs | existing | obs | 5,016 | 5,016 | 99.8% | -0.009 | +0.047 | 53.0% | -10.380% | -0.816 | 18.000% | -1.128 / -1.009 |
| mx2_sl1.5_obs_stopprice | extension | obs | 5,092 | 5,091 | 99.8% | +0.040 | +0.050 | 40.4% | 47.230% | -0.215 | 13.200% | -1.037 / -1.017 |
| mx2_sl2.5_obs_stopprice | extension | obs | 4,868 | 4,867 | 99.8% | +0.036 | +0.044 | 52.9% | 39.569% | -0.366 | 10.800% | -1.023 / -1.009 |
| mx0_sl1.5_obs_stopprice | extension | obs | 5,295 | 5,293 | 99.8% | +0.048 | +0.058 | 40.6% | 61.244% | -0.13 | 11.300% | -1.036 / -1.016 |
| mx0_sl2.5_obs_stopprice | extension | obs | 5,062 | 5,061 | 99.8% | +0.039 | +0.047 | 53.0% | 46.141% | -0.301 | 10.300% | -1.023 / -1.009 |
| mx3_sl1.5_obs_stopprice | extension | obs | 5,245 | 5,244 | 99.8% | +0.048 | +0.058 | 40.6% | 61.436% | -0.13 | 12.200% | -1.036 / -1.017 |
| mx3_sl2.5_obs_stopprice | extension | obs | 5,016 | 5,016 | 99.8% | +0.039 | +0.047 | 53.0% | 45.425% | -0.31 | 10.800% | -1.023 / -1.009 |
| mx2_sl1.5_zero | extension | zero | 5,085 | 5,085 | 100.0% | -0.001 | +0.094 | 41.3% | -4.067% | -0.537 | 21.800% | -1.170 / -1.000 |
| mx2_sl1.5_x2 | extension | x2 | 5,097 | 5,089 | 99.7% | -0.111 | +0.012 | 38.6% | -68.504% | -1.41 | 70.200% | -1.207 / -0.994 |
| hour0 | extension | obs | 6,026 | 6,060 | 98.5% | -0.061 | -0.164 | 40.1% | -53.437% | -1.009 | 53.900% | -1.197 / -0.999 |
| hour1 | extension | obs | 5,874 | 5,856 | 99.1% | -0.200 | +0.042 | 34.8% | -90.772% | -2.218 | 90.900% | -1.181 / -0.815 |
| hour3 | extension | obs | 5,956 | 5,961 | 99.9% | -0.095 | -0.001 | 38.8% | -68.626% | -1.321 | 69.800% | -1.188 / -1.018 |
| hour4 | extension | obs | 7,133 | 7,129 | 99.8% | -0.112 | -0.017 | 38.3% | -80.437% | -1.492 | 81.000% | -1.194 / -1.021 |
| hour22 | extension | obs | 8,300 | 8,314 | 99.9% | -0.204 | -0.094 | 35.6% | -96.750% | -2.412 | 96.800% | -1.206 / -1.020 |
| hour23 | extension | obs | 7,643 | 7,641 | 99.8% | -0.180 | -0.072 | 36.5% | -93.859% | -2.173 | 93.900% | -1.210 / -1.025 |
| follow | extension | obs | 5,140 | 5,138 | 99.9% | -0.268 | -0.147 | 32.7% | -93.808% | -2.576 | 93.800% | -1.193 / -1.010 |
| L6 | extension | obs | 8,413 | 8,408 | 99.7% | -0.135 | -0.021 | 37.5% | -90.039% | -1.808 | 90.400% | -1.194 / -1.011 |
| L12 | extension | obs | 7,832 | 7,823 | 99.7% | -0.149 | -0.034 | 36.9% | -90.584% | -2.072 | 90.900% | -1.190 / -1.007 |
| th0.75 | extension | obs | 2,515 | 2,516 | 100.0% | -0.054 | +0.048 | 40.3% | -24.799% | -1.077 | 27.800% | -1.190 / -1.016 |
| th1.0 | extension | obs | 1,202 | 1,201 | 99.9% | -0.106 | +0.003 | 38.9% | -22.926% | -1.556 | 23.600% | -1.204 / -1.021 |
| hold8 | extension | obs | 5,312 | 5,312 | 100.0% | -0.020 | +0.039 | 49.4% | -20.415% | -0.913 | 27.200% | -1.195 / -1.020 |
| hold24 | extension | obs | 5,133 | 5,131 | 99.9% | -0.063 | +0.036 | 42.1% | -48.773% | -1.081 | 52.700% | -1.199 / -1.021 |
| tp0.75 | extension | obs | 5,300 | 5,299 | 100.0% | -0.055 | +0.006 | 68.2% | -44.689% | -1.686 | 47.200% | -1.187 / -1.000 |
| tp1.5 | extension | obs | 5,257 | 5,252 | 99.9% | -0.064 | +0.025 | 52.1% | -49.970% | -1.301 | 54.400% | -1.192 / -1.007 |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.
