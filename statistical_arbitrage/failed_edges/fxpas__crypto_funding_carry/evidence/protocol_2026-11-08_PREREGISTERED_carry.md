# PRE-REGISTRATION: crypto funding carry (long spot + short perpetual, same coin, same notional)

Frozen 2026-11-08 before any carry return was computed. Scripts: `carry_daily.py` (data build) and `carry.py`
(scoring); sha256 in `carry.sha256`. One run.

## Disclosure
Before writing this, I looked at the summary of BTCUSDT funding: mean 0.000106 per 8 h, median 0.000089, range -0.003 to +0.003.
No basis, fees or other coins were looked at.

## Question
Is collecting perpetual funding while hedged with spot a positive, tradable return after basis moves and fees?

## Data (local, Binance)
- Spot and perp M1 closes: `~/market-data/data/crypto/{spot,perp}`.
- Funding settlements: `funding/*.parquet` (8 h interval).
- 11 coins. Each coin starts on the first full UTC day with spot, perp and funding all present. End 2026-11-07.

## Alignment rule (explicit)
- Daily marks at the last M1 close of each UTC day, for spot and perp (same exchange clock, synchronous).
- Funding settled during UTC day d is credited to the position held through day d.
- A position decided at the close of day d is held from the close of day d+1 (one-day execution lag).

## Strategies (fixed)
- **A, always on:** short 1 unit of perp notional, long 1 unit of spot notional, rebalanced to equal notional
  at each UTC month end.
  Daily return per unit notional = funding received + (spot return - perp return).
- **B, switched:** as A, but held only while the average funding over the previous 7 UTC days is > 0. Decided
  daily, with a one-day lag. Otherwise flat.

## Costs
- **Fees are a PRIOR** (there is no fee data here): spot 0.10% per side, perp 0.05% per side. Results are reported at 0 fees and at these fees.
  - A pays them once at entry, once at exit, and on each month-end rebalance turnover.
  - B pays all four legs on every switch.
- **Basis P&L is DATA:** the spot and perp closes.

## Capital
Return on capital = return per unit notional / 1.5 (1.0 spot + 0.5 perp margin). This is a design input, not a fact.

## Portfolio
Equal weight across the coins live that day. Weekly sums for statistics.

## PASS: strategy A, prior fees, return on capital
1. Annualised mean > 0 and Newey-West t (lag 4 weeks) > 2.0.
2. Positive in both halves: weeks before 2023-07-01, and from 2023-07-01.
3. Worst single day > -5% (risk check on basis blowouts).

## Reported (B, judged separately)
- B must beat the 95th percentile of a timing null: each coin's on/off series is circularly shifted by a random 30..(n-30) days, 200 draws, seed 20261108.
- Also reported: per coin, per year, the share of days B is on, and annual return vs 5%.

## Not modelled (stated before the data)
- Exchange / counterparty risk.
- Liquidation of the short perp in a spike: assumed avoided by the 0.5 margin.
- Borrow and transfer costs.
- Funding rate changes after 2026-11-07.
