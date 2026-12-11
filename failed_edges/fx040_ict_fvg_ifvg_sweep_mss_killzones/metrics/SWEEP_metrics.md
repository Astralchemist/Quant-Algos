# ict/SWEEP: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT SWEEP H1, NET (duka-cost fallback) |
| Trades (n) | 66564 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 84.58 |
| Avg holding (h) | 6.784 |
| Turnover (trades/yr) | 3504 |
| Win rate (%) | 33.2 |
| Avg win (R) | 1.782 |
| Avg loss (R) | -1.177 |
| Payoff ratio | 1.514 |
| Expectancy net (R/trade) | -0.1946 |
| Expectancy net (% equity/trade) | -0.1946 |
| Profit factor | 0.7525 |
| Total net (R) | -1.295e+04 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -99.92 |
| Annualised vol (%) | 113 |
| Sharpe, annualised from monthly | -5.931 |
| Sortino, annualised from monthly | -2.998 |
| Calmar / MAR | -0.9992 |
| Omega(0), daily | 0.348 |
| Max drawdown (R) | -1.296e+04 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6984 |
| Ulcer index (%) | 99.45 |
| Time under water (%) | 99.92 |
| Skew, per trade | 0.689 |
| Excess kurtosis, per trade | -1.329 |
| Skew, monthly | 0.05604 |
| Excess kurtosis, monthly | -0.2239 |
| Tail ratio (p95/p5), daily | 0.6473 |
| VaR95, daily (%) | 12.25 |
| CVaR95, daily (%) | 14.59 |
| Worst day (%) | -25.21 |
| Worst month (%) | -133.4 |
| Positive months (%) | 3.879 |
| Positive years (%) | 5 |
| Mean monthly (R) | -56.85 |
| Newey-West t, monthly | -19.87 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-63.12, -50.49] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.2075, -0.182] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.1e-63 |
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
| Random-direction twin mean (R/trade) | -0.1921 |
| Real minus twin (R/trade) | -0.002541 |
| Twin Sharpe | -6.429 |
| Real minus twin Sharpe | 0.4976 |
| Expectancy gross (R/trade) | -0.01859 |
| Total gross (R) | -1238 |
| Sharpe gross, annualised | -0.682 |
| Win rate gross (%) | 33.24 |
| Profit factor gross | 0.9721 |
| Cost breakdown per trade (R) | mean_gross_R -0.01859; mean_spread_R 0.1038; mean_comm_R 0.07227; mean_swap_R 0; mean_total_cost_R 0.176; mean_net_R -0.1946 |
| Breakeven cost multiplier (x actual cost) | -0.1056 |
| Half split date | 2016-05-09 |
| First half mean (R/trade) | -0.1705 |
| Second half mean (R/trade) | -0.2171 |
| First half trades (n) | 32159 |
| Second half trades (n) | 34405 |
| First half Sharpe | -4.98 |
| Second half Sharpe | -7.381 |
| MAE median (R) | -1.159 |
| MAE p10 (R) | -2.494 |
| MFE median (R) | 0.797 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.1151 |
| MAE median of winners (R) | -0.4138 |
| n_months | 232 |
| Net R by year | 2007 -574.5; 2008 -392; 2009 -284.6; 2010 -497; 2011 -570.8; 2012 -1031; 2013 -750.7; 2014 -775.5; 2015 -374.6; 2016 -665.2; 2017 -812.8; 2018 -687; 2019 -740.3; 2020 -745.1; 2021 -832.6; 2022 -461.4; 2023 -868.6; 2024 -971.8; 2025 -925.3 |
| ledger headline | R/trade 07-16 -0.123, 17-25 -0.155 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT SWEEP H1, GROSS |
| Trades (n) | 66564 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 84.58 |
| Avg holding (h) | 6.784 |
| Turnover (trades/yr) | 3504 |
| Win rate (%) | 33.24 |
| Avg win (R) | 1.946 |
| Avg loss (R) | -0.9968 |
| Payoff ratio | 1.952 |
| Expectancy net (R/trade) | -0.01859 |
| Expectancy net (% equity/trade) | -0.01859 |
| Profit factor | 0.9721 |
| Total net (R) | -1238 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -62.91 |
| Annualised vol (%) | 95.2 |
| Sharpe, annualised from monthly | -0.6724 |
| Sortino, annualised from monthly | -0.8278 |
| Calmar / MAR | -0.6291 |
| Omega(0), daily | 0.9007 |
| Max drawdown (R) | -1315 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6984 |
| Ulcer index (%) | 97.08 |
| Time under water (%) | 99.92 |
| Skew, per trade | 0.7174 |
| Excess kurtosis, per trade | -1.364 |
| Skew, monthly | 0.1139 |
| Excess kurtosis, monthly | -0.2303 |
| Tail ratio (p95/p5), daily | 1.07 |
| VaR95, daily (%) | 9.568 |
| CVaR95, daily (%) | 11.67 |
| Worst day (%) | -22.04 |
| Worst month (%) | -79.16 |
| Positive months (%) | 43.1 |
| Positive years (%) | 30 |
| Mean monthly (R) | -5.454 |
| Newey-West t, monthly | -2.673 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-9.562, -1.436] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.03109, -0.006214] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.001898 |
| Expectancy gross (R/trade) | -0.01859 |
| Total gross (R) | -1238 |
| Sharpe gross, annualised | -0.682 |
| Win rate gross (%) | 33.24 |
| Profit factor gross | 0.9721 |
| Cost breakdown per trade (R) | mean_gross_R -0.01859; mean_spread_R 0.1038; mean_comm_R 0.07227; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.01859 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-09 |
| First half mean (R/trade) | -0.01798 |
| Second half mean (R/trade) | -0.01917 |
| First half trades (n) | 32159 |
| Second half trades (n) | 34405 |
| First half Sharpe | -0.5893 |
| Second half Sharpe | -0.7471 |
| MAE median (R) | -1.159 |
| MAE p10 (R) | -2.494 |
| MFE median (R) | 0.797 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.1144 |
| MAE median of winners (R) | -0.4141 |
| n_months | 232 |
| Net R by year | 2007 -106.8; 2008 -72.61; 2009 45.33; 2010 -67.71; 2011 -93.07; 2012 -239.2; 2013 -143.8; 2014 33.11; 2015 142.3; 2016 -145; 2017 -162.5; 2018 -4.556; 2019 93.21; 2020 -42.32; 2021 -41.91; 2022 119.6; 2023 -204.5; 2024 -162.2; 2025 -191.1 |
