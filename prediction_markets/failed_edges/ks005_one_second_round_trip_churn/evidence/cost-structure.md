# Cost structure — why the obvious plays don't clear

## Breakeven edge as a TAKER
How mispriced a contract must be before a taker profits:

| price | fee/side | half-spread | breakeven edge | as % of price |
|---|---|---|---|---|
| 0.50 | 1.75¢ | 0.50¢ | **2.25¢** | 4.50% |
| 0.75 | 1.31¢ | 0.50¢ | 1.81¢ | 2.42% |
| 0.90 | 0.63¢ | 0.50¢ | 1.13¢ | 1.26% |
| 0.95 | 0.33¢ | 0.50¢ | 0.83¢ | 0.88% |
| 0.99 | 0.07¢ | 0.50¢ | 0.57¢ | 0.58% |

At mid-prices you must be right by 2.25 cents of probability just to break even.
In a 5-minute BTC up/down market fair value is 0.50 by construction — the available
edge is a fraction of a cent and belongs to whoever has the fastest spot feed.

## Cross-venue arb — dead on arrival
YES on venue A + NO on venue B must cost under $1.00 net of costs:

| YES | NO | sum | gross edge | costs both legs | net |
|---|---|---|---|---|---|
| 0.52 | 0.46 | 0.98 | 2.00¢ | 4.49¢ | **−2.49¢** |
| 0.60 | 0.38 | 0.98 | 2.00¢ | 4.33¢ | −2.33¢ |
| 0.95 | 0.04 | 0.99 | 1.00¢ | 1.60¢ | −0.60¢ |
| 0.97 | 0.02 | 0.99 | 1.00¢ | 1.34¢ | −0.34¢ |

Every realistic divergence is net negative. Books must disagree by >4.5¢ at mid-prices
before costs clear, and liquid underlyings don't diverge that far for long.

## The 1-second round-trip fantasy
Taker both legs, one tick crossed each way, no adverse selection at all — the
best case that cannot actually happen:

| price | fee/RT | spread/RT | total/RT | RTs | yield |
|---|---|---|---|---|---|
| 0.50 | 0.7000 | 0.4000 | 1.1000 | 9 | **−99.0%** |
| 0.90 | 0.1400 | 0.2222 | 0.3622 | 27 | −97.8% |
| 0.99 | 0.0140 | 0.2020 | 0.2160 | 46 | −99.4% |

$10 of capital is gone inside four hours even when every single trade breaks even
on price. Churn is the whole loss.

## The conclusion that shaped everything after
1. **Stop paying taker fees.** Maker fee is zero and you earn the tick instead of
   paying it — a ~2.25¢ swing at mid-price. The only structurally favored seat.
2. **Fee coefficient beats strategy refinement.** Polymarket politics/finance are
   0.04 and geopolitics is 0; Kalshi perps are sub-basis-point. Venue-and-category
   selection is worth more than most tuning.
3. **Go where the competition isn't** — hence the daily-temperature complex rather
   than crypto.
