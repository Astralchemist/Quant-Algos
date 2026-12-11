---
tags: [topic]
domain: method
maturity: seed
date: 2026-09-23
aliases: [Too Smooth to Be True]
---

# Smoothness Hides the Tail

A record that looks unusually smooth (tight agreement, no losing months, a tiny
drawdown, a median of zero) often means the risk hasn't arrived yet or has been
averaged away. Statistics of the typical case look best exactly when the danger sits in
the tail.

## Why it matters
Win rate, median, drawdown so far and agreement are the numbers people screen on. All
of them can be at their best just before the tail event they were never measuring.

## Evidence so far
| source | looks like | what sits underneath |
|---|---|---|
| [[Algo Track Records]], Profile Five | 28 of 28 positive months | a 73.58% win rate implies losing trades that must land somewhere: unclosed losses or a martingale |
| [[Algo Track Records]], Dutch High-Vol | 2.13% max drawdown, 77% win rate | a disclosed martingale, whose drawdown is low because the losses haven't been realised |
| [[Kalshi Orderflow]], markout | median 0.000¢ at every horizon | the mean is driven by a minority of very costly fills |
| [[Dissent Harness]], consensus | three models within 0.02 of each other | consensus at 0.5: no information, Brier ≈ 0.25 |
| [[The Deflated Sharpe Ratio]] | a high Sharpe | negative skew and fat tails inflate the Sharpe, and the DSR penalises them |
| [[Expert Advisor Audit]], proposed basket exit | close every basket at breakeven or better, so almost every basket wins | the basket that never recovers; proposed, not built |

## The generalizable part
1. **Pair every typical-case statistic with a tail statistic:** worst decile, largest
   loss, maximum adverse excursion.
2. **Treat "too smooth" as a flag to investigate,** not a comfort.
3. **Ask what the process does in the case it hasn't met yet.** A martingale's record
   is smooth right up to the sequence it can't survive.

## Where it could go
- **The same metric read two ways.** Olympus's metrics matrix rewards smoothness:
  RSM_003, the "Stability Score", is the R² of the equity curve. A martingale scores
  well on it. The same number can mean quality or warning, and only the tail tells
  them apart.
- **A smoothness red-flag detector for track records.** Candidates: zero losing
  periods over long spans, a large gap between median and mean, and win rate that
  doesn't match profit factor.
- **Agreement as a special case.** Low dispersion across sources, not across time, is
  the same shape. → [[Agreement Is Not Corroboration]]

## What would test it
- [ ] Olympus: check whether the Stability Score (RSM_003) would rank the Dutch High-Vol martingale highly, and if so, pair it with a tail metric in the robustness check
- **Would weaken it:** a sample of verified tracks where smooth records show no worse
  forward tail outcomes than rough ones.

## Related
[[Selection Bias]] · [[The Deflated Sharpe Ratio]] · [[Agreement Is Not Corroboration]]
