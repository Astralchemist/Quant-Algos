# ict/IFVG_KZ: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT IFVG_KZ H1, NET (duka-cost fallback) |
| Trades (n) | 26861 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 75.98 |
| Avg holding (h) | 9.979 |
| Turnover (trades/yr) | 1414 |
| Win rate (%) | 34.14 |
| Avg win (R) | 1.752 |
| Avg loss (R) | -1.14 |
| Payoff ratio | 1.537 |
| Expectancy net (R/trade) | -0.1526 |
| Expectancy net (% equity/trade) | -0.1526 |
| Profit factor | 0.7968 |
| Total net (R) | -4099 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -89.94 |
| Annualised vol (%) | 62.14 |
| Sharpe, annualised from monthly | -3.442 |
| Sortino, annualised from monthly | -2.492 |
| Calmar / MAR | -0.8994 |
| Omega(0), daily | 0.5572 |
| Max drawdown (R) | -4127 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6812 |
| Ulcer index (%) | 94.26 |
| Time under water (%) | 99.66 |
| Skew, per trade | 0.6802 |
| Excess kurtosis, per trade | -1.39 |
| Skew, monthly | -0.03217 |
| Excess kurtosis, monthly | 0.05273 |
| Tail ratio (p95/p5), daily | 0.7929 |
| VaR95, daily (%) | 6.74 |
| CVaR95, daily (%) | 8.566 |
| Worst day (%) | -17.3 |
| Worst month (%) | -68.3 |
| Positive months (%) | 17.39 |
| Positive years (%) | 5 |
| Mean monthly (R) | -17.99 |
| Newey-West t, monthly | -11.89 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-21.31, -14.63] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1703, -0.1345] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.66e-35 |
| Deflated Sharpe | 0 |
| DSR benchmark SR0 (monthly, non-ann.) | 2.548 |
| DSR trials (n) | 1158 |
| DSR trials source | 6 pre-registered H1 cells + 6 M5 cells (PREREGISTERED_ict.md) + variants here: 1152 H1 rows total (reruns/ict/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 1002 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 5.654 |
| Random-direction twin mean (R/trade) | -0.1652 |
| Real minus twin (R/trade) | 0.01257 |
| Twin Sharpe | -4.267 |
| Real minus twin Sharpe | 0.8254 |
| Expectancy gross (R/trade) | -0.005903 |
| Total gross (R) | -158.6 |
| Sharpe gross, annualised | -0.1593 |
| Win rate gross (%) | 34.21 |
| Profit factor gross | 0.9909 |
| Cost breakdown per trade (R) | mean_gross_R -0.005903; mean_spread_R 0.08502; mean_comm_R 0.06167; mean_swap_R 0; mean_total_cost_R 0.1467; mean_net_R -0.1526 |
| Breakeven cost multiplier (x actual cost) | -0.04024 |
| Half split date | 2016-05-19 |
| First half mean (R/trade) | -0.1081 |
| Second half mean (R/trade) | -0.1909 |
| First half trades (n) | 12429 |
| Second half trades (n) | 14432 |
| First half Sharpe | -2.547 |
| Second half Sharpe | -4.622 |
| MAE median (R) | -1.123 |
| MAE p10 (R) | -2.27 |
| MFE median (R) | 0.8569 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.2508 |
| MAE median of winners (R) | -0.4092 |
| n_months | 230 |
| Net R by year | 2007 -47.9; 2008 -71.3; 2009 -2.028; 2010 -57.58; 2011 -137.2; 2012 -227.1; 2013 -188.1; 2014 -297.3; 2015 -201.2; 2016 -262.5; 2017 -263.7; 2018 -280.6; 2019 -268.8; 2020 -146.6; 2021 -317.3; 2022 -210.1; 2023 -299.6; 2024 -445.9; 2025 -377.9 |
| ledger headline | R/trade 07-16 -0.077, 17-25 -0.139 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT IFVG_KZ H1, GROSS |
| Trades (n) | 26861 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 75.98 |
| Avg holding (h) | 9.979 |
| Turnover (trades/yr) | 1414 |
| Win rate (%) | 34.21 |
| Avg win (R) | 1.888 |
| Avg loss (R) | -0.9907 |
| Payoff ratio | 1.906 |
| Expectancy net (R/trade) | -0.005903 |
| Expectancy net (% equity/trade) | -0.005903 |
| Profit factor | 0.9909 |
| Total net (R) | -158.6 |
| Total return (%) | -98.43 |
| CAGR at stated risk (%) | -19.65 |
| Annualised vol (%) | 53.48 |
| Sharpe, annualised from monthly | -0.1547 |
| Sortino, annualised from monthly | -0.2168 |
| Calmar / MAR | -0.1967 |
| Omega(0), daily | 0.9768 |
| Max drawdown (R) | -486.2 |
| Max drawdown (%) | -99.92 |
| Max drawdown duration (days) | 4416 |
| Ulcer index (%) | 75.54 |
| Time under water (%) | 96.75 |
| Skew, per trade | 0.7034 |
| Excess kurtosis, per trade | -1.404 |
| Skew, monthly | 0.1795 |
| Excess kurtosis, monthly | 0.1845 |
| Tail ratio (p95/p5), daily | 1.022 |
| VaR95, daily (%) | 5.332 |
| CVaR95, daily (%) | 7.142 |
| Worst day (%) | -13 |
| Worst month (%) | -44.06 |
| Positive months (%) | 48.26 |
| Positive years (%) | 45 |
| Mean monthly (R) | -0.713 |
| Newey-West t, monthly | -0.6678 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.84, 1.365] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02333, 0.01181] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.2506 |
| Expectancy gross (R/trade) | -0.005903 |
| Total gross (R) | -158.6 |
| Sharpe gross, annualised | -0.1593 |
| Win rate gross (%) | 34.21 |
| Profit factor gross | 0.9909 |
| Cost breakdown per trade (R) | mean_gross_R -0.005903; mean_spread_R 0.08502; mean_comm_R 0.06167; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.005903 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-19 |
| First half mean (R/trade) | 0.0122 |
| Second half mean (R/trade) | -0.02149 |
| First half trades (n) | 12429 |
| Second half trades (n) | 14432 |
| First half Sharpe | 0.2976 |
| Second half Sharpe | -0.545 |
| MAE median (R) | -1.123 |
| MAE p10 (R) | -2.27 |
| MFE median (R) | 0.8569 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.2499 |
| MAE median of winners (R) | -0.4104 |
| n_months | 230 |
| Net R by year | 2007 71.38; 2008 22.35; 2009 90.27; 2010 74.36; 2011 15.95; 2012 -13.66; 2013 16.5; 2014 -43.2; 2015 -31.48; 2016 -95.92; 2017 -32.97; 2018 -35.68; 2019 25.57; 2020 76.48; 2021 -13.61; 2022 -10.18; 2023 -56.89; 2024 -134.1; 2025 -87.74 |
