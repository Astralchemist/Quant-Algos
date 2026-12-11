# Weekly ATR-z mean reversion: LEAN vs our simulator

**Rule:** fade a 168-hour ATR z-score beyond 2.5. Exit when z crosses back past 0.1, at a 3.5 ATR stop, or after 36 hours. V2 adds an ATR% floor of 0.0012 and a z cap of 3.2.
**LEAN runs:** 2007-2025, 0.2% risk per trade, Dukascopy observed spread for the 16 holdout pairs.
**Algorithm:** `mr-weekly/MrWeekly.cs` + `common/FeBase.cs`. Variants: `mr-weekly/variants/`, summary `mr-weekly/variants.csv`.

## V1, 16 holdout pairs, 2007-2025 (the pre-registered test)
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source, pre-registered run (IC spread table + 0.15 pip slippage) | 15,169 | about -9.2%/yr, simple, at 0.2% risk | -0.046 R | 46% | 186.7% (simple, at 0.2% risk) | `~/Development/algo-scan/holdout_mp/mp_holdout.out:3,6` |
| Source, descriptive run with Dukascopy raw spread (+0.15 pip slippage) | 15,233 | not reported | -0.067 R | not reported | not reported | `mp_holdout.out:77` |
| Our sim replayed on LEAN's bars | 15,210 | closed-trade -85.1% | -0.062 R | 44.9% | 85.6% | `variants/v1_h16_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 15,299 | -94.649% (closed-trade -94.4%) | -0.093 R | 44.8% | 94.700% (closed-trade 94.4%) | `variants/v1_h16_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 15,299 | -86.308% (closed-trade -85.8%) | -0.063 R | 44.8% | 86.700% (closed-trade 86.3%) | `variants/v1_h16_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

LEAN Sharpe -1.655, PSR 0% (`variants/v1_h16_obs/STATISTICS.txt`).

## V2, 16 holdout pairs, 2007-2025
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source, pre-registered run | 12,415 | about -4.8%/yr, simple, at 0.2% risk | -0.029 R | 47% | 122.4% (simple) | `mp_holdout.out:38,41` |
| Source, Dukascopy raw spread | 12,459 | not reported | -0.049 R | not reported | not reported | `mp_holdout.out:78` |
| Our sim replayed on LEAN's bars | 12,445 | closed-trade -68.1% | -0.045 R | 46.4% | 73.2% | `variants/v2_h16_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 12,513 | -83.594% (closed-trade -83.1%) | -0.070 R | 46.3% | 84.900% (closed-trade 84.5%) | `variants/v2_h16_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 12,513 | -69.520% (closed-trade -68.7%) | -0.046 R | 46.3% | 73.700% (closed-trade 73.2%) | `variants/v2_h16_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

## V1, 3 seen candidate pairs (GBPCAD, EURCAD, AUDCAD)
| Engine / source | Trades | Net return | Mean per trade | Win rate | Max drawdown | Where the number comes from |
|---|---:|---|---:|---:|---|---|
| Source, corrected candidate (2011-2026, IC 2026 spread, includes 2026 bars) | not reported | about 2.0%/yr at 0.2% risk | +0.067 R | 51% | 31 R = 6.2% at 0.2% risk (mark-to-market) | `~/Development/algo-scan/CORRECTION_2026-11-06.md:25,26,28,30` |
| Source, final_eval (2006-2026, daily closed P&L) | not reported | 1.8%/yr at 0.2% risk | +0.072 R | not reported | not reported | `CORRECTION_2026-11-06.md:36` |
| Our sim replayed on LEAN's bars | 2,409 | closed-trade +41.2% | +0.073 R | 50.9% | 5.8% | `variants/v1_s3_obs/ours.csv`, `compare.json` |
| LEAN, default fills | 2,405 | 24.187% (closed-trade +24.3%) | +0.046 R | 50.9% | 8.500% (closed-trade 8.4%) | `variants/v1_s3_obs/STATISTICS.txt`, `trades.csv`, `compare.json` |
| LEAN, stop-at-price fills | 2,405 | 41.847% (closed-trade +42.0%) | +0.074 R | 50.9% | 5.700% (closed-trade 5.8%) | `variants/v1_s3_obs_stopprice/STATISTICS.txt`, `trades.csv`, `compare.json` |

The LEAN 3-pair run is 2007-2025. The source figure includes 2026 bars, which are sealed here. EURCAD and AUDCAD data start in 2011 (`~/Development/algo-scan/REPORT.md:41`).

## Verdict
- **16 holdout pairs: LEAN agrees on the sign.** Every engine and cost line gives a loss per trade, for V1 and V2.
- LEAN loses more: V1 -0.093 R against -0.062 R for our replay at the same cost.
- **3 seen pairs: LEAN agrees on the sign but shrinks the edge.** LEAN gives +0.046 R; our replay gives +0.073 R; the source reported +0.067 R.
- With stop-at-price fills LEAN lands on our replay (+0.074 vs +0.073 R). The rule port is therefore faithful.
- Both engines still say no edge on the 16 pairs the rule never saw.

## Why the numbers differ
1. **Stop fills (largest).** Matched stopped trades lose -1.118 R in LEAN and -1.026 R in ours (V1, 16 pairs).
   LEAN fills a triggered stop at the hour's close when the close is beyond the stop.
| Variant | LEAN default mean R | LEAN stop-at-price mean R | ours mean R | matched stops R, LEAN default / ours |
|---|---:|---:|---:|---|
| v1_h16_obs | -0.093 | -0.063 | -0.062 | -1.118 / -1.026 |
| v2_h16_obs | -0.070 | -0.046 | -0.045 | -1.105 / -1.021 |
| v1_s3_obs | +0.046 | +0.074 | +0.073 | -1.120 / -1.027 |
| v2_s3_obs | +0.095 | +0.114 | +0.109 | -1.103 / -1.024 |

2. **Cost line of the source.** The pre-registered run charged the IC spread table plus 0.15 pip slippage. Our replay charges the Dukascopy observed spread with no slippage.
   The source's own Dukascopy line (-0.067 R V1) is the closest like-for-like figure, and it includes slippage.
3. **Exit rule wording.** The pre-registration says "exit when |z| <= 0.1". The code exits when z crosses +0.1 or -0.1 (`scan.py:199`). The code rule is ported.
4. **Trade counts.** LEAN has 15,299 trades and ours 15,210; 97.6% of LEAN's trades match ours on pair and entry hour.
   Earlier stop-outs free a pair sooner, so later signals differ slightly.
5. **Period.** The source candidate figure covers 2011-2026 and includes 2026. LEAN stops at 2025-12-31.

## Cost sensitivity (V1, 16 pairs)
| Cost level | Variant | LEAN mean R | ours mean R | LEAN Net Profit |
|---|---|---:|---:|---:|
| zero (mid fills, no commission, no swap) | v1_h16_zero | -0.025 | +0.004 | -56.078% |
| observed | v1_h16_obs | -0.093 | -0.062 | -94.649% |
| 2x spread + 0.5 pip/side | v1_h16_x2 | -0.146 | -0.109 | -99.039% |

Even at zero cost LEAN shows a loss, because the stop-fill penalty does not depend on cost.
The source stress line was -0.103 R for V1 (`mp_holdout.out:35`).

## Sweeps (3 seen pairs, LEAN-side extensions)
- The lookback x entry-z x hold grid (17 cells) is positive in every cell for our replay.
- In LEAN the same 17 cells range from -0.019 to +0.049 R. 3 of 17 are negative.
- `s3_follow` and `h16_follow` (trade with the move) lose heavily: Net Profit -50.215% and -91.351%.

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
| v1_h16_obs | existing | obs | 15,299 | 15,210 | 97.6% | -0.093 | -0.062 | 44.8% | -94.649% | -1.655 | 94.700% | -1.118 / -1.026 |
| v2_h16_obs | existing | obs | 12,513 | 12,445 | 98.4% | -0.070 | -0.045 | 46.3% | -83.594% | -1.366 | 84.900% | -1.105 / -1.021 |
| v1_s3_obs | existing | obs | 2,405 | 2,409 | 98.3% | +0.046 | +0.073 | 50.9% | 24.187% | -0.728 | 8.500% | -1.120 / -1.027 |
| v2_s3_obs | existing | obs | 1,855 | 1,859 | 99.5% | +0.095 | +0.109 | 53.6% | 41.750% | -0.644 | 2.900% | -1.103 / -1.024 |
| v1_h16_obs_stopprice | extension | obs | 15,299 | 15,210 | 97.6% | -0.063 | -0.062 | 44.8% | -86.308% | -1.3 | 86.700% | -1.032 / -1.026 |
| v2_h16_obs_stopprice | extension | obs | 12,513 | 12,445 | 98.4% | -0.046 | -0.045 | 46.3% | -69.520% | -1.077 | 73.700% | -1.028 / -1.021 |
| v1_s3_obs_stopprice | extension | obs | 2,405 | 2,409 | 98.3% | +0.074 | +0.073 | 50.9% | 41.847% | -0.525 | 5.700% | -1.033 / -1.027 |
| v2_s3_obs_stopprice | extension | obs | 1,855 | 1,859 | 99.5% | +0.114 | +0.109 | 53.6% | 51.876% | -0.513 | 2.900% | -1.029 / -1.024 |
| v1_h16_zero | extension | zero | 15,061 | 15,071 | 99.5% | -0.025 | +0.004 | 48.0% | -56.078% | -0.703 | 65.300% | -1.093 / -1.003 |
| v1_h16_x2 | extension | x2 | 15,652 | 15,392 | 94.5% | -0.146 | -0.109 | 42.1% | -99.039% | -2.24 | 99.000% | -1.122 / -1.024 |
| s3_L120_z2.0_h36 | extension | obs | 4,993 | 4,990 | 98.0% | -0.005 | +0.025 | 49.1% | -5.685% | -0.808 | 17.800% | -1.111 / -1.013 |
| s3_L120_z2.0_h72 | extension | obs | 4,728 | 4,727 | 97.2% | -0.008 | +0.030 | 48.0% | -8.935% | -0.777 | 20.100% | -1.109 / -1.016 |
| s3_L120_z2.5_h36 | extension | obs | 2,982 | 2,985 | 98.9% | +0.022 | +0.047 | 50.3% | 13.693% | -0.809 | 8.900% | -1.107 / -1.017 |
| s3_L120_z2.5_h72 | extension | obs | 2,940 | 2,945 | 98.9% | +0.018 | +0.053 | 48.7% | 10.071% | -0.747 | 9.900% | -1.110 / -1.020 |
| s3_L120_z3.0_h36 | extension | obs | 1,615 | 1,614 | 99.3% | +0.027 | +0.054 | 50.8% | 9.019% | -1.259 | 7.900% | -1.106 / -1.015 |
| s3_L120_z3.0_h72 | extension | obs | 1,613 | 1,612 | 99.3% | +0.016 | +0.049 | 47.9% | 4.843% | -1.154 | 10.900% | -1.102 / -1.024 |
| s3_L168_z2.0_h36 | extension | obs | 4,179 | 4,178 | 97.8% | +0.007 | +0.035 | 48.4% | 4.544% | -0.749 | 11.400% | -1.112 / -1.015 |
| s3_L168_z2.0_h72 | extension | obs | 3,838 | 3,847 | 97.2% | +0.007 | +0.045 | 45.8% | 4.250% | -0.66 | 13.000% | -1.114 / -1.020 |
| s3_L168_z2.5_h72 | extension | obs | 2,332 | 2,337 | 98.3% | +0.029 | +0.064 | 46.4% | 13.457% | -0.755 | 8.000% | -1.119 / -1.031 |
| s3_L168_z3.0_h36 | extension | obs | 1,205 | 1,205 | 99.5% | +0.049 | +0.075 | 52.0% | 12.317% | -1.387 | 8.900% | -1.112 / -1.016 |
| s3_L168_z3.0_h72 | extension | obs | 1,200 | 1,200 | 99.5% | +0.031 | +0.071 | 46.9% | 7.335% | -1.238 | 10.500% | -1.110 / -1.020 |
| s3_L240_z2.0_h36 | extension | obs | 3,576 | 3,575 | 96.7% | +0.006 | +0.038 | 47.9% | 3.430% | -0.787 | 8.600% | -1.120 / -1.017 |
| s3_L240_z2.0_h72 | extension | obs | 3,115 | 3,125 | 96.3% | +0.008 | +0.049 | 44.3% | 3.623% | -0.702 | 12.900% | -1.118 / -1.025 |
| s3_L240_z2.5_h36 | extension | obs | 1,912 | 1,914 | 98.4% | +0.025 | +0.047 | 49.6% | 9.691% | -1.068 | 8.200% | -1.102 / -1.028 |
| s3_L240_z2.5_h72 | extension | obs | 1,824 | 1,826 | 98.1% | +0.033 | +0.059 | 44.6% | 11.883% | -0.858 | 7.100% | -1.103 / -1.033 |
| s3_L240_z3.0_h36 | extension | obs | 929 | 928 | 99.4% | +0.012 | +0.043 | 49.6% | 2.079% | -1.841 | 8.900% | -1.111 / -1.020 |
| s3_L240_z3.0_h72 | extension | obs | 913 | 912 | 99.3% | -0.019 | +0.017 | 42.6% | -3.701% | -1.673 | 11.600% | -1.106 / -1.024 |
| s3_stop2.5 | extension | obs | 2,819 | 2,826 | 97.5% | +0.018 | +0.074 | 45.1% | 9.559% | -0.657 | 16.000% | -1.154 / -1.025 |
| s3_stop5.0 | extension | obs | 2,113 | 2,110 | 99.2% | +0.048 | +0.060 | 53.3% | 21.943% | -1.104 | 4.700% | -1.093 / -1.017 |
| s3_exitz0.0 | extension | obs | 2,407 | 2,411 | 98.3% | +0.046 | +0.072 | 51.1% | 24.006% | -0.734 | 8.100% | -1.120 / -1.027 |
| s3_exitz0.5 | extension | obs | 2,402 | 2,406 | 98.3% | +0.044 | +0.071 | 50.6% | 22.929% | -0.73 | 7.700% | -1.120 / -1.027 |
| s3_follow | extension | obs | - | - | - | - | - | - | -50.215% | -2.464 | 50.500% | - |
| h16_follow | extension | obs | - | - | - | - | - | - | -91.351% | -1.6 | 91.700% | - |

LEAN-only rows have no trade-level R in `variants.csv`; their Net Profit, Sharpe and Drawdown come from `variants/<id>/STATISTICS.txt`.

`variants.csv` lists `v1_h16_zero` and `v1_h16_x2` twice with identical values; the table above shows each once.
