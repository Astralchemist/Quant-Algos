# PRE-REGISTRATION: Kalshi daily-high buckets vs a calibrated weather forecast

Frozen 2026-11-08, BEFORE any Kalshi price was compared with any forecast. Scoring script: `compare.py`
(sha256 in `prereg.sha256`). Run once. If it fails, the rule is dropped, not tuned.

## Question
Does a simple, calibrated public forecast price Kalshi's temperature buckets better than the market, by enough to
trade profitably after taker fees?

## Data
- Kalshi: 8 series (NY, MIA, LAX, CHI, ATL, DAL, BOS, AUS), settled events 2025-09-01 .. 2026-11-07, hourly
  yes_bid / yes_ask candles (`collect.py`). Outcome = the bucket Kalshi settled YES.
- Forecast: Open-Meteo previous-runs API, default model (best_match), hourly 2 m temperature at the settlement
  station, local STANDARD time (as the NWS CLI day). `previous_day1` = runs issued the day before, `previous_day2`
  = two days before. Forecast high = max of the 24 hourly values of the event date.
- Calibration actuals: NWS CLI daily highs (IEM archive) for the same stations.

## Decision times (only information available at that time)
- **T2:** D-1 at 12:00 LST, forecast = previous_day2 high.
- **T1:** D at 08:00 LST, forecast = previous_day1 high.
- Market price = the hourly candle that ends at the decision time: yes_bid.close, yes_ask.close.

## Model
Residual = CLI high - forecast high. For each event, per city and lead, fit mean m and sd s on the residuals of the
365 days ending 3 days before D (strictly earlier data only; at least 60 days, else skip). s floored at 1.0 F.
High ~ Normal(forecast + m, s), rounded to whole degrees F. Bucket probabilities: "between" a..b = P(a <= X <= b),
"greater" f = P(X > f), "less" c = P(X < c).

## Trading rule (one contract per signal)
- Taker fee per contract = 0.07 x p x (1 - p) (Kalshi general schedule).
- BUY YES on a bucket if p_model - ask - fee(ask) >= 0.05, ask in [0.03, 0.97].
- BUY NO if (1 - p_model) - (1 - bid) - fee(1 - bid) >= 0.05, bid in [0.03, 0.97] (NO ask = 1 - YES bid).
- Held to settlement. P&L per contract = payout - price - fee.

## Periods
DISCOVERY = events 2025-09-01 .. 2026-03-31. HOLDOUT = events 2026-04-01 .. 2026-11-07. Both scored in the same single run.

## Null (does the forecast's day-specific information matter?)
The same rule with each event's forecast high replaced by the forecast high of a random other date from the same city
within ±30 days (keeps the season and climatology, removes the day's information). 200 draws, seed 20261108.

## PASS (all must hold)
1. HOLDOUT: mean P&L per contract > 0, with the lower bound of the 95% cluster bootstrap (by event, 10,000 resamples) > 0, n >= 300.
2. DISCOVERY: mean P&L per contract > 0.
3. HOLDOUT mean P&L > the null's 95th percentile.
Reported, not judged: log loss of model vs market (normalized mid), by lead T1/T2, by city, by price bucket, and
P&L with fees rounded up to the cent per 1-contract order.

## Known limits (stated before the data)
- Hourly candle closes, not the live book at the decision second; no depth (assume 1 contract fills).
- A single deterministic model, not an ensemble. The market sees newer runs, NWS forecasts and live observations.
- Kalshi's settlement source changed to The Weather Company for recent events (CLI before); calibration uses CLI.
