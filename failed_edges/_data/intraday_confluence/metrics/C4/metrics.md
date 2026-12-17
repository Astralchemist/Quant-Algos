# intraday_confluence/C4: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C4 PDH break (no HTF) JUDGED (gold+crypto), NET |
| Trades (n) | 26615 |
| Start | 2011-01-10 |
| End | 2025-12-31 |
| Years | 14.97 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 52.64 |
| Avg holding (h) | 7.862 |
| Turnover (trades/yr) | 1777 |
| Win rate (%) | 39.45 |
| Avg win (R) | 1.271 |
| Avg loss (R) | -0.8916 |
| Payoff ratio | 1.426 |
| Expectancy net (R/trade) | -0.03829 |
| Expectancy net (% equity/trade) | -0.03829 |
| Profit factor | 0.9291 |
| Total net (R) | -1019 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -55.28 |
| Annualised vol (%) | 78.09 |
| Sharpe, annualised from monthly | -0.87 |
| Sortino, annualised from monthly | -0.9614 |
| Calmar / MAR | -0.5528 |
| Omega(0), daily | 0.8758 |
| Max drawdown (R) | -1145 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 5459 |
| Ulcer index (%) | 82.29 |
| Time under water (%) | 99.96 |
| Skew, per trade | 0.7026 |
| Excess kurtosis, per trade | -1.091 |
| Skew, monthly | -0.7327 |
| Excess kurtosis, monthly | 1.286 |
| Tail ratio (p95/p5), daily | 1.213 |
| VaR95, daily (%) | 7.632 |
| CVaR95, daily (%) | 10.17 |
| Worst day (%) | -21.42 |
| Worst month (%) | -85.8 |
| Positive months (%) | 41.11 |
| Positive years (%) | 26.67 |
| Mean monthly (R) | -5.661 |
| Newey-West t, monthly | -2.896 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-10.02, -1.685] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.06048, -0.01529] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.000155 |
| Deflated Sharpe | 4.806e-37 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.6305 |
| DSR trials (n) | 748 |
| DSR trials source | 4 pre-registered cells (PREREGISTERED_intraday.md) + 744 variant rows here (incl. reported groups and twins) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.005 |
| PBO configs (n) | 656 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.019 |
| Random-direction twin mean (R/trade) | -0.04265 |
| Real minus twin (R/trade) | 0.004365 |
| Twin Sharpe | -1.396 |
| Real minus twin Sharpe | 0.5264 |
| Expectancy gross (R/trade) | 0.02156 |
| Total gross (R) | 573.8 |
| Sharpe gross, annualised | 0.5137 |
| Win rate gross (%) | 40.48 |
| Profit factor gross | 1.043 |
| Cost breakdown per trade (R) | mean_gross_R 0.02156; mean_spread_R 0.01188; mean_comm_R 0.04797; mean_total_cost_R 0.05985; mean_net_R -0.03829 |
| Breakeven cost multiplier (x actual cost) | 0.3603 |
| Half split date | 2018-07-07 |
| First half mean (R/trade) | -0.0468 |
| Second half mean (R/trade) | -0.0372 |
| First half trades (n) | 3030 |
| Second half trades (n) | 23585 |
| First half Sharpe | -0.7017 |
| Second half Sharpe | -1.119 |
| MAE median (R) | -0.8996 |
| MAE p10 (R) | -1.309 |
| MFE median (R) | 0.7535 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3699 |
| MAE median of winners (R) | -0.3144 |
| n_months | 180 |
| pseudo_level_twin_mean_R | -0.03958 |
| Net R by year | 2011 -55.23; 2012 -50.28; 2013 0.3582; 2014 -6.212; 2015 -1.301; 2016 -9.664; 2017 20.56; 2018 18.04; 2019 -42.16; 2020 -34.83; 2021 -172.4; 2022 -275.4; 2023 -406.5; 2024 -31.89; 2025 27.81 |
| ledger headline | JUDGED R/trade disc -0.052 val -0.001 (intraday.out; RUNS.md #57) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- risk 1% per trade (PRIOR); null_twin = random direction; pseudo_level_twin = randomly shifted levels (both prereg nulls); crypto fee 0.05%/side PRIOR in cost_comm_r

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C4 PDH break (no HTF) GROSS |
| Trades (n) | 26615 |
| Start | 2011-01-10 |
| End | 2025-12-31 |
| Years | 14.97 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 52.64 |
| Avg holding (h) | 7.862 |
| Turnover (trades/yr) | 1777 |
| Win rate (%) | 40.48 |
| Avg win (R) | 1.297 |
| Avg loss (R) | -0.8548 |
| Payoff ratio | 1.517 |
| Expectancy net (R/trade) | 0.02156 |
| Expectancy net (% equity/trade) | 0.02156 |
| Profit factor | 1.043 |
| Total net (R) | 573.8 |
| Total return (%) | 4764 |
| CAGR at stated risk (%) | 29.62 |
| Annualised vol (%) | 74.47 |
| Sharpe, annualised from monthly | 0.5137 |
| Sortino, annualised from monthly | 0.8338 |
| Calmar / MAR | 0.2967 |
| Omega(0), daily | 1.079 |
| Max drawdown (R) | -358.3 |
| Max drawdown (%) | -99.84 |
| Max drawdown duration (days) | 1446 |
| Ulcer index (%) | 57.93 |
| Time under water (%) | 95.04 |
| Skew, per trade | 0.711 |
| Excess kurtosis, per trade | -1.083 |
| Skew, monthly | 0.1198 |
| Excess kurtosis, monthly | 1.217 |
| Tail ratio (p95/p5), daily | 1.407 |
| VaR95, daily (%) | 7.029 |
| CVaR95, daily (%) | 9.489 |
| Worst day (%) | -20 |
| Worst month (%) | -62.26 |
| Positive months (%) | 58.89 |
| Positive years (%) | 66.67 |
| Mean monthly (R) | 3.188 |
| Newey-West t, monthly | 1.794 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.4198, 7.046] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.0006462, 0.04439] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9764 |
| Expectancy gross (R/trade) | 0.02156 |
| Total gross (R) | 573.8 |
| Sharpe gross, annualised | 0.5137 |
| Win rate gross (%) | 40.48 |
| Profit factor gross | 1.043 |
| Cost breakdown per trade (R) | mean_gross_R 0.02156; mean_spread_R 0.01188; mean_comm_R 0.04797; mean_total_cost_R 0; mean_net_R 0.02156 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-07 |
| First half mean (R/trade) | 0.03416 |
| Second half mean (R/trade) | 0.01994 |
| First half trades (n) | 3030 |
| Second half trades (n) | 23585 |
| First half Sharpe | 0.6314 |
| Second half Sharpe | 0.5993 |
| MAE median (R) | -0.8996 |
| MAE p10 (R) | -1.309 |
| MFE median (R) | 0.7535 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3668 |
| MAE median of winners (R) | -0.3208 |
| n_months | 180 |
| Net R by year | 2011 -21.02; 2012 -19.79; 2013 21.07; 2014 20.57; 2015 26.41; 2016 15.46; 2017 60.22; 2018 113.1; 2019 91.63; 2020 118.5; 2021 -31.09; 2022 -89.72; 2023 -164.1; 2024 188.1; 2025 244.5 |
