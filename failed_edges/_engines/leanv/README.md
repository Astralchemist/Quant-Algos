# LEAN-V (custom-made model): our own variant of LEAN

LEAN-V is a self-made Rust variant of the QuantConnect LEAN engine.
We built it to run every failed edge in this folder a third time, after our Python simulators and stock LEAN, so no verdict rests on one engine.
It is not published here; this page documents what it ran and how it compares with LEAN on the same machine and the same data.

## LEAN-V against LEAN

Both engines ran on the same server (6 vCPU, 12 GB) over the same Dukascopy H1 FX bars, 2007-2025.

| | LEAN (QuantConnect, built from commit `2d3a3d2`) | LEAN-V |
|---|---:|---:|
| Backtests run on these edges | 181 | **3,087** (49 strategies x 21 pairs x 3 cost levels) |
| Full robustness reports (deflated Sharpe, PSR, cost stress, verdict) | none built in | **1,008** (48 strategies x 21 pairs), 9,787 s in total |
| Wall-clock for all backtests | 14,425 s (4.0 h) | **about 470 s (7.8 min)** |
| Time per backtest | 79.7 s mean | **0.15 s mean** |
| Throughput | 18.3k data points/s (LEAN's own log line) | **about 761k bars/s** |
| Data pushed through | 263.8M data points | 357.6M bars |
| CPU used | LEAN default | 2 threads, run at `nice 10` |
| Test suite | n/a | 820 tests passing |

So for this workload LEAN-V is about **40x faster per bar** and about **500x faster per backtest**, while using only 2 of the server's 6 cores at low priority.

Read the comparison fairly:

- LEAN models a full portfolio with its own order and fill model, and many of its runs trade 5 to 19 pairs at once. LEAN-V ran one pair per backtest.
- LEAN counts quote and trade data points; LEAN-V counts H1 bars. The per-bar figure is the closer like-for-like number.
- In these runs LEAN-V traded the long side only, so it can confirm the sign of an edge, not its exact size.
- The two engines ran different strategy sets: LEAN re-ran 6 strategies in depth (181 variants), LEAN-V ran 49 strategies across all 21 pairs.

## What it found

All 1,008 robustness reports say FAIL: 48 strategies on 21 pairs.
No strategy passed the deflated Sharpe gate on any pair.
Where LEAN-V could express an edge, its sign agrees with our simulators and with LEAN in most cases; the exceptions are the hour-gated fades (FX-001, FX-002), which it cannot model faithfully.
An automated search over technical rules found no survivors on 4 pairs.

| Edge ID | LEAN-V strategy | Pairs | Trades | Net return (median, pairs > 0) | Sharpe | DSR med / max; PSR med | robustness check verdict | Agrees with our sim (sign)? | Agrees with LEAN (sign)? |
|---|---|---|---:|---|---:|---|---|---|---|
| FX-007 holdout | `fx007_wz168_e25_sl35` | 16 holdout | 6,787 | -12.54% (1/16) | -0.24 | 0.000 / 0.005; 0.153 | FAIL 16/16 | Yes: ours -0.046 R (`holdout_mp/mp_holdout.out`) | Yes: LEAN -0.093 R (`lean/mr-weekly/COMPARE.md`) |
| FX-007 seen | `fx007_wz168_e25_sl35` | GBPCAD, EURCAD, AUDCAD | 994 | +7.60% (2/3) | 0.12 | 0.003 / 0.310; 0.701 | FAIL 3/3 | Yes: ours +0.067 R (`CORRECTION_2026-11-06.md`) | Yes: LEAN +0.046 R |
| FX-007 V2 | `fx007_v2_atrgate` | 16 holdout | 5,712 | -4.33% (6/16) | -0.06 | 0.000 / 0.017; 0.400 | FAIL 16/16 | Yes: ours -0.029 R | Yes: LEAN -0.070 R |
| FX-012 | `fx012_trend_sma1000` / `fx012_thursday` | 5 seen | 358 / 454 | -0.06% (2/5) / +4.31% (3/5) | 0.00 / 0.14 | max 0.101 / 0.060 | FAIL 21/21 each | Yes: trend filter negative in validation; Thursday "strong but only 397 trades" (ENVIRONMENT.md, via edge note) | no LEAN run |
| FX-004 | 9 z-band configs + `fx004_bb20` | 5 seen | 2,871 to 15,848 each | -8.20% to +6.71%; 5 of 10 configs above 0 | -0.08 to 0.13 | max 0.175; all FAIL | FAIL 21/21 each | Mostly: ours had every config's fit t < 0. All 10 lose on the 16 holdout pairs (medians -17.07% to -56.62%) | no LEAN run |
| FX-003 | `fx003_brk168_fade` (follow and L24/L96 too) | 5 seen | 7,865 | -6.04% (1/5) | -0.08 | 0.000 / 0.038; 0.364 | FAIL 21/21 | Yes: ours -0.004 R; all 6 LEAN-V variants lose on 21 pairs | Yes: LEAN -0.124 R (`lean/donchian/COMPARE.md`) |
| FX-002 | `fx002_h7_L24_fade` | 5 seen | 1,594 | -4.33% (1/5) | -0.16 | 0.003 / 0.020; 0.241 | FAIL 21/21 | No: ours +0.057 R | No: LEAN +0.019 R (`lean/session-breakout/COMPARE.md`) |
| FX-001 | `fx001_0200_fade` | 5 seen | 4,051 | +1.19% (3/5); mean -0.27% | 0.04 | 0.001 / 0.270; 0.573 | FAIL 21/21 | Unclear: median +, mean -; ours +0.058 R | Unclear: LEAN -0.048 R (`lean/fade-0200/COMPARE.md`) |
| FX-008 | `fx008_rsi50_stoch_cross` | 5 seen | 3,804 | -7.32% (0/5) | -0.34 | 0.000 / 0.000; 0.095 | FAIL 21/21 | Yes: ours -0.33 R (V2_REVIEW.md, via edge note) | no LEAN run |
| FX-008 dip | `fx008_rsi14_dip` | 21 | 25,621 | -28.53% (3/21) | -0.47 | 0.000 / 0.077; 0.021 | FAIL 21/21 | Yes (same note) | no LEAN run |
| FX-006 | `fx006_dmom120` / `ema120_480` / `dbrk20` | 5 seen | 693 / 729 / 569 | +1.12% (3/5) / -10.31% (1/5) / -11.16% (1/5) | 0.03 / -0.09 / -0.10 | max 0.048 / 0.029 / 0.025 | FAIL 21/21 each | Mostly: ours dmom best fit t 2.08 fell to -1.22 / -1.40 in validation / test | no LEAN run |
| FX-005 | `fx005_dow_{mon..fri}_long` | 5 seen | about 4,520 each | -11.06% to -5.85%; 0 to 2 of 5 above 0 | -0.18 to -0.05 | max 0.055 | FAIL 21/21 each | Yes: ours had 0 configs passing the fit gate | no LEAN run |
| FX-030 | `fx030_tsmom21d` | 21 | 23,668 | -30.13% (2/21) | -0.24 | 0.000 / 0.010; 0.145 | FAIL 21/21 | Yes: ours FX -0.33%/yr (`protocol_2026-11-08/trend.out`, via edge note) | no LEAN run |
| FX-037 | `fx037_tue_1000_long` | 21 | 20,277 | -18.58% (0/21); EURCAD -0.60% net, +8.13% at zero cost | -0.95 | 0.000 / 0.011; 0.000 | FAIL 21/21 | Gross yes on EURCAD (ours: check t +3.68); net no. Ours found 0 survivors | no LEAN run |
| FX-045 | `fx045_dbreak_2r` | 21 | 50,460 | -50.55% (2/21) | -0.58 | 0.000 / 0.004; 0.006 | FAIL 21/21 | Yes: ours D 2R -0.045 / -0.065 R | Yes: LEAN -0.113 R (`lean/continuation/COMPARE.md`) |
| none | 5 templates | 21 | 17,882 to 177,646 each | -13.92% to -75.51% | -1.58 to -0.16 | max 0.116 | FAIL 21/21 each | n/a | n/a |

The one near-miss is FX-007 on EURCAD, a discovery pair: +29.57% at base cost and +26.98% at 2x cost, but a deflated Sharpe of 0.310 against the 0.95 gate.
On the 16 fresh pairs the same rule loses on 15 of 16.
