# Vendor-G1 — behavioral spec

**Verdict: a seconds-long gold scalp with a hard 240-pip stop and aggressive
break-even. High PF (3.14) but only 2.4 years and 32.7 % DD; execution-sensitive.**

## Identity

| | |
|---|---|
| MyFxBook | <vendor page>|
| Broker / leverage | Ox Securities, 1:100 |
| Started | 2024-06-18 (2.4 years) |
| Gain / max DD | +2,936.4 % / 32.73 % |
| Monthly / yearly | +12.57 % / +1,138 % |
| Profit factor / win | 3.14 / 67 % |
| Trades | 405 |

## Observed behavior (high confidence, 400-trade sample)

- **XAUUSD only**, one position at a time.
- All trades are seconds long; **max hold 9 s**.
- Losers split into **46 full -240-pip stops** (-$24 per 0.1 lot), **64
  scratch closes at ~0 pips**, and 23 small losses. The EA moves to break-even
  almost immediately and scratches when the impulse fails.
- Winners: median **+69 pips**, p95 +381 pips; trailing exit.
- 66.25 % win in the full 400-trade sample.
- Lots ≈ 0.6–0.7 per ~$30k, i.e. ~0.02 per $1k.

## Inferred entry (low confidence)

Short-term momentum breakout: 20-bar high/low on M1. The exact filter (spread,
ATR, session) is unknown.

## Pseudocode

```
on M1 XAUUSD, flat only:
    if close > highest(high, 20): buy
    if close < lowest(low, 20):  sell
    SL = 240 pips
    TP = 360 pips
    after +5 pips: move SL to entry
    after +60 pips: trail 40 pips
    close after 3 minutes (usually seconds)
```

## Risk notes

- 46 full stops in 400 trades: the 240-pip stop is real and gets hit.
- The 64 scratch exits are the actual risk control; without them the win rate
  and PF collapse.
- Gold liquidity is thin in rollover; a 240-pip stop can slip.
- 32.7 % DD with only 2.4 years is a short validation window.
- At 1:100 leverage, 0.6 lots of gold is ~$260k notional on $30k — margin
  intensive.
