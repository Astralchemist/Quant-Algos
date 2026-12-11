# PRE-REGISTRATION: (H1) FX carry from interest-rate data, (H2) slow trend on indices and commodities

Frozen 2026-11-08 before any return was computed for either hypothesis. Script: `fxcarry_indextrend.py`
(sha256 in `fxcarry_indextrend.sha256`). One run. Two hypotheses, so each is judged at a Bonferroni t bar of 2.24
(one-sided 2.5%).

## Data (all local, with hashes)
- **FRED CSVs** in `~/Development/algo-scan/data_fred/` (`fred.sha256`, `DOWNLOADED_AT.txt`).
  - 3-month interbank rates (monthly, % per year): USD, EUR (Germany series), GBP, JPY, AUD, CHF, NZD, CAD.
  - Daily closes: NASDAQCOM, NIKKEI225, SP500 and DJIA (FRED keeps only 2016-11 onward for these two),
    DCOILBRENTEU, DCOILWTICO, DHHNGSP.
- **FX prices:** the same 19 Dukascopy H1 series and daily construction as `trend.py` (server-day close).

## Seen status
- Only the row counts and first/last dates of the FRED files were looked at. No rate or price level was compared with anything.
- The FX prices were used in earlier tests, but never with a carry signal.

## Alignment rule (explicit)
- **Rates:** FRED's monthly value for month m is an average over month m, published after it ends. To be strictly
  as-of, the value of month m-2 is used for every trading day in month m.
- **Signals** are taken at the last daily close of each ISO week. Positions are held from the NEXT daily close
  (one-day lag), as in `trend.py`.
- **FRED daily closes** are each market's own local close. Statistics use weekly returns, as in `trend.py`.

## H1: FX carry (19 pairs, 2008-01 .. 2025-12)
- For pair BASE/QUOTE: diff = rate(BASE) - rate(QUOTE), in % per year, as of the rule above.
- Signal s = sign(diff), with |diff| < 0.25 treated as 0.
- Weight w = s x 0.10 / sigma60 (annualised x sqrt(252)), capped at |w| <= 4. Same sizing as `trend.py`.
- Daily return = w x (price return + diff / 100 / 252).
  - The accrual is the interest-rate differential: covered interest parity applied to data. It is not a broker
    swap, which adds a markup that is a PRIOR and is not modelled.
- Cost = |dw| x observed spread / price (as in `trend.py`).
- Portfolio = equal-weight mean over the live pairs.
- **Reported, not judged:** the price-only part (without accrual) and the accrual-only part.

## H2: index and commodity trend (2008-01 .. 2026-11)
- Rule identical to `trend.py`: s = mean(sign(21/63/252-day log return)), w = s x 0.10 / sigma60 (x sqrt(252)),
  capped at 4, weekly signal, one-day lag.
- Classes:
  - INDEX: NASDAQCOM, NIKKEI225, SP500, DJIA (the last two from their first full year of data plus warm-up).
  - COMMODITY: DCOILBRENTEU, DCOILWTICO, DHHNGSP.
  - Portfolio = mean of the two class means.
- **Costs are a PRIOR** (there is no spread data for these): 0.02% per side for indices and 0.05% per side for
  commodities, charged on |dw|. 0 cost is also reported.
- Price indices exclude dividends, and the financing of a CFD or futures position is not modelled. Both are known
  gaps, stated now.
- Commodity series can contain non-positive prices (WTI 2020-04-20 was negative). Such days are dropped from the
  log-return signal; returns across them are taken from the next valid close.

## Nulls (both, 200 draws, seed 20261108)
- Timing null: each instrument's weekly signal series is circularly shifted by a random 26..(n-26) weeks.

## PASS (each hypothesis separately, its stated costs)
1. Weekly mean > 0 and Newey-West t (lag 4) > 2.24.
2. Annualised mean > the 95th percentile of the timing null.
3. Positive in both halves: before 2017-01-01 and from 2017-01-01.

Reported: per class/instrument, by year, maximum drawdown, and whether the result is >= 5%/yr.
