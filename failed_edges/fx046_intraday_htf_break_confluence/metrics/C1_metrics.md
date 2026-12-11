# intraday_confluence/C1: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C1 W-bias+PWH retest JUDGED (gold+crypto), NET |
| Trades (n) | 9716 |
| Start | 2011-01-24 |
| End | 2025-12-31 |
| Years | 14.93 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 32.87 |
| Avg holding (h) | 8.069 |
| Turnover (trades/yr) | 650.7 |
| Win rate (%) | 41.34 |
| Avg win (R) | 1.251 |
| Avg loss (R) | -0.8985 |
| Payoff ratio | 1.393 |
| Expectancy net (R/trade) | -0.009675 |
| Expectancy net (% equity/trade) | -0.009675 |
| Profit factor | 0.9816 |
| Total net (R) | -94 |
| Total return (%) | -80.28 |
| CAGR at stated risk (%) | -10.3 |
| Annualised vol (%) | 43.35 |
| Sharpe, annualised from monthly | -0.1446 |
| Sortino, annualised from monthly | -0.198 |
| Calmar / MAR | -0.1083 |
| Omega(0), daily | 0.9714 |
| Max drawdown (R) | -212.1 |
| Max drawdown (%) | -95.15 |
| Max drawdown duration (days) | 2344 |
| Ulcer index (%) | 53.01 |
| Time under water (%) | 98.11 |
| Skew, per trade | 0.6487 |
| Excess kurtosis, per trade | -1.16 |
| Skew, monthly | -0.0324 |
| Excess kurtosis, monthly | 3.637 |
| Tail ratio (p95/p5), daily | 1.113 |
| VaR95, daily (%) | 3.353 |
| CVaR95, daily (%) | 5.136 |
| Worst day (%) | -10.37 |
| Worst month (%) | -50.08 |
| Positive months (%) | 47.78 |
| Positive years (%) | 40 |
| Mean monthly (R) | -0.5222 |
| Newey-West t, monthly | -0.6237 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.145, 1.099] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.04287, 0.02554] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.2884 |
| Deflated Sharpe | 1.25e-19 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.6305 |
| DSR trials (n) | 748 |
| DSR trials source | 4 pre-registered cells (PREREGISTERED_intraday.md) + 744 variant rows here (incl. reported groups and twins) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.005 |
| PBO configs (n) | 656 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.019 |
| Random-direction twin mean (R/trade) | -0.06582 |
| Real minus twin (R/trade) | 0.05615 |
| Twin Sharpe | -1.291 |
| Real minus twin Sharpe | 1.146 |
| Expectancy gross (R/trade) | 0.05028 |
| Total gross (R) | 488.5 |
| Sharpe gross, annualised | 0.7563 |
| Win rate gross (%) | 42.38 |
| Profit factor gross | 1.102 |
| Cost breakdown per trade (R) | mean_gross_R 0.05028; mean_spread_R 0.01358; mean_comm_R 0.04637; mean_total_cost_R 0.05995; mean_net_R -0.009675 |
| Breakeven cost multiplier (x actual cost) | 0.8386 |
| Half split date | 2018-07-14 |
| First half mean (R/trade) | 0.009803 |
| Second half mean (R/trade) | -0.01219 |
| First half trades (n) | 1110 |
| Second half trades (n) | 8606 |
| First half Sharpe | 0.05806 |
| Second half Sharpe | -0.227 |
| MAE median (R) | -0.8822 |
| MAE p10 (R) | -1.342 |
| MFE median (R) | 0.787 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3875 |
| MAE median of winners (R) | -0.331 |
| n_months | 180 |
| pseudo_level_twin_mean_R | -0.04396 |
| Net R by year | 2011 13.52; 2012 -1.041; 2013 -26.52; 2014 -21.93; 2015 -4.97; 2016 13.68; 2017 5.086; 2018 72.75; 2019 -2.297; 2020 -74.14; 2021 63.89; 2022 2.564; 2023 -97.27; 2024 -36.04; 2025 -1.279 |
| ledger headline | JUDGED R/trade disc -0.008 val -0.014 (intraday.out; RUNS.md #57) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- risk 1% per trade (PRIOR); null_twin = random direction; pseudo_level_twin = randomly shifted levels (both prereg nulls); crypto fee 0.05%/side PRIOR in cost_comm_r

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Intraday C1 W-bias+PWH retest GROSS |
| Trades (n) | 9716 |
| Start | 2011-01-24 |
| End | 2025-12-31 |
| Years | 14.93 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 32.87 |
| Avg holding (h) | 8.069 |
| Turnover (trades/yr) | 650.7 |
| Win rate (%) | 42.38 |
| Avg win (R) | 1.278 |
| Avg loss (R) | -0.8609 |
| Payoff ratio | 1.485 |
| Expectancy net (R/trade) | 0.05028 |
| Expectancy net (% equity/trade) | 0.05028 |
| Profit factor | 1.102 |
| Total net (R) | 488.5 |
| Total return (%) | 6575 |
| CAGR at stated risk (%) | 32.49 |
| Annualised vol (%) | 43.06 |
| Sharpe, annualised from monthly | 0.7563 |
| Sortino, annualised from monthly | 1.363 |
| Calmar / MAR | 0.5305 |
| Omega(0), daily | 1.165 |
| Max drawdown (R) | -74.57 |
| Max drawdown (%) | -61.25 |
| Max drawdown duration (days) | 1387 |
| Ulcer index (%) | 21.88 |
| Time under water (%) | 91.95 |
| Skew, per trade | 0.6581 |
| Excess kurtosis, per trade | -1.154 |
| Skew, monthly | 0.5041 |
| Excess kurtosis, monthly | 3.459 |
| Tail ratio (p95/p5), daily | 1.25 |
| VaR95, daily (%) | 3.016 |
| CVaR95, daily (%) | 4.809 |
| Worst day (%) | -10 |
| Worst month (%) | -43.78 |
| Positive months (%) | 58.89 |
| Positive years (%) | 73.33 |
| Mean monthly (R) | 2.714 |
| Newey-West t, monthly | 3.213 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [1.125, 4.471] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.01704, 0.08538] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9986 |
| Expectancy gross (R/trade) | 0.05028 |
| Total gross (R) | 488.5 |
| Sharpe gross, annualised | 0.7563 |
| Win rate gross (%) | 42.38 |
| Profit factor gross | 1.102 |
| Cost breakdown per trade (R) | mean_gross_R 0.05028; mean_spread_R 0.01358; mean_comm_R 0.04637; mean_total_cost_R 0; mean_net_R 0.05028 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-14 |
| First half mean (R/trade) | 0.09876 |
| Second half mean (R/trade) | 0.04402 |
| First half trades (n) | 1110 |
| Second half trades (n) | 8606 |
| First half Sharpe | 0.8618 |
| Second half Sharpe | 0.8785 |
| MAE median (R) | -0.8822 |
| MAE p10 (R) | -1.342 |
| MFE median (R) | 0.787 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3834 |
| MAE median of winners (R) | -0.333 |
| n_months | 180 |
| Net R by year | 2011 24.42; 2012 8.019; 2013 -20.23; 2014 -7.327; 2015 4.408; 2016 26.79; 2017 25.45; 2018 107.4; 2019 47.35; 2020 -20.97; 2021 115.9; 2022 72.64; 2023 -12.45; 2024 41.09; 2025 75.98 |
