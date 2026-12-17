# Structural edges: status and protocol

Pivot away from price patterns. Two candidates: Kalshi maker flow and crypto
funding carry. Both are structural (someone pays), both are unproven.

## Kalshi — 24h capture complete, 7-day holdout running

24h result (2026-11-06 05:47 UTC, 787,897 books, 27,996 trades):

- Markout, taker view, positive = maker adversely selected:
  - 30s: 0.349c (net maker +0.15c)
  - 120s: 0.560c (net -0.06c)
  - 300s: 0.494c (net +0.006c)
- Breakeven is 0.50c. Only sub-60s flattening has margin.
- YES-taker flow is safe (0.151c at 120s); NO-taker flow is toxic (1.113c).
- Wings <0.10 are safe (0.033c); centre is toxic (0.878c); >0.90 is negative
  (-0.704c, i.e. maker profits).
- Hourly: 22:00 +1.33c, 23:00 -1.17c, 18:00 +1.05c, 13:00 +1.03c.
- The study's own stability test still says "not stable" (CI >0.05c).

Capture restarted, deadline 2026-11-13 04:22 UTC. Data appends to the same
files; 162.7h remaining.

Pre-registered decision rule (frozen now):

- Quote the YES side only, wings only (<0.10 or >0.90), NEVER the 0.35-0.65
  centre and never against NO-taker flow.
- Flatten target <=120s; abort if realised >180s.
- Pass only if, over 11-06..11-13: net after fees >0, fill rate >=5%, median
  flatten <=120s, and the YES/wing markout stays below 0.50c with CI <0.10c.
- Fail any: no live money.

## Crypto funding carry — researched, episodic, currently quiet

Cash-and-carry: long spot, short perp, collect funding. 50/50 capital, 1x perp.
Fees 0.15% round trip. Binance BTC/ETH/SOL, 2021-2026, non-overlapping entries.

At >10% annualised funding, 90-day hold:

| | BTC | ETH | SOL |
|---|---:|---:|---:|
| Trades | 6 | 6 | 6 |
| Mean per trade | +1.75% | +1.90% | -0.04% |
| Annualised | 7.1% | 7.7% | -0.2% |
| Win | 100% | 100% | 67% |

At >20% annualised, 30-day hold: +1.23% / +1.75% / +1.53% per trade, 15-21%
annualised, 4 trades in 5 years.

Problems:

- 2025-2026 is compressed: 1-2 qualifying trades each, near zero return.
- Reverse carry (negative funding) is negative for BTC/ETH.
- Average basis is -1.9bp, so the perp is usually at a discount.
- Exchange, stablecoin and liquidation risk are not in the return.

## Decision

- Kalshi: wait for 11-13. No live money before the pre-registered pass.
- Crypto carry: build a 10-20 symbol, two-exchange basket and use maker fees,
  but treat it as a reserve sleeve. Current regime does not pay enough to be
  the main book.
- FX weekly MR remains the only proven-ish book. These are additive only after
  their own pass.

## Files

- `~/kalshi/data/` — 24h capture, checkpoints, final pass
- `code/carry.py` — funding/price downloader
- `data/carry/` — funding and 8h klines
