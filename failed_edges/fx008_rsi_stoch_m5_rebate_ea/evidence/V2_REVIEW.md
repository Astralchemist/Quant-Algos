# Review: RebateFarmingEA_v2

## Verdict

The shell is usable, the signal is not. The RSI>50 + stochastic-oversold-cross
combination is internally contradictory, and after fixing the look-ahead it
loses after costs on 2025-2026 M5 data: **-0.33R per trade over 2,386 trades**
across GBPCAD, EURCAD and AUDCAD. Reversing it is still negative (-0.23R).

The lot/risk helpers are worth keeping. The entry engine, pending-order handling
and loss counter are not.

## Critical bugs

1. **Time stop is wrong.** `barsHeld = iBars(...) - openBarIndex` is almost the
   whole history, not the bars held. Every trade closes on the next tick.
   `barsHeld` should be the `iBarShift` result itself.
2. **Consecutive-loss counter resets on every entry.** `OnTradeTransaction`
   counts every `DEAL_ADD`, including entry deals with profit 0, so
   `consecLossCount` is always 0. It must only count `DEAL_ENTRY_OUT`.
3. **Pending orders never expire.** Stale buy/sell limits stay for days and can
   fill on an unrelated move. There is no delete/replace path.
4. **MaxPositions ignores pending orders.** `OpenPositionCount` counts filled
   positions only, so the EA can stack unlimited pending orders over 8
   positions.
5. **Dual hedge almost never places the second leg.** `PlaceOrder` returns true
   when the pending order is *sent*, then the code measures price movement from
   the pending price, which is zero. It cannot reach `HedgeBufferPips`, and the
   branch is not revisited.
6. **Gold/indices pip is wrong.** `PointPips` only handles 3/5-digit FX. On
   XAUUSD (`_Digits=2`) it returns 0.01, so a "pip" is 10x too small.
7. **Lot rounding is wrong for non-0.01 steps.** `NormalizeDouble(lots,2)`
   breaks 0.001 or 0.1 lot steps.
8. **`PERIOD_H1 * 60` fallback is wrong.** `PERIOD_H1` is 16385, not 60.
9. **Breakeven re-sends SLTP every tick** once in profit, with no check that the
   SL actually moved.
10. **Filling mode is set to IOC/FOK for pending orders.** Pendings normally
    require `ORDER_FILLING_RETURN`.

## Design bugs

- RSI is read at shift 0 (forming bar) while Stoch is read at shifts 1/2. On a
  new bar RSI is one tick, not a closed value.
- No trend/regime filter. RSI>50 plus an oversold cross fires in downtrends.
- No monthly risk state at all: no monthly target, loss cap, trade cap or reset.
- `GetATR`/`GetADX` return defaults on handle failure, so failed indicators
  silently pass the filters.
- No margin check before sending.
- Risk sizing rounds *up* to minimum lot and can exceed the risk budget 20x on a
  small account.
- No check that TP is beyond the spread at fill time, only at send.

## What is kept

- Spread and session filters.
- Per-trade ATR SL/TP.
- Risk-% sizing concept.
- Max-hold and max-position ideas.

## What replaced it

`MrzMonthlyMR.mq5` keeps the account-level controls, drops RSI/Stoch, and uses
the weekly ATR-z mean-reversion signal that passed the 20-year walk-forward.
It adds the missing monthly cycle: monthly target lock, monthly loss stop,
monthly trade cap and a monthly CSV row.
