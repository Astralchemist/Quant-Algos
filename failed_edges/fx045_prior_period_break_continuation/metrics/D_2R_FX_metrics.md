# continuation/D_2R_FX: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Continuation D 2R FX, NET |
| Trades (n) | 57174 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.9 |
| Avg holding (h) | 26 |
| Turnover (trades/yr) | 3009 |
| Win rate (%) | 43.37 |
| Avg win (R) | 0.8718 |
| Avg loss (R) | -0.7924 |
| Payoff ratio | 1.1 |
| Expectancy net (R/trade) | -0.07054 |
| Expectancy net (% equity/trade) | -0.07054 |
| Profit factor | 0.8428 |
| Total net (R) | -4033 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -89.62 |
| Annualised vol (%) | 85.32 |
| Sharpe, annualised from monthly | -2.456 |
| Sortino, annualised from monthly | -2.109 |
| Calmar / MAR | -0.8962 |
| Omega(0), daily | 0.6557 |
| Max drawdown (R) | -4045 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6875 |
| Ulcer index (%) | 98.23 |
| Time under water (%) | 99.74 |
| Skew, per trade | 0.6079 |
| Excess kurtosis, per trade | -0.5145 |
| Skew, monthly | 0.0744 |
| Excess kurtosis, monthly | -0.1845 |
| Tail ratio (p95/p5), daily | 0.9351 |
| VaR95, daily (%) | 8.421 |
| CVaR95, daily (%) | 10.85 |
| Worst day (%) | -25.49 |
| Worst month (%) | -82.68 |
| Positive months (%) | 24.24 |
| Positive years (%) | 5 |
| Mean monthly (R) | -17.7 |
| Newey-West t, monthly | -10.73 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-20.98, -14.44] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.08258, -0.05868] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.057e-21 |
| Deflated Sharpe | 7.741e-131 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.105 |
| DSR trials (n) | 1228 |
| DSR trials source | 4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: 1228 rows total, FX columns in PBO 360 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.034 |
| PBO configs (n) | 360 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 1.066 |
| Random-direction twin mean (R/trade) | -0.05713 |
| Real minus twin (R/trade) | -0.01341 |
| Twin Sharpe | -2.884 |
| Real minus twin Sharpe | 0.4289 |
| Expectancy gross (R/trade) | -0.00779 |
| Total gross (R) | -445.4 |
| Sharpe gross, annualised | -0.2795 |
| Win rate gross (%) | 45.51 |
| Profit factor gross | 0.9812 |
| Cost breakdown per trade (R) | mean_gross_R -0.00779; mean_spread_R 0.02836; mean_comm_R 0.01642; mean_swap_R 0.01798; mean_total_cost_R 0.06275; mean_net_R -0.07054 |
| Breakeven cost multiplier (x actual cost) | -0.1241 |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.05861 |
| Second half mean (R/trade) | -0.08162 |
| First half trades (n) | 27534 |
| Second half trades (n) | 29640 |
| First half Sharpe | -2.126 |
| Second half Sharpe | -2.781 |
| MAE median (R) | -0.7052 |
| MAE p10 (R) | -1.23 |
| MFE median (R) | 0.6487 |
| MFE p90 (R) | 1.868 |
| MFE median of losers (R) | 0.3279 |
| MAE median of winners (R) | -0.31 |
| n_months | 231 |
| Net R by year | 2007 -157.7; 2008 -188; 2009 -127.3; 2010 -80.71; 2011 -69.12; 2012 -268.1; 2013 -238.8; 2014 -297.4; 2015 -141.4; 2016 -166.2; 2017 -335.6; 2018 -223.1; 2019 -332.7; 2020 -72.83; 2021 -252.3; 2022 -226.5; 2023 -178.5; 2024 -311.1; 2025 -368.1 |
| ledger headline | FX D 2R: 07-16 -0.045, 17-25 -0.065 R/trade (continuation.out; RUNS.md #56) |
| label | pre-registered FX cell = confirmatory FAIL; variants EXPLORATORY |

Notes:
- risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Continuation D 2R FX, GROSS |
| Trades (n) | 57174 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.9 |
| Avg holding (h) | 26 |
| Turnover (trades/yr) | 3009 |
| Win rate (%) | 45.51 |
| Avg win (R) | 0.8949 |
| Avg loss (R) | -0.7622 |
| Payoff ratio | 1.174 |
| Expectancy net (R/trade) | -0.00779 |
| Expectancy net (% equity/trade) | -0.00779 |
| Profit factor | 0.9812 |
| Total net (R) | -445.4 |
| Total return (%) | -99.92 |
| CAGR at stated risk (%) | -31.39 |
| Annualised vol (%) | 83.76 |
| Sharpe, annualised from monthly | -0.2762 |
| Sortino, annualised from monthly | -0.3788 |
| Calmar / MAR | -0.3139 |
| Omega(0), daily | 0.9541 |
| Max drawdown (R) | -560.8 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 5214 |
| Ulcer index (%) | 93.6 |
| Time under water (%) | 99.44 |
| Skew, per trade | 0.6043 |
| Excess kurtosis, per trade | -0.538 |
| Skew, monthly | 0.2181 |
| Excess kurtosis, monthly | 0.003175 |
| Tail ratio (p95/p5), daily | 1.156 |
| VaR95, daily (%) | 7.586 |
| CVaR95, daily (%) | 9.973 |
| Worst day (%) | -23.33 |
| Worst month (%) | -63.39 |
| Positive months (%) | 45.89 |
| Positive years (%) | 30 |
| Mean monthly (R) | -1.964 |
| Newey-West t, monthly | -1.295 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-4.914, 0.9808] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.01988, 0.00417] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.1157 |
| Expectancy gross (R/trade) | -0.00779 |
| Total gross (R) | -445.4 |
| Sharpe gross, annualised | -0.2795 |
| Win rate gross (%) | 45.51 |
| Profit factor gross | 0.9812 |
| Cost breakdown per trade (R) | mean_gross_R -0.00779; mean_spread_R 0.02836; mean_comm_R 0.01642; mean_swap_R 0.01798; mean_total_cost_R 0; mean_net_R -0.00779 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.004303 |
| Second half mean (R/trade) | -0.01103 |
| First half trades (n) | 27534 |
| Second half trades (n) | 29640 |
| First half Sharpe | -0.214 |
| Second half Sharpe | -0.3298 |
| MAE median (R) | -0.7052 |
| MAE p10 (R) | -1.23 |
| MFE median (R) | 0.6487 |
| MFE p90 (R) | 1.868 |
| MFE median of losers (R) | 0.3172 |
| MAE median of winners (R) | -0.3185 |
| n_months | 231 |
| Net R by year | 2007 -8.895; 2008 -83.76; 2009 -22.24; 2010 48.76; 2011 70.26; 2012 -31.93; 2013 -54.65; 2014 -53.45; 2015 2.112; 2016 -6.985; 2017 -131.4; 2018 -6.72; 2019 -84.94; 2020 138.8; 2021 -4.095; 2022 -48.9; 2023 30.62; 2024 -67.16; 2025 -133.2 |
