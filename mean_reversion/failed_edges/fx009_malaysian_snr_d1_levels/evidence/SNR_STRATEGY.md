# Malaysian SNR: test and synthesis

> **CORRECTED 2026-11-06:** the R and return figures in this file are overstated about 3.5x (ATR units treated as R) and use an inverted swap sign. True numbers: `CORRECTION_2026-11-06.md`. Weekly MR is +0.067 R/trade, ~0.85 R/month, ~2%/yr at 0.2% risk, max DD 31 R.


## What was tested

A mechanical version of the Malaysian SnR idea:

- D1 pivot highs/lows, confirmed after 3 bars, used as horizontal levels.
- Only **fresh** levels (untouched since confirmation).
- Rejection: wick through the level, close back by 0.1-0.3 ATR, candle in the
  rejection direction.
- Stop beyond the bar extreme, fixed R target, 3/5/10 day hold.
- 648 configurations across gold and 5 FX pairs.

## Result: SNR alone is not an engine

After fixing the one-bar look-ahead:

- Best fit t: **1.00**
- Best validation t: 0.52
- Best test t: -1.15

It is too rare and too weak on its own. Gold produced only 20-48 signals in 18
years on the configurations checked.

## Synthesis with the weekly MR

The only version that held up was using a fresh D1 level as a **confluence
filter** on the existing weekly ATR-z signal:

- Weekly MR signal as before.
- Take it only if price is within **0.5 ATR** of a fresh D1 level on the correct
  side (support for longs, resistance for shorts).
- No trend filter — daily and weekly trend filters both turned validation
  negative.
- No volatility filter — it lowered the mean.

### Numbers

| Metric | Confluence | Base MR |
|---|---:|---:|
| Trades | 1,471 | 2,534 |
| Trades/month | 6.1 | 10.6 |
| Mean R | **+0.485** | +0.315 |
| Fit t | **3.00** | 2.28 |
| Validation t | 0.30 | **1.00** |
| Test t | 1.60 | **2.93** |
| 2026 forward | **-8.6R** | **+15.5%** |
| CAGR at 0.2% | 3.65% | **8.04%** |
| Max DD | **15.7%** | 17.6% |
| Sharpe | 0.61 | **0.96** |

The filter raises the quality per trade and cuts drawdown slightly, but cuts
frequency enough to lower total return and Sharpe. It also misses the strong
2026 run.

## Verdict

**Do not replace the weekly MR with a Malaysian SNR engine.** The S/R concept
is a good *discretionary checklist*, not a mechanical edge on this data.

If you want an algo with the S/R identity anyway, trade the confluence version
at 0.2% and accept roughly half the return. If you want the better algo, keep
the base weekly MR and use fresh D1 levels only to confirm or veto a signal by
hand.

## Rules if you run the confluence version

- 3 pairs, D1 pivot strength 3, fresh levels only.
- Entry only when the weekly MR signal is within 0.5 ATR of a matching fresh
  level.
- Stop 3.5 ATR, exit at `|z| <= 0.1` or 36 bars.
- 0.2% risk, max 3 positions, monthly cycle unchanged.
- 0.1% if you want the lower drawdown.

## Files

- `code/snr.py` — pivot/level engine and 648-config scan
- `results/snr_scan.csv` — every SNR config, including losers
