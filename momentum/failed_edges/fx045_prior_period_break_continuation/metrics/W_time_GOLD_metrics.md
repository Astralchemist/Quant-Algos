# continuation/W_time_GOLD: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W time GOLD, NET |
| Trades (n) | 386 |
| Start | 2008-02-12 |
| End | 2025-12-30 |
| Years | 17.88 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 70.34 |
| Avg holding (h) | 285.6 |
| Turnover (trades/yr) | 21.59 |
| Win rate (%) | 41.45 |
| Avg win (R) | 1.386 |
| Avg loss (R) | -0.8029 |
| Payoff ratio | 1.726 |
| Expectancy net (R/trade) | 0.1044 |
| Expectancy net (% equity/trade) | 0.1044 |
| Profit factor | 1.222 |
| Total net (R) | 40.29 |
| Total return (%) | 43.76 |
| CAGR at stated risk (%) | 2.05 |
| Annualised vol (%) | 6.812 |
| Sharpe, annualised from monthly | 0.3301 |
| Sortino, annualised from monthly | 0.665 |
| Calmar / MAR | 0.1126 |
| Omega(0), daily | 1.222 |
| Max drawdown (R) | -19.36 |
| Max drawdown (%) | -18.21 |
| Max drawdown duration (days) | 3244 |
| Ulcer index (%) | 8.496 |
| Time under water (%) | 94.47 |
| Skew, per trade | 2.469 |
| Excess kurtosis, per trade | 10.23 |
| Skew, monthly | 1.804 |
| Excess kurtosis, monthly | 5.994 |
| Tail ratio (p95/p5), daily | 2.776 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.04027 |
| Worst day (%) | -2.016 |
| Worst month (%) | -5.026 |
| Positive months (%) | 33.49 |
| Positive years (%) | 66.67 |
| Mean monthly (R) | 0.1874 |
| Newey-West t, monthly | 1.486 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.04458, 0.4265] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.008809, 0.2225] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9352 |
| Deflated Sharpe | 2.413e-58 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.105 |
| DSR trials (n) | 1228 |
| DSR trials source | 4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: 1228 rows total, FX columns in PBO 360 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| Random-direction twin mean (R/trade) | 0.05162 |
| Real minus twin (R/trade) | 0.05276 |
| Twin Sharpe | 0.1436 |
| Real minus twin Sharpe | 0.1865 |
| Expectancy gross (R/trade) | 0.111 |
| Total gross (R) | 42.84 |
| Sharpe gross, annualised | 0.3511 |
| Win rate gross (%) | 41.45 |
| Profit factor gross | 1.238 |
| Cost breakdown per trade (R) | mean_gross_R 0.111; mean_spread_R 0.003538; mean_comm_R 0.003076; mean_swap_R 0; mean_total_cost_R 0.006614; mean_net_R 0.1044 |
| Breakeven cost multiplier (x actual cost) | 16.78 |
| Half split date | 2017-01-21 |
| First half mean (R/trade) | 0.01434 |
| Second half mean (R/trade) | 0.1314 |
| First half trades (n) | 89 |
| Second half trades (n) | 297 |
| First half Sharpe | -0.01781 |
| Second half Sharpe | 0.6515 |
| MAE median (R) | -0.8157 |
| MAE p10 (R) | -1.218 |
| MFE median (R) | 0.818 |
| MFE p90 (R) | 2.561 |
| MFE median of losers (R) | 0.4377 |
| MAE median of winners (R) | -0.3297 |
| n_months | 215 |
| Net R by year | 2008 -7.044; 2009 2.609; 2010 7.017; 2011 8.089; 2012 -7.027; 2013 5.001; 2014 -8.051; 2015 -1.899; 2016 0.2674; 2017 12.34; 2018 -5.736; 2019 5.964; 2020 -0.904; 2021 1.145; 2022 2.147; 2023 10.16; 2024 1.845; 2025 14.36 |
| ledger headline | FX W time: 07-16 -0.059, 17-25 -0.104 R/trade (continuation.out; RUNS.md #56) |
| label | reported, not judged in source; variants EXPLORATORY |

Notes:
- risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)
- gold H1 file holds DAILY bars before 2016 (RUNS.md #4): pre-2016 gold rows are not H1

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W time GOLD, GROSS |
| Trades (n) | 386 |
| Start | 2008-02-12 |
| End | 2025-12-30 |
| Years | 17.88 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 70.34 |
| Avg holding (h) | 285.6 |
| Turnover (trades/yr) | 21.59 |
| Win rate (%) | 41.45 |
| Avg win (R) | 1.393 |
| Avg loss (R) | -0.7966 |
| Payoff ratio | 1.749 |
| Expectancy net (R/trade) | 0.111 |
| Expectancy net (% equity/trade) | 0.111 |
| Profit factor | 1.238 |
| Total net (R) | 42.84 |
| Total return (%) | 47.47 |
| CAGR at stated risk (%) | 2.196 |
| Annualised vol (%) | 6.811 |
| Sharpe, annualised from monthly | 0.3511 |
| Sortino, annualised from monthly | 0.7139 |
| Calmar / MAR | 0.1226 |
| Omega(0), daily | 1.238 |
| Max drawdown (R) | -19 |
| Max drawdown (%) | -17.91 |
| Max drawdown duration (days) | 3230 |
| Ulcer index (%) | 8.131 |
| Time under water (%) | 94.13 |
| Skew, per trade | 2.468 |
| Excess kurtosis, per trade | 10.23 |
| Skew, monthly | 1.81 |
| Excess kurtosis, monthly | 5.99 |
| Tail ratio (p95/p5), daily | 2.812 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.03995 |
| Worst day (%) | -2 |
| Worst month (%) | -5 |
| Positive months (%) | 33.49 |
| Positive years (%) | 66.67 |
| Mean monthly (R) | 0.1993 |
| Newey-West t, monthly | 1.579 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.03294, 0.4379] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.002045, 0.2289] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9474 |
| Expectancy gross (R/trade) | 0.111 |
| Total gross (R) | 42.84 |
| Sharpe gross, annualised | 0.3511 |
| Win rate gross (%) | 41.45 |
| Profit factor gross | 1.238 |
| Cost breakdown per trade (R) | mean_gross_R 0.111; mean_spread_R 0.003538; mean_comm_R 0.003076; mean_swap_R 0; mean_total_cost_R 0; mean_net_R 0.111 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2017-01-21 |
| First half mean (R/trade) | 0.02074 |
| Second half mean (R/trade) | 0.138 |
| First half trades (n) | 89 |
| Second half trades (n) | 297 |
| First half Sharpe | -0.008295 |
| Second half Sharpe | 0.6833 |
| MAE median (R) | -0.8157 |
| MAE p10 (R) | -1.218 |
| MFE median (R) | 0.818 |
| MFE p90 (R) | 2.561 |
| MFE median of losers (R) | 0.4377 |
| MAE median of winners (R) | -0.3297 |
| n_months | 215 |
| Net R by year | 2008 -7; 2009 2.627; 2010 7.059; 2011 8.126; 2012 -7; 2013 5.044; 2014 -8; 2015 -1.853; 2016 0.5151; 2017 12.67; 2018 -5.358; 2019 6.262; 2020 -0.7418; 2021 1.349; 2022 2.343; 2023 10.36; 2024 1.989; 2025 14.45 |
