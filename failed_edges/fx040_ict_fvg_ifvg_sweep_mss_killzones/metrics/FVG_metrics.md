# ict/FVG: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT FVG H1, NET (duka-cost fallback) |
| Trades (n) | 72631 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.8 |
| Avg holding (h) | 18.66 |
| Turnover (trades/yr) | 3823 |
| Win rate (%) | 34.64 |
| Avg win (R) | 1.711 |
| Avg loss (R) | -1.092 |
| Payoff ratio | 1.567 |
| Expectancy net (R/trade) | -0.1212 |
| Expectancy net (% equity/trade) | -0.1212 |
| Profit factor | 0.8303 |
| Total net (R) | -8800 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -99.32 |
| Annualised vol (%) | 115.6 |
| Sharpe, annualised from monthly | -3.938 |
| Sortino, annualised from monthly | -2.625 |
| Calmar / MAR | -0.9932 |
| Omega(0), daily | 0.4962 |
| Max drawdown (R) | -8853 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6859 |
| Ulcer index (%) | 98.67 |
| Time under water (%) | 99.82 |
| Skew, per trade | 0.6436 |
| Excess kurtosis, per trade | -1.06 |
| Skew, monthly | -0.1219 |
| Excess kurtosis, monthly | -0.2742 |
| Tail ratio (p95/p5), daily | 0.7406 |
| VaR95, daily (%) | 12.18 |
| CVaR95, daily (%) | 15.21 |
| Worst day (%) | -37.57 |
| Worst month (%) | -132.1 |
| Positive months (%) | 14.66 |
| Positive years (%) | 0 |
| Mean monthly (R) | -38.59 |
| Newey-West t, monthly | -14.86 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-44.02, -33.17] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1333, -0.1091] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 5.707e-48 |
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
| Random-direction twin mean (R/trade) | -0.1267 |
| Real minus twin (R/trade) | 0.00554 |
| Twin Sharpe | -5.073 |
| Real minus twin Sharpe | 1.135 |
| Expectancy gross (R/trade) | -0.01271 |
| Total gross (R) | -922.8 |
| Sharpe gross, annualised | -0.4673 |
| Win rate gross (%) | 34.82 |
| Profit factor gross | 0.9802 |
| Cost breakdown per trade (R) | mean_gross_R -0.01271; mean_spread_R 0.07157; mean_comm_R 0.03688; mean_swap_R 0; mean_total_cost_R 0.1085; mean_net_R -0.1212 |
| Breakeven cost multiplier (x actual cost) | -0.1172 |
| Half split date | 2016-05-16 |
| First half mean (R/trade) | -0.09136 |
| Second half mean (R/trade) | -0.1476 |
| First half trades (n) | 34132 |
| Second half trades (n) | 38499 |
| First half Sharpe | -2.794 |
| Second half Sharpe | -5.641 |
| MAE median (R) | -1.071 |
| MAE p10 (R) | -1.717 |
| MFE median (R) | 0.9611 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.4763 |
| MAE median of winners (R) | -0.4062 |
| n_months | 232 |
| Net R by year | 2007 -267.8; 2008 -349; 2009 -264.5; 2010 -164.5; 2011 -191.2; 2012 -387.3; 2013 -460.7; 2014 -742.1; 2015 -213.7; 2016 -341.3; 2017 -502.6; 2018 -670; 2019 -622.3; 2020 -541.3; 2021 -586.3; 2022 -488.8; 2023 -641.5; 2024 -758.1; 2025 -605.6 |
| ledger headline | R/trade 07-16 -0.061, 17-25 -0.103 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT FVG H1, GROSS |
| Trades (n) | 72631 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.8 |
| Avg holding (h) | 18.66 |
| Turnover (trades/yr) | 3823 |
| Win rate (%) | 34.82 |
| Avg win (R) | 1.809 |
| Avg loss (R) | -0.986 |
| Payoff ratio | 1.834 |
| Expectancy net (R/trade) | -0.01271 |
| Expectancy net (% equity/trade) | -0.01271 |
| Profit factor | 0.9802 |
| Total net (R) | -922.8 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -56.97 |
| Annualised vol (%) | 102.9 |
| Sharpe, annualised from monthly | -0.4637 |
| Sortino, annualised from monthly | -0.5841 |
| Calmar / MAR | -0.5697 |
| Omega(0), daily | 0.9281 |
| Max drawdown (R) | -1039 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6859 |
| Ulcer index (%) | 97.19 |
| Time under water (%) | 99.6 |
| Skew, per trade | 0.662 |
| Excess kurtosis, per trade | -1.07 |
| Skew, monthly | -0.08995 |
| Excess kurtosis, monthly | -0.2561 |
| Tail ratio (p95/p5), daily | 1.063 |
| VaR95, daily (%) | 10.07 |
| CVaR95, daily (%) | 12.96 |
| Worst day (%) | -36.32 |
| Worst month (%) | -78.92 |
| Positive months (%) | 44.4 |
| Positive years (%) | 25 |
| Mean monthly (R) | -4.043 |
| Newey-West t, monthly | -2.102 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-7.729, -0.4227] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02482, -0.0006513] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.02074 |
| Expectancy gross (R/trade) | -0.01271 |
| Total gross (R) | -922.8 |
| Sharpe gross, annualised | -0.4673 |
| Win rate gross (%) | 34.82 |
| Profit factor gross | 0.9802 |
| Cost breakdown per trade (R) | mean_gross_R -0.01271; mean_spread_R 0.07157; mean_comm_R 0.03688; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.01271 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-16 |
| First half mean (R/trade) | -0.002885 |
| Second half mean (R/trade) | -0.02141 |
| First half trades (n) | 34132 |
| Second half trades (n) | 38499 |
| First half Sharpe | -0.1272 |
| Second half Sharpe | -0.8188 |
| MAE median (R) | -1.071 |
| MAE p10 (R) | -1.717 |
| MFE median (R) | 0.9611 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.4747 |
| MAE median of winners (R) | -0.4076 |
| n_months | 232 |
| Net R by year | 2007 -18.16; 2008 -154.7; 2009 -44.41; 2010 89.31; 2011 97.21; 2012 52.35; 2013 -45.54; 2014 -215.2; 2015 110.9; 2016 2.108; 2017 -49.79; 2018 -181.6; 2019 -35.84; 2020 -62.05; 2021 -11.32; 2022 -87.79; 2023 -181.3; 2024 -156.8; 2025 -29.33 |
