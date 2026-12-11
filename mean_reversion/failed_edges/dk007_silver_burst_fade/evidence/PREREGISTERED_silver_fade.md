# Pre-registered: burst FADE on silver (XAGUSD)

Frozen 2026-11-03, before any Octa XAGUSD tick (or its history depth) was requested,
downloaded or evaluated.

Origin (spent gold data, diagnostic only, diag_hold_curve.py): on Octa gold 2016-07..2022-12,
after a fast burst through the day high/low (>= ~0.13-0.20 % of price in 10 s) price moved
the other way over the next 30-120 s in ~62-70 % of cases, ~$0.25-0.37/oz before costs.
That is a hypothesis from spent data; silver has never been looked at.

## Rule (all variants)
- XAGUSD, Monday-Thursday, server 08:00:00-17:59:59 (server = New York + 7 h).
- Day high/low on mid prices from 00:00 server (00:00-07:59 computed in MT5 from ticks).
- Trigger: a tick whose mid makes a new day high (low) AND the mid rose (fell) by at least
  X % of the current price over the previous 10 s.
- FADE: after an up-burst SELL, after a down-burst BUY. At most one trade per side per day
  (the first trigger of each side).
- Entry at the first tick >= 250 ms after the trigger; buy at mid + half spread, sell at
  mid - half spread; exits on the closing side the same way.
- Exit: after H seconds at market, or earlier if the loss reaches 0.30 % of the entry price
  (protective stop, measured on the closing side).
- Costs: IC Markets XAGUSD half spread per server hour = median of IC ticks over the 20 most
  recent trading days before the run (cost calibration only, it is not the test data), plus
  $7 per lot round trip; 1 lot = the IC contract size read from the IC symbol spec.

## Frozen variants (2 x 3 = 6, all reported)
- X: 0.12 %, 0.20 % (about $2 and $3 on $1,500 gold)
- H: 30 s, 60 s, 120 s

## Holdout and pass criteria
Data: Octa demo ticks XAGUSD from its first available tick to 2026-10-31, run once.
A variant passes only if ALL hold:
1. Net P&L after spread and commission > 0.
2. Net positive in at least 60 % of calendar years.
3. One-sided t-test of daily net P&L > 0, p < 0.05 after Holm across the 6 variants.
4. Stress (spread x2, latency 1000 ms): net > 0.
5. 5-40 trades per month.
Reported too: win rate, net per trade in % of price and in $ per lot, worst year at 3%-max-DD
sizing (user goal, flexible), result per year.
