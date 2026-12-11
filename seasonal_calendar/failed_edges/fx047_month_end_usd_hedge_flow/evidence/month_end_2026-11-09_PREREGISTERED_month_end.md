# PRE-REGISTRATION: month-end equity-hedge rebalancing flow in USD (2026-11-09)

Frozen before any month-end FX window return was computed. Hashes: `prereg.sha256`.
Status of the real test: **NOT RUN.** This file covers (1) the frozen test, and (2) a power check that must
pass before the test may be run (section 7).

## 1. Hypothesis and mechanism (PRIOR, not from data)
- **Mechanism (prior, from public market commentary, not from any file here):** non-US investors who own US
  equities and hedge the currency on a fixed ratio must sell more USD forward when US equities have risen over
  the month (the hedge is now too small), and buy USD back when US equities have fallen. Many of these hedges
  roll or rebalance around the WM/Reuters 16:00 London fix on the last business day of the month.
- **Counterparty:** hedgers on mandate, trading for the benchmark rather than price, at a known time.
- **Prediction:** on the last London business day of a month, the USD weakens from 10:00 to 16:00 London after
  US equities rose month-to-date, and strengthens after they fell.
- This is the **first of at most three** mechanism-first tests (kill rule: three fail, alpha research stops).
  The α budget is split across those three tests.

## 2. Data (all already on disk; hashes in `prereg.sha256`)
- FX: Dukascopy H1 mid bars with an observed spread, `../holdout_mp/h1_{EURUSD,GBPUSD,AUDUSD,NZDUSD,USDJPY,USDCHF}.npz`,
  2007-01 .. 2025-12. Bar time is "server time" = America/New_York local + 7 h (`mp_eval.py` line 63;
  weekly opens checked at Monday 00:00 server on 2026-11-09).
- Equity signal: S&P 500 daily closes, `../data/idx_SPX.csv` (Yahoo daily, 2006-01-03 .. 2026-11-05).
  Cross-checked against FRED `../data_fred/SP500.csv` on the 2016-2026 overlap (`power.out`, section D).
- No other equity series is used in the primary test. Relative equity performance (US vs the foreign
  holder's home market) is the better-specified signal, but only Nikkei is on disk, so only USDJPY could use it.

## 3. Alignment (explicit)
- **Event date D:** the last calendar date in the month on which EURUSD has H1 bars starting at both
  10:00 and 16:00 Europe/London (DST handled by converting server time to UTC, then to London).
- **Entry:** open of the bar starting 10:00 London on D. **Exit:** open of the bar starting 16:00 London on D
  (= the fix time). A pair joins an event only if it has both bars on D.
- **Signal:** S&P 500 month-to-date return = close of the last US trading day strictly before D, divided by the
  close of the last US trading day of the previous month, minus 1. The US close (21:00 London) on D−1 is known
  before entry on D, so there is no look-ahead. Signal exactly 0 → no trade.
- Each event is one month, and events don't overlap.

## 4. Trade and costs
- If signal > 0: **short USD** against each of the 6 pairs; if < 0: long USD. One equal-weight USD basket.
- Return per pair in bp of the entry price. Basket event return = mean over the pairs present.
- **Cost (data mode, the only mode):** cross half the spread at entry and half at exit, using the bar's
  observed `duka_spread` (the mean of its open and close spread, a slight approximation for an open fill).
  No commission or slippage priors, and no swap (intraday trade).

## 5. Primary test and pass rule (all three must hold)
Sample: every event 2007-01 .. 2025-12 with a nonzero signal.
1. Newey-West t (lag 1) of mean basket **net** bp > **2.128** (one-sided α = 0.05/3).
2. The real mean net is above the 95th percentile of the **circular-shift null**: the same statistic with the
   signal shifted against the returns by k = 1 .. N−1 events (scrambled dates; preserves both distributions).
3. Mean net > 0 in both 2007-2016 and 2017-2025.

Reported, not judged: gross mean; per-pair means; per-year table; secondary tests in section 6.

## 6. Secondary (report only, no pass/fail)
- S1: USDJPY alone with signal = S&P MTD minus Nikkei 225 MTD (`../data_fred/NIKKEI225.csv`).
- S2: the sealed 2026 IC bars (`../data/h1f_{EURUSD,GBPUSD,AUDUSD,USDCAD}.npz`, ~10 events, IC spread profile
  as cost). Opened only after the primary run. With n ≈ 10 it can only flag the sign, never confirm.

## 7. Power check (runs first; gate for the real test)
- **Script:** `power.py` → `power.out`. Shared event builder: `me_lib.py` (the same one the real test will use).
- **Never computes the real pairing (shift 0).** Each simulation draws a random shift k ≠ 0 of the signal
  against the real event returns (this destroys any true effect but keeps the real noise, costs and missing
  pairs), bootstraps the events with replacement, plants a known **net** edge E (bp per event) by moving the
  USD return in the signal's direction, then applies the full pass rule in section 5 (including its own
  shift null).
- Grid: E = 0 (calibration: the pass rate must be ≤ ~2%), and 0.25, 0.5, 1, 1.5, 2, 3 × the median basket
  round-trip cost. 1,000 simulations each; seed 20261109.
- **Gate (frozen):** the real test is run only if power at **E = 1× median cost** is ≥ 50%, and the E = 0 pass
  rate is ≤ 3%. If the gate fails, the hypothesis is shelved as **untestable with this data**. It does not count
  as a failure under the kill rule, and the real pairing stays unread.

## 8. Disclosures
- The 2007-2025 FX bars have been used in many earlier tests (`../RUNS.md`). None of them conditioned on month
  end or an equity signal (grep on 2026-11-09 found no month-end, fixing, COT or event-calendar test).
  `../protocol_2026-11-08/timemap.py` tested unconditional hour-of-day cells on 5 CAD/AUD pairs, which
  overlaps only in the hour of day.
- Window (10:00 to 16:00 London), direction and signal choice are priors fixed here, not tuned. No variants
  will be run on 2007-2025 after the real test.
- Opening the 2026 sealed files: only the timestamps of `h1f_USDCAD.npz` were read on 2026-11-09 (to check the
  week-open convention). No prices.
