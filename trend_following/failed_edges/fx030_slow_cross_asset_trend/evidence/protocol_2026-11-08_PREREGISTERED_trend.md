# PRE-REGISTRATION: slow trend-following across FX, gold and crypto (time-series momentum)

Frozen 2026-11-08, before any trend signal or return was computed on these data. Script: `trend.py`
(sha256 in `trend.sha256`). One run. No parameter is chosen on the data: every value below is fixed here.

## Seen status
- No daily trend rule has been evaluated on any of these series.
- The FX H1 bars 2007-25 were used by the short-term sweeps; that is a different hypothesis on the same prices.
- Crypto and gold have not been used in any test.

## Question
Is there a tradable slow-trend edge across asset classes? This is a different kind of edge, not new parameters.

## Data (local files only)
| Class | Instruments | Source | Period |
|---|---|---|---|
| FX | 19 pairs | Dukascopy H1 (`holdout_mp/h1_*.npz`, `data/h1_*.npz`), mid close | 2008-01 .. 2025-12 |
| Gold | XAUUSD | `data/h1_XAUUSD.npz` | 2008-01 .. 2026-11 |
| Crypto | 11 Binance USDT perpetuals | M1 (`~/market-data/data/crypto/perp`) + funding | each from its first full month .. 2026-10 |

## Alignment rule (explicit)
- **Daily bars:** FX and gold take the last H1 close of each server day (New York + 7 h, so the day ends at 17:00 New York).
  Crypto takes the last M1 close of each UTC day.
- **Signals** are computed at the close of the last trading day of each ISO week.
- **Positions** are held from the NEXT daily close to the following rebalance. There is a one-day execution lag,
  so no same-bar fills.
- **Non-synchronous closes:** FX and gold close ~21:00-22:00 UTC, crypto closes 00:00 UTC. Portfolio statistics use
  WEEKLY returns, so the 2-3 h offset is < 2% of the holding window.

## Signal and sizing (fixed)
- s = mean of sign(log return over the past 21, 63, 252 trading days), so s is in {-1, -1/3, 1/3, 1}.
- Weight w = s x 0.10 / sigma, where sigma = annualised std of the past 60 daily log returns (x sqrt(252) for FX/gold,
  x sqrt(365) for crypto). The weight is capped at |w| <= 4.
- Asset return = w x the next period's simple return.
- Class return = mean over the assets live that week. Portfolio = mean of the class returns (equal weight per class).

## Costs
- **FX:** |dw| x observed half-spread x 2 per rebalance. The spread is the median Dukascopy bid/ask spread of that pair
  (`duka_spread`), or the measured spread in `data/` for the 3 CAD pairs.
- **Gold:** the same, using the measured spread in `data/h1_XAUUSD.npz`.
- **Crypto:** funding is DATA. A long pays funding_rate x w per funding interval and a short receives it.
  Trading fees have no data source here, so the result is reported twice: 0 fee, and 0.05% per side
  (a PRIOR, labelled as such).
- **FX swap / carry:** no data source, so it is OMITTED and reported as a known gap. It matters for multi-week holds.

## Null controls (200 draws, seed 20261108)
- **Timing null:** each asset's weekly signal series is circularly shifted by a random 26..(n-26) weeks. This keeps the
  position mix and turnover but breaks the timing.
- **Sign flip:** the result with s -> -s is reported.

## PASS (portfolio, data costs, crypto at 0.05% fee: the stricter case)
1. Weekly portfolio return: mean > 0 and Newey-West t (lag 4 weeks) > 2.0.
2. Annualised return > the 95th percentile of the timing null.
3. Positive in both halves: weeks <= 2016-12-31 and weeks >= 2017-01-01.

**Reported, not judged:** per class; per year; annual return % at this sizing; max drawdown; whether it is >= 5%/yr;
and results without crypto fees.
