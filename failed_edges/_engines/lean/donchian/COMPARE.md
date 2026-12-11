# Donchian all-hours breakout (scan.py `brkall`): LEAN vs our simulator

**Rule:** on any hour, when price breaks the L-bar high or low by a buffer, follow or fade it. Target 3 ATR, stop 1.5 ATR, max hold 168 hours (`scan.py:285-288`, `scan.py:323-325`).
**Configs:** all 20 of the scan grid (L 12-168, buffer 0 or 0.25 ATR, follow or fade).
**Pairs:** GBPCAD, EURAUD, USDCAD, EURCAD, AUDCAD. **LEAN runs:** 2007-2025, 0.02% risk per trade.
**Algorithm:** `scan-bracket/ScanBracket.cs` (family `brkall`) + `common/FeBase.cs`.

## What "our simulator" means here
- No source output exists in R for these configs at today's cost line.
- The scan rows are ATR units per trade, split fit 2006-2015 / validation 2016-2020 / test 2021-2025 (`~/Development/algo-scan/REPORT.md:41-43`). Divide by the 1.5 ATR stop for R.
- The original scan includes XAUUSD and 2026 and predates the swap fix. The 11-05 rerun fixes swap and cuts 2026, but still loads XAUUSD (`~/failed-edges/reruns/scan_1105/out/scan.err:6`).
- So the like-for-like "our sim" is `scan.simulate`, replayed by `tools/oursim.py` on LEAN's 5 FX pairs, 2007-2025, in R.

## All 20 configs
| Config | Scan mean fit / val / test, ATR units, original | Same, 11-05 rerun | Ours trades | Ours mean R | LEAN trades | LEAN mean R | LEAN Net Profit | LEAN Drawdown | LEAN stop-at-price mean R | Source line |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| L12_buf0.0_fade | -0.0607 / -0.1006 / -0.0398 | -0.0823 / -0.1114 / -0.0492 | 35,451 | -0.052 | 35,400 | -0.174 | -70.847% | 71.000% | -0.051 | 2 |
| L12_buf0.0_follow | -0.1149 / -0.0892 / -0.1244 | -0.1187 / -0.0996 / -0.1330 | 31,917 | -0.087 | 32,111 | -0.223 | -76.111% | 76.100% | -0.096 | 3 |
| L12_buf0.25_fade | -0.0549 / -0.1050 / -0.0570 | -0.0744 / -0.1140 / -0.0649 | 30,549 | -0.054 | 30,472 | -0.179 | -66.439% | 66.500% | -0.053 | 4 |
| L12_buf0.25_follow | -0.1038 / -0.0980 / -0.1229 | -0.1163 / -0.1069 / -0.1314 | 26,834 | -0.088 | 26,942 | -0.221 | -69.615% | 69.600% | -0.092 | 5 |
| L24_buf0.0_fade | -0.0485 / -0.0853 / -0.0198 | -0.0715 / -0.0964 / -0.0291 | 28,414 | -0.040 | 28,310 | -0.162 | -60.076% | 60.200% | -0.041 | 6 |
| L24_buf0.0_follow | -0.0826 / -0.0776 / -0.1332 | -0.0923 / -0.0887 / -0.1423 | 22,718 | -0.083 | 22,828 | -0.212 | -62.029% | 62.100% | -0.093 | 7 |
| L24_buf0.25_fade | -0.0445 / -0.1074 / -0.0099 | -0.0679 / -0.1172 / -0.0188 | 23,036 | -0.039 | 22,919 | -0.165 | -53.072% | 53.300% | -0.042 | 8 |
| L24_buf0.25_follow | -0.0623 / -0.0743 / -0.1355 | -0.0753 / -0.0858 / -0.1442 | 18,600 | -0.078 | 18,666 | -0.206 | -53.785% | 53.800% | -0.086 | 9 |
| L48_buf0.0_fade | -0.0382 / -0.1135 / -0.0133 | -0.0652 / -0.1248 / -0.0231 | 21,083 | -0.041 | 20,978 | -0.161 | -49.192% | 49.500% | -0.040 | 10 |
| L48_buf0.0_follow | -0.0793 / -0.0811 / -0.1688 | -0.0867 / -0.0910 / -0.1763 | 16,208 | -0.090 | 16,263 | -0.217 | -50.732% | 50.800% | -0.100 | 11 |
| L48_buf0.25_fade | -0.0382 / -0.1404 / -0.0067 | -0.0665 / -0.1505 / -0.0156 | 16,767 | -0.042 | 16,693 | -0.163 | -42.057% | 42.300% | -0.043 | 12 |
| L48_buf0.25_follow | -0.0916 / -0.0603 / -0.1344 | -0.1025 / -0.0709 / -0.1429 | 13,201 | -0.079 | 13,240 | -0.206 | -42.020% | 42.100% | -0.088 | 13 |
| L96_buf0.0_fade | -0.0097 / -0.0985 / -0.0355 | -0.0336 / -0.1114 / -0.0469 | 14,774 | -0.031 | 14,678 | -0.149 | -35.546% | 35.800% | -0.032 | 14 |
| L96_buf0.0_follow | -0.1010 / -0.0646 / -0.1345 | -0.1028 / -0.0753 / -0.1425 | 11,327 | -0.089 | 11,362 | -0.212 | -38.233% | 38.300% | -0.097 | 15 |
| L96_buf0.25_fade | +0.0053 / -0.1167 / -0.0023 | -0.0231 / -0.1267 / -0.0118 | 11,756 | -0.021 | 11,693 | -0.142 | -28.296% | 28.600% | -0.026 | 16 |
| L96_buf0.25_follow | -0.1275 / -0.0800 / -0.1312 | -0.1304 / -0.0913 / -0.1403 | 9,264 | -0.097 | 9,282 | -0.220 | -33.592% | 33.600% | -0.101 | 17 |
| L168_buf0.0_fade | +0.0217 / -0.1003 / -0.0067 | +0.0040 / -0.1129 / -0.0188 | 11,011 | -0.013 | 10,947 | -0.128 | -24.522% | 25.000% | -0.012 | 18 |
| L168_buf0.0_follow | -0.1122 / -0.0919 / -0.1618 | -0.1247 / -0.1031 / -0.1725 | 8,451 | -0.103 | 8,479 | -0.227 | -32.017% | 32.100% | -0.109 | 19 |
| L168_buf0.25_fade | +0.0489 / -0.1134 / +0.0051 | +0.0293 / -0.1245 / -0.0031 | 8,779 | -0.004 | 8,728 | -0.124 | -19.567% | 20.100% | -0.008 | 20 |
| L168_buf0.25_follow | -0.1406 / -0.0870 / -0.1396 | -0.1579 / -0.0990 / -0.1503 | 6,936 | -0.105 | 6,958 | -0.236 | -28.010% | 28.100% | -0.112 | 21 |

Source line = the row in both `~/Development/algo-scan/results/scan_brkall.csv` and `~/failed-edges/metrics/scan_1105_brkall/variants.csv`.

## Base config (L168, buffer 0.25, fade) in the common layout
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source scan, ATR units, fit / val / test (incl. XAUUSD) | 3,935 / 3,108 / 3,251 | not reported | +0.0489 / -0.1134 / +0.0051 ATR | not reported | not reported | `~/Development/algo-scan/results/scan_brkall.csv:20` |
| Our sim replayed on LEAN's bars | 8,779 | closed-trade -0.8% | -0.004 R | 34.4% | 3.3% | `variants/L168_buf0.25_fade_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 8,728 | -19.567% (closed-trade -19.6%) | -0.124 R | 34.5% | 20.100% (closed-trade 20.1%) | `variants/L168_buf0.25_fade_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 8,728 | -1.406% (closed-trade -1.4%) | -0.008 R | 34.5% | 3.800% (closed-trade 3.8%) | `variants/L168_buf0.25_fade_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## Verdict
- **LEAN agrees on the sign: all 20 configs lose in LEAN, and all 20 lose in our replay.**
- The size differs a lot. For the base config LEAN gives -0.124 R; ours gives -0.004 R, close to zero.
- The source scan agrees: all 20 configs are negative in validation (2016-2020). Only the slow fade configs were ever positive in the fit split.

## Why the numbers differ
1. **Stop fills (the whole gap).** Matched stopped trades lose -1.225 R in LEAN and -1.021 R in ours.
   65.5% of the base config's LEAN trades stop out (`variants/L168_buf0.25_fade_obs/trades.csv`), so the overshoot dominates. Stop-at-price LEAN lands on ours in every config (last column).
2. **Units and universe of the scan.** The scan reports ATR units and includes XAUUSD.
3. **Trade sets match 96-99%** on pair and entry hour. Earlier stop-outs in LEAN free a pair sooner, which shifts a few later entries.

## Cost and sweep extensions
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero | L168_buf0.25_fade_zero | -0.058 | +0.058 | -9.688% |
| observed | L168_buf0.25_fade_obs | -0.124 | -0.004 | -19.567% |
| 2x spread + 0.5 pip/side | L168_buf0.25_fade_x2 | -0.173 | -0.058 | -26.502% |
| zero | L12_buf0.0_fade_zero | -0.112 | +0.013 | -54.403% |
| observed | L12_buf0.0_fade_obs | -0.174 | -0.052 | -70.847% |
| 2x spread + 0.5 pip/side | L12_buf0.0_fade_x2 | -0.233 | -0.105 | -81.766% |

- At zero cost our replay is positive (+0.058 R) and LEAN negative (-0.058 R). Even the gross edge depends on the fill rule.
- LEAN-only exit and session sweeps on the base config all lose: wider bracket -4.864%, Asia only -3.098%, London only -9.895%, New York only -8.227%.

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
| L12_buf0.0_fade_obs | existing | obs | 35,400 | 35,451 | 96.3% | -0.174 | -0.052 | 33.1% | -70.847% | -4.888 | 71.000% | -1.229 / -1.025 |
| L12_buf0.0_follow_obs | existing | obs | 32,111 | 31,917 | 96.5% | -0.223 | -0.087 | 31.6% | -76.111% | -5.82 | 76.100% | -1.231 / -1.017 |
| L12_buf0.25_fade_obs | existing | obs | 30,472 | 30,549 | 98.3% | -0.179 | -0.054 | 33.0% | -66.439% | -4.982 | 66.500% | -1.233 / -1.024 |
| L12_buf0.25_follow_obs | existing | obs | 26,942 | 26,834 | 98.1% | -0.221 | -0.088 | 31.8% | -69.615% | -5.683 | 69.600% | -1.235 / -1.019 |
| L24_buf0.0_fade_obs | existing | obs | 28,310 | 28,414 | 97.5% | -0.162 | -0.040 | 33.4% | -60.076% | -4.478 | 60.200% | -1.227 / -1.024 |
| L24_buf0.0_follow_obs | existing | obs | 22,828 | 22,718 | 97.6% | -0.212 | -0.083 | 31.7% | -62.029% | -5.505 | 62.100% | -1.221 / -1.014 |
| L24_buf0.25_fade_obs | existing | obs | 22,919 | 23,036 | 99.1% | -0.165 | -0.039 | 33.4% | -53.072% | -4.539 | 53.300% | -1.230 / -1.024 |
| L24_buf0.25_follow_obs | existing | obs | 18,666 | 18,600 | 98.6% | -0.206 | -0.078 | 31.9% | -53.785% | -5.451 | 53.800% | -1.223 / -1.016 |
| L48_buf0.0_fade_obs | existing | obs | 20,978 | 21,083 | 98.3% | -0.161 | -0.041 | 33.5% | -49.192% | -4.347 | 49.500% | -1.228 / -1.025 |
| L48_buf0.0_follow_obs | existing | obs | 16,263 | 16,208 | 98.2% | -0.217 | -0.090 | 31.5% | -50.732% | -5.548 | 50.800% | -1.220 / -1.015 |
| L48_buf0.25_fade_obs | existing | obs | 16,693 | 16,767 | 99.2% | -0.163 | -0.042 | 33.4% | -42.057% | -4.502 | 42.300% | -1.226 / -1.024 |
| L48_buf0.25_follow_obs | existing | obs | 13,240 | 13,201 | 98.9% | -0.206 | -0.079 | 31.9% | -42.020% | -5.498 | 42.100% | -1.218 / -1.018 |
| L96_buf0.0_fade_obs | existing | obs | 14,678 | 14,774 | 98.5% | -0.149 | -0.031 | 33.7% | -35.546% | -4.342 | 35.800% | -1.224 / -1.021 |
| L96_buf0.0_follow_obs | existing | obs | 11,362 | 11,327 | 98.3% | -0.212 | -0.089 | 31.6% | -38.233% | -5.677 | 38.300% | -1.216 / -1.017 |
| L96_buf0.25_fade_obs | existing | obs | 11,693 | 11,756 | 99.4% | -0.142 | -0.021 | 33.9% | -28.296% | -4.533 | 28.600% | -1.221 / -1.020 |
| L96_buf0.25_follow_obs | existing | obs | 9,282 | 9,264 | 98.9% | -0.220 | -0.097 | 31.4% | -33.592% | -5.998 | 33.600% | -1.218 / -1.020 |
| L168_buf0.0_fade_obs | existing | obs | 10,947 | 11,011 | 98.5% | -0.128 | -0.013 | 34.4% | -24.522% | -4.41 | 25.000% | -1.223 / -1.023 |
| L168_buf0.0_follow_obs | existing | obs | 8,479 | 8,451 | 98.3% | -0.227 | -0.103 | 31.2% | -32.017% | -6.118 | 32.100% | -1.221 / -1.020 |
| L168_buf0.25_fade_obs | existing | obs | 8,728 | 8,779 | 99.3% | -0.124 | -0.004 | 34.5% | -19.567% | -4.683 | 20.100% | -1.225 / -1.021 |
| L168_buf0.25_follow_obs | existing | obs | 6,958 | 6,936 | 98.9% | -0.236 | -0.105 | 31.1% | -28.010% | -6.465 | 28.100% | -1.225 / -1.023 |
| L12_buf0.0_fade_obs_stopprice | extension | obs | 35,400 | 35,451 | 96.3% | -0.051 | -0.052 | 33.1% | -30.310% | -3.033 | 31.200% | -1.046 / -1.025 |
| L12_buf0.0_follow_obs_stopprice | extension | obs | 32,111 | 31,917 | 96.5% | -0.096 | -0.087 | 31.6% | -46.012% | -3.989 | 46.100% | -1.046 / -1.017 |
| L12_buf0.25_fade_obs_stopprice | extension | obs | 30,472 | 30,549 | 98.3% | -0.053 | -0.054 | 33.0% | -27.535% | -3.203 | 28.800% | -1.045 / -1.024 |
| L12_buf0.25_follow_obs_stopprice | extension | obs | 26,942 | 26,834 | 98.1% | -0.092 | -0.088 | 31.8% | -39.110% | -3.961 | 39.200% | -1.046 / -1.019 |
| L24_buf0.0_fade_obs_stopprice | extension | obs | 28,310 | 28,414 | 97.5% | -0.041 | -0.040 | 33.4% | -20.708% | -2.906 | 21.800% | -1.046 / -1.024 |
| L24_buf0.0_follow_obs_stopprice | extension | obs | 22,828 | 22,718 | 97.6% | -0.093 | -0.083 | 31.7% | -34.671% | -4.009 | 34.700% | -1.047 / -1.014 |
| L24_buf0.25_fade_obs_stopprice | extension | obs | 22,919 | 23,036 | 99.1% | -0.042 | -0.039 | 33.4% | -17.446% | -3.121 | 19.600% | -1.045 / -1.024 |
| L24_buf0.25_follow_obs_stopprice | extension | obs | 18,666 | 18,600 | 98.6% | -0.086 | -0.078 | 31.9% | -27.428% | -4.068 | 27.600% | -1.046 / -1.016 |
| L48_buf0.0_fade_obs_stopprice | extension | obs | 20,978 | 21,083 | 98.3% | -0.040 | -0.041 | 33.5% | -15.530% | -3.094 | 17.000% | -1.046 / -1.025 |
| L48_buf0.0_follow_obs_stopprice | extension | obs | 16,263 | 16,208 | 98.2% | -0.100 | -0.090 | 31.5% | -27.806% | -4.315 | 27.900% | -1.048 / -1.015 |
| L48_buf0.25_fade_obs_stopprice | extension | obs | 16,693 | 16,767 | 99.2% | -0.043 | -0.042 | 33.4% | -13.422% | -3.415 | 15.000% | -1.046 / -1.024 |
| L48_buf0.25_follow_obs_stopprice | extension | obs | 13,240 | 13,201 | 98.9% | -0.088 | -0.079 | 31.9% | -20.751% | -4.387 | 21.000% | -1.046 / -1.018 |
| L96_buf0.0_fade_obs_stopprice | extension | obs | 14,678 | 14,774 | 98.5% | -0.032 | -0.031 | 33.7% | -8.900% | -3.387 | 9.300% | -1.046 / -1.021 |
| L96_buf0.0_follow_obs_stopprice | extension | obs | 11,362 | 11,327 | 98.3% | -0.097 | -0.089 | 31.6% | -19.763% | -4.701 | 19.800% | -1.048 / -1.017 |
| L96_buf0.25_fade_obs_stopprice | extension | obs | 11,693 | 11,756 | 99.4% | -0.026 | -0.021 | 33.9% | -5.915% | -3.708 | 6.900% | -1.045 / -1.020 |
| L96_buf0.25_follow_obs_stopprice | extension | obs | 9,282 | 9,264 | 98.9% | -0.101 | -0.097 | 31.4% | -17.172% | -5.148 | 17.300% | -1.045 / -1.020 |
| L168_buf0.0_fade_obs_stopprice | extension | obs | 10,947 | 11,011 | 98.5% | -0.012 | -0.013 | 34.4% | -2.695% | -3.633 | 4.400% | -1.047 / -1.023 |
| L168_buf0.0_follow_obs_stopprice | extension | obs | 8,479 | 8,451 | 98.3% | -0.109 | -0.103 | 31.2% | -16.890% | -5.339 | 17.000% | -1.049 / -1.020 |
| L168_buf0.25_fade_obs_stopprice | extension | obs | 8,728 | 8,779 | 99.3% | -0.008 | -0.004 | 34.5% | -1.406% | -4.036 | 3.800% | -1.046 / -1.021 |
| L168_buf0.25_follow_obs_stopprice | extension | obs | 6,958 | 6,936 | 98.9% | -0.112 | -0.105 | 31.1% | -14.416% | -5.814 | 14.500% | -1.046 / -1.023 |
| L12_buf0.0_fade_zero | extension | zero | 35,048 | 35,061 | 98.5% | -0.112 | +0.013 | 33.8% | -54.403% | -3.845 | 54.900% | -1.192 / -0.998 |
| L12_buf0.0_fade_x2 | extension | x2 | 36,454 | 35,883 | 94.2% | -0.233 | -0.105 | 31.4% | -81.766% | -5.937 | 81.800% | -1.236 / -1.021 |
| L168_buf0.25_fade_tp1.5_sl1.5 | extension | obs | - | - | - | - | - | - | -20.030% | -6.477 | 20.200% | - |
| L168_buf0.25_fade_tp3.0_sl3.0 | extension | obs | - | - | - | - | - | - | -4.864% | -6.697 | 5.200% | - |
| L168_buf0.25_fade_tp6.0_sl3.0 | extension | obs | - | - | - | - | - | - | -5.369% | -5.04 | 6.900% | - |
| L168_buf0.25_fade_asia | extension | obs | - | - | - | - | - | - | -3.098% | -9.018 | 3.400% | - |
| L168_buf0.25_fade_london | extension | obs | - | - | - | - | - | - | -9.895% | -7.763 | 10.200% | - |
| L168_buf0.25_fade_ny | extension | obs | - | - | - | - | - | - | -8.227% | -5.841 | 8.500% | - |
| L168_buf0.25_fade_zero | extension | zero | 8,682 | 8,683 | 99.7% | -0.058 | +0.058 | 35.3% | -9.688% | -4.134 | 10.400% | -1.184 / -0.998 |
| L168_buf0.25_fade_x2 | extension | x2 | 8,860 | 8,867 | 99.0% | -0.173 | -0.058 | 33.1% | -26.502% | -5.094 | 26.900% | -1.231 / -1.023 |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.
