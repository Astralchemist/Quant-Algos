Causes, largest first. Each one can be seen in the tables above.

1. **Stop fill model (dominant).** LEAN fills a triggered stop at `min(stop, bar close)` for a sell stop, and the mirror
   for a buy stop (`Common/Orders/Fills/FillModel.cs:374-391`, commit 2d3a3d2). When the hour closes beyond the stop, the
   loss is larger than 1R. Our simulators exit at the stop, or at the open when the bar gaps through it.
   - The `LEAN stop R` and `ours stop R` columns are on trades matched one-to-one.
   - The `_obs_stopprice` twins replace only this rule (`StopAtPriceFillModel` in `common/FeBase.cs`). Their mean R lands
     on our simulator's mean R; see the table under "Why the engines differ".
2. **Entry price.** LEAN fills a market order at the signal bar's closing bid/ask. Our sims use the next bar's open plus
   half that bar's spread. Hourly FX bars are nearly continuous, so this is small except across weekend gaps.
3. **Spread charging.** LEAN pays the per-bar observed half-spread at the actual entry and exit bars, because the bid/ask
   bars carry it. See the strategy notes for where our cost line differs.
4. **Path dependence.** With one position per pair, a different exit time shifts which later signals are free to trade.
   This is why the matched share is 96-100%, not 100%.
5. **Sizing and accounting.** LEAN trades whole units at a fixed fraction of current equity. R is net USD over the USD
   risked, so it is unit-free.
   - Closed P&L is swept into USD after each trade, as an MT5 account books it.
   - Without the sweep, LEAN keeps P&L in the quote currency and revalues it. In a 19-pair book this added FX drift and
     moved LEAN's Sharpe from -4.20 to -1.49 (continuation D_time, `runs_test/cont_D_time_nosweep_risk0.0002/*-summary.json`
     vs `variants/D_time_obs`).
6. **LEAN Sharpe / Sortino / PSR.**
   - They use daily equity and subtract the US risk-free rate from LEAN's `interest-rate.csv`. A book that made +1%/yr
     therefore shows a negative Sharpe.
   - Alpha and beta are 0 because no benchmark is set; LEAN's default benchmark is SPY, for which no data is on disk.
   - Treynor is 0 for the same reason.
