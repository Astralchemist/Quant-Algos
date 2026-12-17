# intraday_confluence/C3: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C3 D-bias+PDH retest JUDGED (gold+crypto), NET |
| Trades (n) | 23722 |
| Start | 2011-01-10 |
| End | 2025-12-31 |
| Years | 14.97 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 48.77 |
| Avg holding (h) | 8.03 |
| Turnover (trades/yr) | 1584 |
| Win rate (%) | 39.14 |
| Avg win (R) | 1.195 |
| Avg loss (R) | -0.863 |
| Payoff ratio | 1.385 |
| Expectancy net (R/trade) | -0.05748 |
| Expectancy net (% equity/trade) | -0.05748 |
| Profit factor | 0.8906 |
| Total net (R) | -1364 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -63.71 |
| Annualised vol (%) | 69.14 |
| Sharpe, annualised from monthly | -1.315 |
| Sortino, annualised from monthly | -1.326 |
| Calmar / MAR | -0.6371 |
| Omega(0), daily | 0.8164 |
| Max drawdown (R) | -1371 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 5468 |
| Ulcer index (%) | 87.52 |
| Time under water (%) | 99.98 |
| Skew, per trade | 0.7428 |
| Excess kurtosis, per trade | -0.9494 |
| Skew, monthly | -0.9949 |
| Excess kurtosis, monthly | 1.478 |
| Tail ratio (p95/p5), daily | 1.132 |
| VaR95, daily (%) | 7.021 |
| CVaR95, daily (%) | 9.302 |
| Worst day (%) | -20.32 |
| Worst month (%) | -72.08 |
| Positive months (%) | 36.11 |
| Positive years (%) | 0 |
| Mean monthly (R) | -7.575 |
| Newey-West t, monthly | -4.627 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-10.97, -4.342] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.08015, -0.03427] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 2.139e-09 |
| Deflated Sharpe | 2.321e-55 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.6305 |
| DSR trials (n) | 748 |
| DSR trials source | 4 pre-registered cells (PREREGISTERED_intraday.md) + 744 variant rows here (incl. reported groups and twins) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.005 |
| PBO configs (n) | 656 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.019 |
| Random-direction twin mean (R/trade) | -0.04817 |
| Real minus twin (R/trade) | -0.009308 |
| Twin Sharpe | -1.856 |
| Real minus twin Sharpe | 0.5411 |
| Expectancy gross (R/trade) | 0.0004208 |
| Total gross (R) | 9.983 |
| Sharpe gross, annualised | 0.01015 |
| Win rate gross (%) | 40.43 |
| Profit factor gross | 1.001 |
| Cost breakdown per trade (R) | mean_gross_R 0.0004208; mean_spread_R 0.01153; mean_comm_R 0.04637; mean_total_cost_R 0.0579; mean_net_R -0.05748 |
| Breakeven cost multiplier (x actual cost) | 0.007268 |
| Half split date | 2018-07-07 |
| First half mean (R/trade) | -0.09926 |
| Second half mean (R/trade) | -0.05219 |
| First half trades (n) | 2666 |
| Second half trades (n) | 21056 |
| First half Sharpe | -1.515 |
| Second half Sharpe | -1.606 |
| MAE median (R) | -0.8553 |
| MAE p10 (R) | -1.296 |
| MFE median (R) | 0.6966 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3478 |
| MAE median of winners (R) | -0.3222 |
| n_months | 180 |
| pseudo_level_twin_mean_R | -0.06828 |
| Net R by year | 2011 -55.26; 2012 -41.14; 2013 -24.13; 2014 -17.6; 2015 -6.054; 2016 -9.181; 2017 -21.73; 2018 -86.22; 2019 -109.9; 2020 -79.88; 2021 -247.9; 2022 -199.7; 2023 -325.9; 2024 -91; 2025 -48.03 |
| ledger headline | JUDGED R/trade disc -0.071 val -0.021 (intraday.out; RUNS.md #57) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- risk 1% per trade (PRIOR); null_twin = random direction; pseudo_level_twin = randomly shifted levels (both prereg nulls); crypto fee 0.05%/side PRIOR in cost_comm_r

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C3 D-bias+PDH retest GROSS |
| Trades (n) | 23722 |
| Start | 2011-01-10 |
| End | 2025-12-31 |
| Years | 14.97 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 48.77 |
| Avg holding (h) | 8.03 |
| Turnover (trades/yr) | 1584 |
| Win rate (%) | 40.43 |
| Avg win (R) | 1.213 |
| Avg loss (R) | -0.8314 |
| Payoff ratio | 1.459 |
| Expectancy net (R/trade) | 0.0004208 |
| Expectancy net (% equity/trade) | 0.0004208 |
| Profit factor | 1.001 |
| Total net (R) | 9.983 |
| Total return (%) | -76.28 |
| CAGR at stated risk (%) | -9.162 |
| Annualised vol (%) | 65.6 |
| Sharpe, annualised from monthly | 0.01015 |
| Sortino, annualised from monthly | 0.01388 |
| Calmar / MAR | -0.09182 |
| Omega(0), daily | 1.002 |
| Max drawdown (R) | -368.5 |
| Max drawdown (%) | -99.78 |
| Max drawdown duration (days) | 2135 |
| Ulcer index (%) | 63.4 |
| Time under water (%) | 98.87 |
| Skew, per trade | 0.7514 |
| Excess kurtosis, per trade | -0.9395 |
| Skew, monthly | -0.3176 |
| Excess kurtosis, monthly | 1.542 |
| Tail ratio (p95/p5), daily | 1.29 |
| VaR95, daily (%) | 6.403 |
| CVaR95, daily (%) | 8.707 |
| Worst day (%) | -19 |
| Worst month (%) | -64.67 |
| Positive months (%) | 53.33 |
| Positive years (%) | 53.33 |
| Mean monthly (R) | 0.05546 |
| Newey-West t, monthly | 0.03909 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.595, 2.963] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.0222, 0.02375] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.5156 |
| Expectancy gross (R/trade) | 0.0004208 |
| Total gross (R) | 9.983 |
| Sharpe gross, annualised | 0.01015 |
| Win rate gross (%) | 40.43 |
| Profit factor gross | 1.001 |
| Cost breakdown per trade (R) | mean_gross_R 0.0004208; mean_spread_R 0.01153; mean_comm_R 0.04637; mean_total_cost_R 0; mean_net_R 0.0004208 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-07 |
| First half mean (R/trade) | -0.01865 |
| Second half mean (R/trade) | 0.002836 |
| First half trades (n) | 2666 |
| Second half trades (n) | 21056 |
| First half Sharpe | -0.23 |
| Second half Sharpe | 0.06646 |
| MAE median (R) | -0.8553 |
| MAE p10 (R) | -1.296 |
| MFE median (R) | 0.6966 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3411 |
| MAE median of winners (R) | -0.3259 |
| n_months | 180 |
| Net R by year | 2011 -23.93; 2012 -13; 2013 -6.161; 2014 4.102; 2015 18.04; 2016 12.31; 2017 13.12; 2018 -3.44; 2019 3.908; 2020 50.88; 2021 -126.7; 2022 -38.31; 2023 -119.4; 2024 99.4; 2025 139.2 |
