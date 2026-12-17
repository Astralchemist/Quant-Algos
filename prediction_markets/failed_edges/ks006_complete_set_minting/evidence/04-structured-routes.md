# Finding 4 — Structured routes, all failed

## Complete-set minting — fails on fill probability
All six legs must fill inside a 60s window:

| event | legs | trades | legs/60s win | all-6 wins | ≥4 legs |
|---|---|---|---|---|---|
| KXHIGHMIA-26SEP22 | 6 | 153 | 1.60 | 2.5% | 5.0% |
| KXHIGHMIA-26SEP21 | 6 | 1,200 | 1.55 | 0.0% | 1.9% |
| KXHIGHLAX-26SEP22 | 6 | 187 | 1.33 | 0.0% | 2.0% |
| KXHIGHLAX-26SEP21 | 6 | 1,099 | 1.54 | 0.0% | 2.5% |
| KXHIGHTATL-26SEP22 | 6 | 158 | 1.58 | **5.6%** | 5.6% |
| KXHIGHTATL-26SEP21 | 6 | 971 | 1.44 | 0.5% | 1.1% |
| KXHIGHNY-26SEP22 | 6 | 208 | 1.45 | 0.0% | 3.3% |
| KXHIGHNY-26SEP21 | 6 | 1,126 | 1.46 | 0.0% | 0.0% |

Roughly 1.5 legs arrive per 60s window. You need 6. The set essentially never completes.

## Dual hedge — viable only at fill rates that don't occur
Rest 6 maker bids, take whatever doesn't fill, at a 6¢ margin:

| maker legs filled | legs to take | completion cost | net | viable |
|---|---|---|---|---|
| 6 | 0 | $0.0000 | +$0.0600 | YES |
| 5 | 1 | $0.0209 | +$0.0391 | YES |
| 4 | 2 | $0.0418 | +$0.0181 | YES |
| 3 | 3 | $0.0628 | −$0.0028 | no |
| 2 | 4 | $0.0837 | −$0.0237 | no |

Needs ≥4 of 6 legs filled as maker. That happens 0–5.6% of the time. **The
profitable region of this table is the region the market does not visit.**

## Delta-neutral subsets — 3 of 12 viable, margins trivial
Make the live legs (mid ≥5¢), take the dead tails (mid <5¢, cheap because
fee = 0.07·p·(1−p) collapses as p→0):

| event | live | dead | margin | take cost | net | viable |
|---|---|---|---|---|---|---|
| KXHIGHTATL-26SEP22 | 4 | 2 | +0.2100 | $0.0753 | **+0.1347** | YES |
| KXHIGHTDAL-26SEP22 | 4 | 2 | +0.0600 | $0.0234 | +0.0366 | YES |
| KXHIGHMIA-26SEP22 | 3 | 3 | +0.0700 | $0.0354 | +0.0346 | YES |
| KXHIGHNY-26SEP22 | 4 | 2 | +0.0300 | $0.0221 | +0.0079 | no |
| KXHIGHTATL-26SEP21 | 3 | 3 | +0.0300 | $0.0321 | −0.0021 | no |
| KXHIGHMIA-26SEP21 | 2 | 4 | +0.0500 | $0.0554 | −0.0054 | no |
| *(6 more, all negative)* | | | | | | no |

3 of 12 clear, and the margins are cents. Not a business.

## The loop idea — refuted analytically, not empirically
Proposal: rather than dissipating risk, spread it across a continuous loop — "as long
as the loop doesn't stop we don't get bit."

After n iterations: `E[PnL] = n·μ`, `sd[PnL] = √n·σ`. **Cost grows linearly, risk grows
as √n, so drift dominates.** The loop cannot change the sign of the edge.

With edge NEGATIVE (markout 0.54¢):

| iterations | E[PnL] | sd | P(profit) |
|---|---|---|---|
| 100 | −0.04 | 0.10 | 34.2% |
| 1,000 | −0.40 | 0.31 | 9.8% |
| 10,000 | −4.00 | 0.98 | 0.0% |
| 1,000,000 | −400.00 | 9.80 | 0.0% |

And the loop does stop — on a schedule:

| capital | cost/RT | iterations to $0 | at 12 RT/hr |
|---|---|---|---|
| $100 | 0.2160 | 463 | **1.6 days** |
| $1,000 | 0.2160 | 4,630 | 16.1 days |
| $10,000 | 0.2160 | 46,296 | 160.8 days |

Termination is not a risk to be managed. It is a computable date.

**Also:** the loss lands on the price move, not at resolution. Holding an 89–90 bucket
bought at 0.30 when the temperature is clearly headed to 93 means it marks at 0.05 —
you are already down 0.25/contract. Rolling into tomorrow doesn't undo it; it realizes
the loss and pays a spread to open an unrelated new bet.
