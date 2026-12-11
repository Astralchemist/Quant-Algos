# Vendor-F1-EURAUD — behavioral spec

**Verdict: best long-term risk-adjusted system in the sample. Low return, very
low drawdown, 7.8-year real track record.**

## Identity

| | |
|---|---|
| MyFxBook | <vendor page>|
| Vendor | vf1_v4.0, `vf1-traders.com/tradingrobot` |
| Broker / leverage | IronFX, 1:200 |
| Started | 2019-01-22 (7.8 years) |
| Gain / max DD | +351.7 % / **6.03 %** |
| Monthly / yearly | +1.61 % / +11.47 % |
| Profit factor / win | 1.78 / 74 % |
| Trades | 1,846 |

## Observed behavior (high confidence)

- Instruments: **EURAUD (411 of 600 sampled)** and AUDCAD (169).
- Entries cluster at **22:00–23:59 server time (GMT+3)**, Monday–Thursday.
  95 % of entries are at 22:00 or 23:00.
- Fixed **3.10–3.15 lots**. No compounding, no martingale.
- Median winner: **+3.5 pips**; 95th percentile +6.8 pips.
- Median loser: **-3.9 pips**; worst loser **-43.9 pips** → hard SL ≈ 45 pips,
  but most losers are closed early by time/mean reversion.
- Median hold **43 min**; all positions flat by ~04:00.
- Max 4 concurrent positions, usually 1–2.
- 600-trade sample: 70.3 % win, +6,720 USD.

## Inferred entry (low–medium confidence)

At the start of the Asian session the EA fades the prior day's range:

```
range = prior_day_high - prior_day_low
pos   = (price - prior_day_low) / range
if pos <= 0.30:  BUY
if pos >= 0.70:  SELL
```

Supporting evidence:

- side vs prior-range position correlation **-0.196**
- trades that fade the prior-day return win **77 %** vs **68 %** for trades that
  follow it
- entries are concentrated in the first two hours of the new server day, i.e.
  immediately after the prior range is complete
- the simple rule reproduces the actual side on **61.5 %** of in-zone trades
  (it fires on 69 % of trades), so it is directionally useful but incomplete

## Inferred exit / risk (high confidence)

- TP 4 pips (median realized 3.5).
- SL 45 pips (worst realized 43.9).
- Hard time exit at 04:00 server.
- One entry per symbol per day.

## Pseudocode

```
at 22:55 server, Mon-Thu:
    r = prev_day_high - prev_day_low
    p = (mid - prev_day_low) / r
    if p <= 0.30 and no EURAUD position: buy 3.15 lots, TP 4p, SL 45p
    if p >= 0.70 and no EURAUD position: sell 3.15 lots, TP 4p, SL 45p
    same for AUDCAD with one slot
at 04:00: close everything
```

## Risk notes

- Payoff is inverted: 4-pip TP vs 45-pip SL. At 70 % win the expectancy is
  positive but thin; a win-rate drop to ~62 % turns it negative.
- Two highly correlated AUD crosses.
- 23:00 server is the thinnest part of the FX day; spread widening and stop
  slippage are the main execution risks.
- 6 % max DD is historical, not a guarantee. A single 45-pip stop is ~0.9 % of
  a $16k account at 3.15 lots; a gap can exceed it.
