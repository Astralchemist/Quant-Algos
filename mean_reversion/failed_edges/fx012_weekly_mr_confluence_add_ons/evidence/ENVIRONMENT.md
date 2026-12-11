# Environment study: where the edge lives

> **CORRECTED 2026-11-06:** the R and return figures in this file are overstated about 3.5x (ATR units treated as R) and use an inverted swap sign. True numbers: `CORRECTION_2026-11-06.md`. Weekly MR is +0.067 R/trade, ~0.85 R/month, ~2%/yr at 0.2% risk, max DD 31 R.


## Core principle

The edge is not “support and resistance” and not “oversold.” It is:

> **Fade an overextended weekly move only when the pair is in a high-volatility
> regime and the extreme is not a blow-off.**

Mechanically:

- weekly z ≥ 2.5 / ≤ -2.5 (the overextension)
- **ATR14 / price ≥ 0.12%** (the high-volatility regime)
- **|z| ≤ 3.2** (exclude the blow-off tail)
- 3.5 ATR stop, exit at |z| ≤ 0.1 or 36 bars
- GBPCAD / EURCAD / AUDCAD

ATR/price and z are known at the entry bar, so there is no look-ahead.

## Why this is the core

Low-volatility drifts are where the strategy bleeds: the weekly move is small
relative to spread, and the market keeps drifting. High volatility does three
things at once: the move is large relative to cost, the reversal is faster, and
the stop is a smaller fraction of the move.

Blow-off extremes (|z| > 3.2) are where trends, not reversals, live. Excluding
them removes the worst tail.

## Confluences tested

~170 conditions across:

- volatility level and expansion
- z magnitude
- prior 5/20-bar move
- distance from EMA200 and EMA slope
- distance to fresh D1 S/R, number of levels
- 20-bar range
- cost/ATR
- candle body, wicks, pin bar, inside/outside bar
- consecutive closes, gap, close position in range
- day of week, hour, side

Most did not survive after the core. The ones that did:

| Add-on | Effect |
|---|---|
| **ATR/price ≥0.12%** | core; DD halves, Sharpe 0.96→1.27 |
| **|z| ≤3.2** | marginal: Sharpe 1.27→1.29, DD 8.9→7.8 |
| cost/ATR ≤0.13 | redundant with high ATR |
| body ≥0.70 | mean up, Sharpe down (0.92); use for lower DD |
| long-only | Sharpe 1.13; both sides better |
| Thursday | strong but only 397 trades |
| fresh S/R confluence | higher mean, lower Sharpe |
| trend filters | negative validation |

## Core result, 20 years, 0.2% risk at the stop

| | Base | Core | Core + z cap |
|---|---:|---:|---:|
| Trades | 2,534 | 1,606 | 1,194 |
| Mean R | +0.315 | +0.501 | +0.594 |
| Sharpe | 0.96 | 1.27 | **1.29** |
| Max DD | 17.6% | 8.9% | **7.8%** |
| CAGR | 2.4% | 2.4% | 2.1% |
| Positive years | 17/20 | 20/20 | 19/20 |

At 0.2% risk the return is small; at **0.7% risk** the core is 8.3% CAGR and
8.9% DD. The gain is efficiency, not raw return.

## Harsh tests

| Test | Result |
|---|---|
| 2x costs + 0.5 pip slip + 1 bar delay | +4.66% CAGR, 16.5% DD, Sharpe 0.72 |
| 3x costs + 0.8 pip slip + 2 bar delay | +1.19% CAGR, 22.6% DD, Sharpe 0.22 |
| 14 extra pairs, 2026 | +66.7R over 285 trades, 55% win |
| 2026 full | +28.3R over 22 trades |
| 2025 | -3.7R |
| Positive years | 19/20 |

The 2026 H2 was nearly dormant: high volatility disappeared, so it sat out.
That is the honest cost of the filter — long quiet periods.

## FTMO windows at true stop risk

Core, 30/90 days, 10% target / 10% DD:

| Risk | 30d pass/fail | 90d pass/fail |
|---:|---:|---:|
| 2% | 8.5% / 5.8% | 37.4% / 13.3% |
| 3% | 18.4% / 15.9% | 49.4% / 29.7% |
| 4% | 29.0% / 21.1% | 52.5% / 35.8% |

One month is still a coin flip. The core is better for 90 days.

## Verdict

The high-volatility regime is the only add-on that materially improves the edge.
It roughly halves drawdown and raises Sharpe by a third. It also reduces trade
frequency, which makes one-month prop attempts harder, not easier.

Use the core + z cap for capital preservation and 90-day attempts. Do not stack
candle patterns or S/R on top; they lower Sharpe.

## Files

- `code/env_scan.py` — feature build and bucket scan
- `results/env_scan.csv` — every bucket
- `results/pattern_trades.csv` — candle-pattern variants
