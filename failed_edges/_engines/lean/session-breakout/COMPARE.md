# Session breakout (scan.py `brk`): LEAN vs our simulator

**Rule:** at a set server hour, take the range of the prior L bars. When price breaks it by a buffer, fade the break. Exits: target and stop in ATR, plus a max hold.
**Configs:** the top 5 by discovery fit t in `~/Development/algo-scan/results/scan_brk.csv` (4,050 configs, `scan.py:279-283`).
**Pairs:** GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD. **LEAN runs:** 2007-2025, 0.2% risk per trade.
**Algorithm:** `scan-bracket/ScanBracket.cs` (family `brk`) + `common/FeBase.cs`.

## What "our simulator" means here
- No source output exists in R for these configs at today's cost line.
- The source scan rows are in ATR units per trade, split fit 2006-2015 / validation 2016-2020 / test 2021-2025 (`~/Development/algo-scan/REPORT.md:41-43`).
- The original scan also includes XAUUSD and predates the swap fix. The 11-05 rerun fixes swap and cuts 2026, but still loads XAUUSD (`~/failed-edges/reruns/scan_1105/out/scan.err:6`).
- So the like-for-like "our sim" is `scan.simulate`, replayed by `tools/oursim.py` on LEAN's 5 FX pairs, 2007-2025, in R.

## All five configs
| Config (hour, L, buf, dir, tp, sl, hold) | Scan n fit / val / test | Scan mean, ATR units, original | Scan mean, ATR units, 11-05 rerun | Ours trades | Ours mean R | Ours win | LEAN trades | LEAN mean R | LEAN win | LEAN Net Profit | LEAN Drawdown | LEAN stop-at-price mean R | Source rows |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `(7, 12, 0.25, 0, 1.0, 2.5, 24)` | 371 / 272 / 377 | +0.1510 / -0.1651 / -0.1101 | +0.1617 / -0.1656 / -0.1116 | 931 | -0.013 | 70.9% | 931 | -0.034 | 72.1% | -6.189% | 10.800% | -0.003 | `scan_brk.csv:421`, `scan_1105_brk/variants.csv:441` |
| `(7, 24, 0.25, 0, 2.0, 2.5, 72)` | 228 / 175 / 223 | +0.2400 / -0.0924 / +0.1034 | +0.2549 / -0.0712 / +0.0941 | 567 | +0.057 | 59.1% | 567 | +0.019 | 59.8% | 2.017% | 4.800% | +0.062 | `scan_brk.csv:613`, `scan_1105_brk/variants.csv:613` |
| `(7, 6, 0.25, 0, 1.0, 2.5, 24)` | 587 / 407 / 567 | +0.1050 / -0.1343 / -0.0869 | +0.1114 / -0.1346 / -0.0882 | 1,398 | -0.011 | 71.0% | 1,398 | -0.034 | 72.0% | -9.286% | 13.900% | -0.005 | `scan_brk.csv:239`, `scan_1105_brk/variants.csv:279` |
| `(7, 24, 0.25, 0, 2.0, 2.5, 24)` | 229 / 175 / 223 | +0.2271 / -0.0545 / +0.0412 | +0.2431 / -0.0336 / +0.0347 | 568 | +0.046 | 57.6% | 568 | +0.009 | 58.3% | 0.861% | 4.600% | +0.049 | `scan_brk.csv:612`, `scan_1105_brk/variants.csv:612` |
| `(7, 12, 0.25, 0, 1.0, 2.5, 72)` | 371 / 272 / 377 | +0.1314 / -0.1589 / -0.1094 | +0.1416 / -0.1591 / -0.1110 | 931 | -0.015 | 71.3% | 931 | -0.037 | 72.4% | -6.680% | 11.400% | -0.005 | `scan_brk.csv:442`, `scan_1105_brk/variants.csv:442` |

Source rows: `~/Development/algo-scan/results/scan_brk.csv` and `~/failed-edges/metrics/scan_1105_brk/variants.csv`, line numbers as given.

## Base config (L24, TP 2.0, hold 72) in the common layout
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source scan, ATR units, fit / val / test (incl. XAUUSD) | 228 / 175 / 223 | not reported | +0.2400 / -0.0924 / +0.1034 ATR | not reported | fit 21.0765 ATR units (`fit_dd`) | `~/Development/algo-scan/results/scan_brk.csv:613` |
| Our sim replayed on LEAN's bars | 567 | closed-trade +6.6% | +0.057 R | 59.1% | 3.7% | `variants/h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 567 | 2.017% (closed-trade +2.0%) | +0.019 R | 59.8% | 4.800% (closed-trade 4.8%) | `variants/h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 567 | 7.131% (closed-trade +7.1%) | +0.062 R | 59.8% | 3.400% (closed-trade 3.4%) | `variants/h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## Verdict
- **LEAN agrees on the sign for all five configs.** The L24 configs are small positives in both engines. The L6 and L12 configs are small negatives in both.
- LEAN shrinks the L24 edge: +0.019 R vs +0.057 R for the base config. LEAN's whole-book result is 2.017% over 19 years.
- The source scan agrees: every config fails validation (negative 2016-2020 mean). The L24 configs are positive again in the test split.
- No engine shows an edge worth trading. With 567 trades in 19 years, the base config is also too thin to test well.

## Why the numbers differ
1. **Stop fills.** Matched stopped trades lose -1.133 R in LEAN and -1.011 R in ours. Stop-at-price LEAN gives +0.062 R, on top of ours.
2. **Units and universe of the scan.** The scan reports ATR units, not R; this family's stop is 2.5 ATR. The scan includes XAUUSD and the original includes 2026.
3. **Trade sets match 100%** on pair and entry hour for every config, so the rule port is exact.

## Cost and sweep extensions (L12, hold 24)
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero | h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_zero | -0.010 | +0.018 | -1.986% |
| observed | h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_obs | -0.034 | -0.013 | -6.189% |
| 2x spread + 0.5 pip/side | h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_x2 | -0.063 | -0.045 | -11.113% |

- Moving the session hour to 8, 12, 13 or 14 makes both engines more negative (appendix).
- Following the break instead of fading it loses in both: LEAN -0.171 R, ours -0.118 R.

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
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_obs | existing | obs | 931 | 931 | 100.0% | -0.034 | -0.013 | 72.1% | -6.189% | -2.842 | 10.800% | -1.138 / -1.015 |
| h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs | existing | obs | 567 | 567 | 100.0% | +0.019 | +0.057 | 59.8% | 2.017% | -2.353 | 4.800% | -1.133 / -1.011 |
| h7_L6_buf0.25_fade_tp1.0_sl2.5_hold24_obs | existing | obs | 1,398 | 1,398 | 100.0% | -0.034 | -0.011 | 72.0% | -9.286% | -2.471 | 13.900% | -1.131 / -1.015 |
| h7_L24_buf0.25_fade_tp2.0_sl2.5_hold24_obs | existing | obs | 568 | 568 | 100.0% | +0.009 | +0.046 | 58.3% | 0.861% | -2.509 | 4.600% | -1.138 / -1.007 |
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold72_obs | existing | obs | 931 | 931 | 100.0% | -0.037 | -0.015 | 72.4% | -6.680% | -2.823 | 11.400% | -1.135 / -1.017 |
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_obs_stopprice | extension | obs | 931 | 931 | 100.0% | -0.003 | -0.013 | 72.1% | -0.650% | -2.896 | 8.400% | -1.022 / -1.015 |
| h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs_stopprice | extension | obs | 567 | 567 | 100.0% | +0.062 | +0.057 | 59.8% | 7.131% | -2.326 | 3.400% | -1.023 / -1.011 |
| h7_L6_buf0.25_fade_tp1.0_sl2.5_hold24_obs_stopprice | extension | obs | 1,398 | 1,398 | 100.0% | -0.005 | -0.011 | 72.0% | -1.565% | -2.415 | 10.000% | -1.022 / -1.015 |
| h7_L24_buf0.25_fade_tp2.0_sl2.5_hold24_obs_stopprice | extension | obs | 568 | 568 | 100.0% | +0.049 | +0.046 | 58.3% | 5.636% | -2.503 | 3.100% | -1.023 / -1.007 |
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold72_obs_stopprice | extension | obs | 931 | 931 | 100.0% | -0.005 | -0.015 | 72.4% | -1.075% | -2.871 | 8.300% | -1.022 / -1.017 |
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_zero | extension | zero | 931 | 931 | 100.0% | -0.010 | +0.018 | 72.3% | -1.986% | -2.677 | 8.300% | -1.125 / -1.000 |
| h7_L12_buf0.25_fade_tp1.0_sl2.5_hold24_x2 | extension | x2 | 931 | 931 | 100.0% | -0.063 | -0.045 | 70.2% | -11.113% | -2.99 | 13.800% | -1.145 / -1.028 |
| hour8 | extension | obs | 555 | 555 | 100.0% | -0.052 | -0.012 | 56.4% | -5.724% | -2.814 | 7.700% | -1.132 / -1.012 |
| hour12 | extension | obs | 1,938 | 1,940 | 100.0% | -0.112 | -0.044 | 54.1% | -35.396% | -2.2 | 37.400% | -1.159 / -1.005 |
| hour13 | extension | obs | 1,539 | 1,539 | 100.0% | -0.129 | -0.059 | 53.3% | -33.037% | -2.296 | 34.700% | -1.175 / -1.017 |
| hour14 | extension | obs | 1,523 | 1,523 | 100.0% | -0.134 | -0.066 | 53.3% | -33.804% | -2.306 | 34.600% | -1.172 / -1.019 |
| follow | extension | obs | 569 | 568 | 99.8% | -0.171 | -0.118 | 50.6% | -17.781% | -3.008 | 18.400% | -1.150 / -1.020 |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.
