# continuation/W_2R_FX: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W 2R FX, NET |
| Trades (n) | 12530 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.7 |
| Avg holding (h) | 125.2 |
| Turnover (trades/yr) | 659.5 |
| Win rate (%) | 42.97 |
| Avg win (R) | 0.9171 |
| Avg loss (R) | -0.8342 |
| Payoff ratio | 1.099 |
| Expectancy net (R/trade) | -0.08166 |
| Expectancy net (% equity/trade) | -0.08166 |
| Profit factor | 0.8283 |
| Total net (R) | -1023 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -43.55 |
| Annualised vol (%) | 38.4 |
| Sharpe, annualised from monthly | -1.396 |
| Sortino, annualised from monthly | -1.49 |
| Calmar / MAR | -0.4355 |
| Omega(0), daily | 0.7528 |
| Max drawdown (R) | -1037 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6554 |
| Ulcer index (%) | 89.9 |
| Time under water (%) | 99.27 |
| Skew, per trade | 0.6602 |
| Excess kurtosis, per trade | -0.7828 |
| Skew, monthly | 0.2604 |
| Excess kurtosis, monthly | -0.1182 |
| Tail ratio (p95/p5), daily | 1.071 |
| VaR95, daily (%) | 3.241 |
| CVaR95, daily (%) | 4.685 |
| Worst day (%) | -11.92 |
| Worst month (%) | -32.24 |
| Positive months (%) | 33.19 |
| Positive years (%) | 10 |
| Mean monthly (R) | -4.497 |
| Newey-West t, monthly | -5.908 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-6, -2.969] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1086, -0.05545] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.075e-08 |
| Deflated Sharpe | 8.716e-98 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.105 |
| DSR trials (n) | 1228 |
| DSR trials source | 4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: 1228 rows total, FX columns in PBO 360 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.034 |
| PBO configs (n) | 360 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 1.066 |
| Random-direction twin mean (R/trade) | -0.06732 |
| Real minus twin (R/trade) | -0.01434 |
| Twin Sharpe | -1.564 |
| Real minus twin Sharpe | 0.1673 |
| Expectancy gross (R/trade) | -0.01677 |
| Total gross (R) | -210.2 |
| Sharpe gross, annualised | -0.2889 |
| Win rate gross (%) | 45 |
| Profit factor gross | 0.9622 |
| Cost breakdown per trade (R) | mean_gross_R -0.01677; mean_spread_R 0.01412; mean_comm_R 0.007705; mean_swap_R 0.04307; mean_total_cost_R 0.06489; mean_net_R -0.08166 |
| Breakeven cost multiplier (x actual cost) | -0.2585 |
| Half split date | 2016-06-09 |
| First half mean (R/trade) | -0.06137 |
| Second half mean (R/trade) | -0.1005 |
| First half trades (n) | 6031 |
| Second half trades (n) | 6499 |
| First half Sharpe | -1.07 |
| Second half Sharpe | -1.712 |
| MAE median (R) | -0.7659 |
| MAE p10 (R) | -1.128 |
| MFE median (R) | 0.6854 |
| MFE p90 (R) | 1.923 |
| MFE median of losers (R) | 0.352 |
| MAE median of winners (R) | -0.3245 |
| n_months | 229 |
| Net R by year | 2007 -2.461; 2008 -34.52; 2009 -73.84; 2010 -31.41; 2011 17.42; 2012 -48.02; 2013 -74.84; 2014 -96.8; 2015 -7.242; 2016 -46.08; 2017 -83.6; 2018 -50.93; 2019 -61; 2020 -76.75; 2021 -81.11; 2022 -6.868; 2023 -127.9; 2024 -7.399; 2025 -131.9 |
| ledger headline | FX W 2R: 07-16 -0.056, 17-25 -0.092 R/trade (continuation.out; RUNS.md #56) |
| label | pre-registered FX cell = confirmatory FAIL; variants EXPLORATORY |

Notes:
- risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W 2R FX, GROSS |
| Trades (n) | 12530 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.7 |
| Avg holding (h) | 125.2 |
| Turnover (trades/yr) | 659.5 |
| Win rate (%) | 45 |
| Avg win (R) | 0.9485 |
| Avg loss (R) | -0.8068 |
| Payoff ratio | 1.176 |
| Expectancy net (R/trade) | -0.01677 |
| Expectancy net (% equity/trade) | -0.01677 |
| Profit factor | 0.9622 |
| Total net (R) | -210.2 |
| Total return (%) | -93.54 |
| CAGR at stated risk (%) | -13.43 |
| Annualised vol (%) | 38.58 |
| Sharpe, annualised from monthly | -0.2855 |
| Sortino, annualised from monthly | -0.3908 |
| Calmar / MAR | -0.1375 |
| Omega(0), daily | 0.9436 |
| Max drawdown (R) | -267.6 |
| Max drawdown (%) | -97.66 |
| Max drawdown duration (days) | 6554 |
| Ulcer index (%) | 74.02 |
| Time under water (%) | 98.93 |
| Skew, per trade | 0.637 |
| Excess kurtosis, per trade | -0.8247 |
| Skew, monthly | 0.2739 |
| Excess kurtosis, monthly | -0.08407 |
| Tail ratio (p95/p5), daily | 1.253 |
| VaR95, daily (%) | 3 |
| CVaR95, daily (%) | 3.983 |
| Worst day (%) | -11.45 |
| Worst month (%) | -28.62 |
| Positive months (%) | 45.85 |
| Positive years (%) | 35 |
| Mean monthly (R) | -0.9306 |
| Newey-West t, monthly | -1.229 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.367, 0.588] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.04397, 0.009612] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.1096 |
| Expectancy gross (R/trade) | -0.01677 |
| Total gross (R) | -210.2 |
| Sharpe gross, annualised | -0.2889 |
| Win rate gross (%) | 45 |
| Profit factor gross | 0.9622 |
| Cost breakdown per trade (R) | mean_gross_R -0.01677; mean_spread_R 0.01412; mean_comm_R 0.007705; mean_swap_R 0.04307; mean_total_cost_R 0; mean_net_R -0.01677 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-06-09 |
| First half mean (R/trade) | -0.005545 |
| Second half mean (R/trade) | -0.02719 |
| First half trades (n) | 6031 |
| Second half trades (n) | 6499 |
| First half Sharpe | -0.1214 |
| Second half Sharpe | -0.4371 |
| MAE median (R) | -0.7659 |
| MAE p10 (R) | -1.128 |
| MFE median (R) | 0.6854 |
| MFE p90 (R) | 1.923 |
| MFE median of losers (R) | 0.3416 |
| MAE median of winners (R) | -0.3309 |
| n_months | 229 |
| Net R by year | 2007 29.26; 2008 -10.28; 2009 -50.23; 2010 -2.126; 2011 48.92; 2012 1.105; 2013 -31.06; 2014 -41.18; 2015 24.79; 2016 -10.41; 2017 -38.23; 2018 -0.247; 2019 -5.551; 2020 -31.47; 2021 -22.2; 2022 35.46; 2023 -82.11; 2024 49.32; 2025 -75.93 |
