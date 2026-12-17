# intraday_confluence/C2: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C2 W-bias+PDH break JUDGED (gold+crypto), NET |
| Trades (n) | 10800 |
| Start | 2011-01-20 |
| End | 2025-12-31 |
| Years | 14.94 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 29.46 |
| Avg holding (h) | 7.528 |
| Turnover (trades/yr) | 722.7 |
| Win rate (%) | 40.3 |
| Avg win (R) | 1.164 |
| Avg loss (R) | -0.8265 |
| Payoff ratio | 1.408 |
| Expectancy net (R/trade) | -0.02455 |
| Expectancy net (% equity/trade) | -0.02455 |
| Profit factor | 0.9503 |
| Total net (R) | -265.1 |
| Total return (%) | -96.45 |
| CAGR at stated risk (%) | -20.02 |
| Annualised vol (%) | 44.48 |
| Sharpe, annualised from monthly | -0.3974 |
| Sortino, annualised from monthly | -0.4951 |
| Calmar / MAR | -0.2017 |
| Omega(0), daily | 0.9242 |
| Max drawdown (R) | -390.8 |
| Max drawdown (%) | -99.22 |
| Max drawdown duration (days) | 2878 |
| Ulcer index (%) | 58.87 |
| Time under water (%) | 99.46 |
| Skew, per trade | 0.7217 |
| Excess kurtosis, per trade | -0.9321 |
| Skew, monthly | -0.4398 |
| Excess kurtosis, monthly | 3.215 |
| Tail ratio (p95/p5), daily | 1.111 |
| VaR95, daily (%) | 3.789 |
| CVaR95, daily (%) | 5.856 |
| Worst day (%) | -12.39 |
| Worst month (%) | -54.45 |
| Positive months (%) | 46.11 |
| Positive years (%) | 40 |
| Mean monthly (R) | -1.473 |
| Newey-West t, monthly | -1.746 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-3.366, 0.2332] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.05484, 0.006703] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.05927 |
| Deflated Sharpe | 1.831e-24 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.6305 |
| DSR trials (n) | 748 |
| DSR trials source | 4 pre-registered cells (PREREGISTERED_intraday.md) + 744 variant rows here (incl. reported groups and twins) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.005 |
| PBO configs (n) | 656 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.019 |
| Random-direction twin mean (R/trade) | -0.04087 |
| Real minus twin (R/trade) | 0.01632 |
| Twin Sharpe | -0.9402 |
| Real minus twin Sharpe | 0.5428 |
| Expectancy gross (R/trade) | 0.02631 |
| Total gross (R) | 284.1 |
| Sharpe gross, annualised | 0.4241 |
| Win rate gross (%) | 41.26 |
| Profit factor gross | 1.057 |
| Cost breakdown per trade (R) | mean_gross_R 0.02631; mean_spread_R 0.009678; mean_comm_R 0.04118; mean_total_cost_R 0.05086; mean_net_R -0.02455 |
| Breakeven cost multiplier (x actual cost) | 0.5173 |
| Half split date | 2018-07-12 |
| First half mean (R/trade) | -0.0335 |
| Second half mean (R/trade) | -0.02336 |
| First half trades (n) | 1265 |
| Second half trades (n) | 9535 |
| First half Sharpe | -0.3627 |
| Second half Sharpe | -0.4978 |
| MAE median (R) | -0.7428 |
| MAE p10 (R) | -1.298 |
| MFE median (R) | 0.6428 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3186 |
| MAE median of winners (R) | -0.2658 |
| n_months | 180 |
| pseudo_level_twin_mean_R | -0.03028 |
| Net R by year | 2011 -23.57; 2012 8.784; 2013 -1.068; 2014 -24.67; 2015 4.338; 2016 -5.717; 2017 9.464; 2018 40.67; 2019 21.39; 2020 -38.5; 2021 -27.14; 2022 -106.6; 2023 -126.8; 2024 -1.371; 2025 5.709 |
| ledger headline | JUDGED R/trade disc -0.034 val +0.001 (intraday.out; RUNS.md #57) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- risk 1% per trade (PRIOR); null_twin = random direction; pseudo_level_twin = randomly shifted levels (both prereg nulls); crypto fee 0.05%/side PRIOR in cost_comm_r

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C2 W-bias+PDH break GROSS |
| Trades (n) | 10800 |
| Start | 2011-01-20 |
| End | 2025-12-31 |
| Years | 14.94 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 29.46 |
| Avg holding (h) | 7.528 |
| Turnover (trades/yr) | 722.7 |
| Win rate (%) | 41.26 |
| Avg win (R) | 1.184 |
| Avg loss (R) | -0.7951 |
| Payoff ratio | 1.49 |
| Expectancy net (R/trade) | 0.02631 |
| Expectancy net (% equity/trade) | 0.02631 |
| Profit factor | 1.057 |
| Total net (R) | 284.1 |
| Total return (%) | 763.5 |
| CAGR at stated risk (%) | 15.52 |
| Annualised vol (%) | 44.66 |
| Sharpe, annualised from monthly | 0.4241 |
| Sortino, annualised from monthly | 0.6698 |
| Calmar / MAR | 0.1788 |
| Omega(0), daily | 1.089 |
| Max drawdown (R) | -147.9 |
| Max drawdown (%) | -86.78 |
| Max drawdown duration (days) | 1439 |
| Ulcer index (%) | 38.45 |
| Time under water (%) | 95.58 |
| Skew, per trade | 0.7416 |
| Excess kurtosis, per trade | -0.9101 |
| Skew, monthly | 0.1787 |
| Excess kurtosis, monthly | 3.204 |
| Tail ratio (p95/p5), daily | 1.311 |
| VaR95, daily (%) | 3.525 |
| CVaR95, daily (%) | 5.509 |
| Worst day (%) | -12 |
| Worst month (%) | -48.76 |
| Positive months (%) | 56.67 |
| Positive years (%) | 73.33 |
| Mean monthly (R) | 1.578 |
| Newey-West t, monthly | 1.919 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.1189, 3.346] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.003769, 0.05781] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9495 |
| Expectancy gross (R/trade) | 0.02631 |
| Total gross (R) | 284.1 |
| Sharpe gross, annualised | 0.4241 |
| Win rate gross (%) | 41.26 |
| Profit factor gross | 1.057 |
| Cost breakdown per trade (R) | mean_gross_R 0.02631; mean_spread_R 0.009678; mean_comm_R 0.04118; mean_total_cost_R 0; mean_net_R 0.02631 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-12 |
| First half mean (R/trade) | 0.03151 |
| Second half mean (R/trade) | 0.02562 |
| First half trades (n) | 1265 |
| Second half trades (n) | 9535 |
| First half Sharpe | 0.4719 |
| Second half Sharpe | 0.5149 |
| MAE median (R) | -0.7428 |
| MAE p10 (R) | -1.298 |
| MFE median (R) | 0.6428 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3167 |
| MAE median of winners (R) | -0.2684 |
| n_months | 180 |
| Net R by year | 2011 -9.848; 2012 17.45; 2013 4.505; 2014 -15.02; 2015 12.11; 2016 2.832; 2017 25.91; 2018 70.08; 2019 64.92; 2020 16.07; 2021 22.66; 2022 -40.96; 2023 -43.42; 2024 74.74; 2025 82.1 |
