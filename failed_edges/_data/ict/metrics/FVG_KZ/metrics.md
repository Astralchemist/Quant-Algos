# ict/FVG_KZ: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT FVG_KZ H1, NET (duka-cost fallback) |
| Trades (n) | 31736 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 90.86 |
| Avg holding (h) | 15.19 |
| Turnover (trades/yr) | 1670 |
| Win rate (%) | 34.25 |
| Avg win (R) | 1.754 |
| Avg loss (R) | -1.078 |
| Payoff ratio | 1.628 |
| Expectancy net (R/trade) | -0.108 |
| Expectancy net (% equity/trade) | -0.108 |
| Profit factor | 0.8476 |
| Total net (R) | -3427 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -85.94 |
| Annualised vol (%) | 71.47 |
| Sharpe, annualised from monthly | -2.513 |
| Sortino, annualised from monthly | -2.142 |
| Calmar / MAR | -0.8594 |
| Omega(0), daily | 0.6523 |
| Max drawdown (R) | -3471 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6845 |
| Ulcer index (%) | 96.65 |
| Time under water (%) | 99.76 |
| Skew, per trade | 0.7009 |
| Excess kurtosis, per trade | -1.367 |
| Skew, monthly | 0.09485 |
| Excess kurtosis, monthly | 0.04975 |
| Tail ratio (p95/p5), daily | 0.8569 |
| VaR95, daily (%) | 7.213 |
| CVaR95, daily (%) | 9.185 |
| Worst day (%) | -19.8 |
| Worst month (%) | -64.73 |
| Positive months (%) | 22.71 |
| Positive years (%) | 5 |
| Mean monthly (R) | -15.04 |
| Newey-West t, monthly | -11.37 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-17.54, -12.42] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1256, -0.0903] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.44e-21 |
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
| Random-direction twin mean (R/trade) | -0.1203 |
| Real minus twin (R/trade) | 0.0123 |
| Twin Sharpe | -3.458 |
| Real minus twin Sharpe | 0.9452 |
| Expectancy gross (R/trade) | -0.01524 |
| Total gross (R) | -483.6 |
| Sharpe gross, annualised | -0.3718 |
| Win rate gross (%) | 34.39 |
| Profit factor gross | 0.9765 |
| Cost breakdown per trade (R) | mean_gross_R -0.01524; mean_spread_R 0.05384; mean_comm_R 0.0389; mean_swap_R 0; mean_total_cost_R 0.09274; mean_net_R -0.108 |
| Breakeven cost multiplier (x actual cost) | -0.1643 |
| Half split date | 2016-06-06 |
| First half mean (R/trade) | -0.08651 |
| Second half mean (R/trade) | -0.1263 |
| First half trades (n) | 14596 |
| Second half trades (n) | 17140 |
| First half Sharpe | -1.841 |
| Second half Sharpe | -3.295 |
| MAE median (R) | -1.083 |
| MAE p10 (R) | -1.822 |
| MFE median (R) | 0.9232 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.4186 |
| MAE median of winners (R) | -0.3989 |
| n_months | 229 |
| Net R by year | 2007 -62.64; 2008 -84.09; 2009 -67.38; 2010 -32.51; 2011 -108.8; 2012 -209.6; 2013 -163.7; 2014 -277.1; 2015 -173.9; 2016 -191.6; 2017 -210.8; 2018 -254.6; 2019 -276.4; 2020 -214.1; 2021 -161.2; 2022 -261; 2023 -170.4; 2024 -327.7; 2025 -181.2 |
| ledger headline | R/trade 07-16 -0.066, 17-25 -0.094 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT FVG_KZ H1, GROSS |
| Trades (n) | 31736 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 90.86 |
| Avg holding (h) | 15.19 |
| Turnover (trades/yr) | 1670 |
| Win rate (%) | 34.39 |
| Avg win (R) | 1.837 |
| Avg loss (R) | -0.9862 |
| Payoff ratio | 1.863 |
| Expectancy net (R/trade) | -0.01524 |
| Expectancy net (% equity/trade) | -0.01524 |
| Profit factor | 0.9765 |
| Total net (R) | -483.6 |
| Total return (%) | -99.96 |
| CAGR at stated risk (%) | -33.71 |
| Annualised vol (%) | 68.59 |
| Sharpe, annualised from monthly | -0.3694 |
| Sortino, annualised from monthly | -0.4847 |
| Calmar / MAR | -0.3371 |
| Omega(0), daily | 0.9405 |
| Max drawdown (R) | -616.5 |
| Max drawdown (%) | -99.99 |
| Max drawdown duration (days) | 5350 |
| Ulcer index (%) | 87.6 |
| Time under water (%) | 99.17 |
| Skew, per trade | 0.7097 |
| Excess kurtosis, per trade | -1.364 |
| Skew, monthly | 0.0849 |
| Excess kurtosis, monthly | -0.2246 |
| Tail ratio (p95/p5), daily | 1.094 |
| VaR95, daily (%) | 6.09 |
| CVaR95, daily (%) | 8.223 |
| Worst day (%) | -18 |
| Worst month (%) | -48.65 |
| Positive months (%) | 45.85 |
| Positive years (%) | 40 |
| Mean monthly (R) | -2.13 |
| Newey-West t, monthly | -1.852 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-4.104, -0.09872] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.03268, 0.002506] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.05489 |
| Expectancy gross (R/trade) | -0.01524 |
| Total gross (R) | -483.6 |
| Sharpe gross, annualised | -0.3718 |
| Win rate gross (%) | 34.39 |
| Profit factor gross | 0.9765 |
| Cost breakdown per trade (R) | mean_gross_R -0.01524; mean_spread_R 0.05384; mean_comm_R 0.0389; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.01524 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-06-06 |
| First half mean (R/trade) | -0.01 |
| Second half mean (R/trade) | -0.01969 |
| First half trades (n) | 14596 |
| Second half trades (n) | 17140 |
| First half Sharpe | -0.2211 |
| Second half Sharpe | -0.515 |
| MAE median (R) | -1.083 |
| MAE p10 (R) | -1.822 |
| MFE median (R) | 0.9232 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.4165 |
| MAE median of winners (R) | -0.4008 |
| n_months | 229 |
| Net R by year | 2007 17.02; 2008 -19.28; 2009 5.207; 2010 58.64; 2011 -6.546; 2012 -48.46; 2013 1.941; 2014 -78.37; 2015 -42.39; 2016 -65.47; 2017 -41.6; 2018 -70.79; 2019 -49.24; 2020 -40.4; 2021 64.87; 2022 -107.9; 2023 20.65; 2024 -97.3; 2025 13.83 |
