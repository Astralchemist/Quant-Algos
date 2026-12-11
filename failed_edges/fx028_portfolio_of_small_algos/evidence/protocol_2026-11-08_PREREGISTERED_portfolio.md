# PRE-REGISTRATION: many small FX algos combined into one portfolio

Frozen 2026-11-08 before any portfolio was built or scored. Script: `portfolio.py` (sha256 in `portfolio.sha256`).
One run. Three cost modes = 3 comparisons.

**Disclosure:** these rules were written AFTER `audit.out` and `breakeven2.out` were seen. Those files contain
per-config summaries; no portfolio was formed. The rules below are the ones drafted (and blocked) before those
outputs existed, unchanged except for this disclosure.

## Question (user, 2026-11-08)
Each algo need not earn much. Does a portfolio of many low-return algos reach >= 5% a year?

## Arithmetic stated before the result (inference, not a result)
- Portfolio mean = weighted average of the component means.
- Combining lowers volatility by up to sqrt(N_eff), where N_eff = N / (1 + (N-1) x mean pairwise correlation).
  It does not raise the average.

## Universe
- All REAL configs in `<mode>/{sweep,sweep2,fade,grid}_raw.npz`.
- Null portfolio: the same procedure on the random-direction twins.

## Selection (2007-2016 only)
1. **Eligible:** discovery mean R/trade > 0, discovery trades >= 100, and >= 60% positive discovery years.
2. **Rank** by discovery Newey-West t (lag 3 months) of monthly R.
3. **Greedy pick:** skip a config if its discovery monthly-R correlation with any already-picked config is > 0.5.
   Stop at K = 20 (judged) or K = 50 (reported).
4. **Weights:**
   - Each component is scaled to equal discovery monthly volatility.
   - The portfolio is scaled so its DISCOVERY annualised volatility = 10%. This is a design input, not a market fact.

## Score (2017-2025, untouched by selection)
Annual return % (mean monthly x 12), NW t (lag 3), max drawdown % (additive), positive years,
mean pairwise check correlation, and N_eff.

## PASS for a cost mode (all must hold, K = 20)
1. Check annual return >= 5%.
2. Check NW t > 2.39 (one-sided 5%, Bonferroni over the 3 cost modes).
3. Real portfolio check return > null portfolio check return.

## What a PASS would mean in each mode
- **gross** (zero cost): a signal exists. Says nothing about tradability.
- **data** (observed spread only; no commission, slippage or swap): optimistic.
- **prior** (worst case): only a pass here is a tradable result.
