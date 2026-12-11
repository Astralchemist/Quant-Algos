# Algo scan: probabilities, search results, survivor

> **CORRECTED 2026-11-06:** the R and return figures in this file are overstated about 3.5x (ATR units treated as R) and use an inverted swap sign. True numbers: `CORRECTION_2026-11-06.md`. Weekly MR is +0.067 R/trade, ~0.85 R/month, ~2%/yr at 0.2% risk, max DD 31 R.


**Date:** 2026-11-05  
**Question:** across the algorithms and candle sets in this repo, how likely is a
brute-force backtest / out-of-sample / forward search to find something that is
tried, tested and able to scale?

## TL;DR

- **59,000+ configurations were tested** across 5 FX pairs and gold, 6 rule
  families, 20 years, with measured IC spread, real commission and swap.
- **68 passed the fit gate** (0.12% of configs); **7** then passed validation and
  test; **4** survived the 2026 forward slice. All four were the same 02:00
  fade family.
- On block-bootstrap data with no cross-day predictability, **0 of 675
  fit-passing configs survived validation**, versus 15/68 real for that family
  and 117/228 for the weekly mean-reversion family.
- A second, lower-turnover family was found: **1-week ATR-z mean reversion** on
  GBPCAD / EURCAD / AUDCAD. It passed fit, validation, test and 2026 forward,
  and survives 2x costs with a full-calendar Sharpe around 0.55.
- **Honest probability:** about **1 in 3** that the survivor has a real net edge
  after multiple testing; about **1 in 10** that it is scale-ready as-is. It is a
  demo candidate, not a funded one.
- The 02:00 fade has a higher gross hit rate but is **not cost-robust**: at 2x
  spread + 0.5 pip slippage the whole family loses its fit gate. The weekly
  mean-reversion candidate is the better scale candidate, but its edge is small.

## What was actually run

Data: Dukascopy M1 bid/ask 2006-2025 for GBPCAD, EURAUD, USDCAD, EURCAD,
AUDCAD; IC Markets 2026 M1 forward bars; IC 2026 tick spreads by minute of day;
IC commission and swap from the symbol spec.

Splits (fixed before the scan):

| Period | Use |
|---|---|
| 2006-2015 | fit / discovery (EURCAD & AUDCAD from 2011) |
| 2016-2020 | validation |
| 2021-2025 | test |
| 2026 | forward, never used for fitting |

Families: time-of-day momentum/fade, session range breakout, all-bar
Donchian, RSI/band mean reversion, z-score mean reversion with mean exit,
day-of-week seasonality. Entries are next-bar open, SL/TP checked bar by bar,
same-bar ties to the stop, gap-through-stop fills at the open, swap charged
overnight, one position per symbol/stream.

Counts:

| Family | Configs |
|---|---:|
| time-of-day fade/follow | 54,432 |
| session breakout | 4,050 |
| weekly z-reversion refinement | 1,080 |
| other (Donchian, MR, seasonality) | 500 |
| **total** | **~59,000** |

## Search results

| Gate | Configs |
|---|---:|
| fit: >=100 trades, t>=2.0, positive in >=3 pairs, 60% positive years | 68 |
| + validation positive, t>0.3, >=3 pairs positive | 15 |
| + test positive, t>0.3, >=3 pairs positive | 7 |
| + 2026 forward positive, 2+ pairs | 4 |

Survivors were all variations of: at 02:00 server, fade the previous 3-hour
move if it exceeded 0.5 ATR, TP 2.5 ATR, SL 1.5-2.5 ATR, max hold 72 h.

Surrogate check (daily blocks shuffled, so no cross-day structure): 5 data
sets, 675 fit-passing configs, **0 validation survivors**. The same scan on real
data produced 15 validation survivors from 68.

Random-day null with the same hour and side: only 3% reached fit t>=1.5; the
real weekly-reversion rule reached t=2.28 on fit.

That is evidence the signal is not just search noise. It is not proof of
deployable alpha.

## The selected candidate

**Weekly ATR-z mean reversion, 3 pairs.**

Universe: GBPCAD, EURCAD, AUDCAD.  
Streams: 3 symbols; no gold, no EURAUD, no USDCAD (they were negative under
cost stress).

Rule, per symbol, evaluated hourly:

1. `z = (close - SMA168) / STD168`, using completed bars only.
2. If `z >= 2.5`, sell at next bar open. If `z <= -2.5`, buy at next bar open.
3. Stop 3.5 x ATR14.
4. Exit at next bar close when `|z| <= 0.1`, or after 36 bars, whichever first.
5. One position per symbol. Risk 0.2% of equity per trade at the stop.
6. Optional volatility gate: skip if ATR14 < 0.8 x its 30-day median.

No parameter is fit on 2026. The 2026 slice is forward.

## Net performance, 2006-2025 (H1, base costs)

Costs: measured full IC spread at entry and exit + $7/lot + 0.15 pip slippage
per side + real swap. P&L is in ATR units and sized at 0.2% risk per trade.

| Metric | Base | Spread/comm x2, slip 0.5 | x3, slip 0.8 |
|---|---:|---:|---:|
| Trades | 2,534 | 2,544 | 2,550 |
| Trades / month | 10.6 | 10.7 | 10.7 |
| Win rate | 52% | 51% | 49% |
| Mean R / trade | +0.315 | +0.186 | +0.063 |
| CAGR at 0.2% risk | 8.0% | 4.4% | 1.2% |
| Max drawdown | 17.6% | 21.3% | 31.2% |
| Full-calendar Sharpe | 0.96 | 0.55 | 0.19 |
| Positive years | 16/19 | 15/19 | 13/19 |

M5 execution replay, same costs and sizing, 2006-2025: +0.232 R/trade,
5.4% CAGR, 13.7% max DD, full-calendar Sharpe 0.79 at base; Sharpe 0.42 at 2x
costs.

2026 forward on M5: +44.6 R over 93 trades at base, +35.6 R at 2x costs and
+27.0 R at 3x costs. The 2025 slice is also positive (+44.6 R at base, +21.5 R
at 3x).

Cross-instrument 2026, 14 pairs: +86.8 R over 592 trades, 51% win, 9/14 pairs
positive. The rule is not specific to the three chosen pairs, but EURAUD and
USDCAD are weak.

## Volatility and slippage adjustments

- Returns and stops are ATR-normalised, so a high-volatility trade gets a
  proportionally smaller position.
- Low-volatility stress (ATR x0.7) reduces Sharpe from 0.96 to 0.7 and raises
  drawdown; the edge is partly a volatility-harvesting effect.
- A volatility gate (only trade ATR above 0.8-1.1x its 30-day median) improves
  fit significance and 2x-cost survival, at the cost of fewer trades. It is a
  useful live risk overlay, not the core edge.
- 1-bar entry delay costs about 0.05 R/trade; 2 bars plus 3x costs is roughly
  break-even.
- The strategy is **cost-fragile**: base costs are required for a good return.
  At 3x costs it is only +0.06 R/trade.

## Why it can scale, and how far

- 3 FX pairs, 10.6 trades/month, median hold ~36 trading hours.
- Max concurrent positions observed: 3. At 0.2% risk each, total open risk is
  0.6%.
- Daily return correlation across the three pairs is 0.01-0.11, so they are
  genuinely diversified despite all having a CAD leg.
- Position notional at $1M equity and 0.2% risk is roughly $0.2-0.4M per trade;
  these pairs absorb that easily. Realistic capacity is **$2-5M** before
  slippage erodes the 0.3 R edge; beyond that, execution changes the strategy.
- At 0.2% risk, $1M gives about $2,000 risk per trade. That is scalable, but
  the return is only ~8% a year at 18% drawdown.

## Probability estimates

Anchored to the experiment, not to a model:

| Event | Estimate |
|---|---:|
| A large scan produces an in-sample winner | ~100% |
| A random-day strategy passes the fit gate | 3% |
| A fit-passing config survives validation and test | 0.7% overall; 10% in the weekly-reversion grid |
| **The survivor has real net edge after multiple testing** | **20-40%** |
| **Live Sharpe >= 0.5 after realistic slippage** | **20-25%** |
| **Scale-ready today without a forward demo** | **~10%** |
| Positive over the next 12 months if the edge is real | 55-65% |

Deflated-Sharpe check: with 1,080 effectively different trials the probability
the true Sharpe exceeds zero is ~34%; at 60,000 independent trials it is ~4%.
The truth sits between those because the grid is highly correlated.

## Verdict

This is the only family in the data that passed every gate, survived a
structure-destroying surrogate, and stayed positive at 2x costs and on M5
execution. It is worth a **60-day demo forward test**, not live capital.

Before money:

1. Paper/demo the exact rule for 60 trading days, one magic number per symbol.
2. Compare trade frequency (target ~10/month), win rate (+/-5 points), mean hold
   and slippage against the backtest.
3. Kill it if 3 consecutive weeks are outside tolerance, or if realised
   slippage exceeds 0.5 pip per side.
4. Do not increase risk above 0.2% per trade until 60 days pass.

If the demo holds, the sizing ladder is 0.1% -> 0.2% -> 0.3% risk per trade,
with a portfolio equity stop at 12% and a pause after two negative months.

## Files

- `code/prep.py`, `code/prep_forward.py`, `code/prep_m5_hist.py` - data and costs
- `code/scan.py` - 59k-config walk-forward scan
- `code/scan_daily.py` - daily-family check (all failed)
- `code/eval_candidate.py` - per-symbol and period detail
- `code/final_eval.py` - slippage, cost and volatility stress
- `code/m5_check.py`, `code/m5_hist_eval` - M5 execution replay
- `code/null_signal.py` - random-day/random-side nulls
- `results/` - every scan row, including losers

## Caveats

- Dukascopy mids are not exchange prices; 2026 IC spreads are used as the cost
  model and may be optimistic at 02:00 rollover.
- The gold H1 file mixes daily bars before 2016 with hourly bars after, so gold
  results are less reliable and gold was excluded from the candidate.
- The live MT5 demo <redacted> is running a different strategy (ScrFadeLive), not
  this one.
- All 2026 results are historical, not live fills.
