# ict/IFVG: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT IFVG H1, NET (duka-cost fallback) |
| Trades (n) | 74691 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 99.8 |
| Avg holding (h) | 12.82 |
| Turnover (trades/yr) | 3932 |
| Win rate (%) | 33.23 |
| Avg win (R) | 1.718 |
| Avg loss (R) | -1.167 |
| Payoff ratio | 1.472 |
| Expectancy net (R/trade) | -0.2084 |
| Expectancy net (% equity/trade) | -0.2084 |
| Profit factor | 0.7326 |
| Total net (R) | -1.556e+04 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -99.98 |
| Annualised vol (%) | 122.1 |
| Sharpe, annualised from monthly | -6.65 |
| Sortino, annualised from monthly | -3.075 |
| Calmar / MAR | -0.9998 |
| Omega(0), daily | 0.2823 |
| Max drawdown (R) | -1.557e+04 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6936 |
| Ulcer index (%) | 99.16 |
| Time under water (%) | 99.92 |
| Skew, per trade | 0.6599 |
| Excess kurtosis, per trade | -1.175 |
| Skew, monthly | -0.2513 |
| Excess kurtosis, monthly | 0.2285 |
| Tail ratio (p95/p5), daily | 0.5317 |
| VaR95, daily (%) | 13.74 |
| CVaR95, daily (%) | 16.97 |
| Worst day (%) | -32.76 |
| Worst month (%) | -168.9 |
| Positive months (%) | 3.913 |
| Positive years (%) | 5 |
| Mean monthly (R) | -68.28 |
| Newey-West t, monthly | -22.17 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-74.89, -61.53] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.2198, -0.1968] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.142e-73 |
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
| Random-direction twin mean (R/trade) | -0.2068 |
| Real minus twin (R/trade) | -0.001568 |
| Twin Sharpe | -7.677 |
| Real minus twin Sharpe | 1.027 |
| Expectancy gross (R/trade) | -0.03719 |
| Total gross (R) | -2778 |
| Sharpe gross, annualised | -1.53 |
| Win rate gross (%) | 33.36 |
| Profit factor gross | 0.9438 |
| Cost breakdown per trade (R) | mean_gross_R -0.03719; mean_spread_R 0.1118; mean_comm_R 0.05944; mean_swap_R 0; mean_total_cost_R 0.1712; mean_net_R -0.2084 |
| Breakeven cost multiplier (x actual cost) | -0.2172 |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.1748 |
| Second half mean (R/trade) | -0.2384 |
| First half trades (n) | 35253 |
| Second half trades (n) | 39438 |
| First half Sharpe | -6.148 |
| Second half Sharpe | -8.163 |
| MAE median (R) | -1.107 |
| MAE p10 (R) | -2.033 |
| MFE median (R) | 0.878 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3652 |
| MAE median of winners (R) | -0.4197 |
| n_months | 230 |
| Net R by year | 2007 -579; 2008 -476; 2009 -557; 2010 -397.8; 2011 -584.6; 2012 -738.7; 2013 -769.4; 2014 -1023; 2015 -678.6; 2016 -782.2; 2017 -801; 2018 -1058; 2019 -1168; 2020 -796.5; 2021 -1187; 2022 -778.1; 2023 -840; 2024 -1108; 2025 -1244 |
| ledger headline | R/trade 07-16 -0.126, 17-25 -0.171 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT IFVG H1, GROSS |
| Trades (n) | 74691 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 99.8 |
| Avg holding (h) | 12.82 |
| Turnover (trades/yr) | 3932 |
| Win rate (%) | 33.36 |
| Avg win (R) | 1.872 |
| Avg loss (R) | -0.993 |
| Payoff ratio | 1.885 |
| Expectancy net (R/trade) | -0.03719 |
| Expectancy net (% equity/trade) | -0.03719 |
| Profit factor | 0.9438 |
| Total net (R) | -2778 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -84.01 |
| Annualised vol (%) | 95.35 |
| Sharpe, annualised from monthly | -1.52 |
| Sortino, annualised from monthly | -1.558 |
| Calmar / MAR | -0.8401 |
| Omega(0), daily | 0.7907 |
| Max drawdown (R) | -2813 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6824 |
| Ulcer index (%) | 97.85 |
| Time under water (%) | 99.64 |
| Skew, per trade | 0.732 |
| Excess kurtosis, per trade | -1.293 |
| Skew, monthly | 0.02228 |
| Excess kurtosis, monthly | 0.5846 |
| Tail ratio (p95/p5), daily | 0.9586 |
| VaR95, daily (%) | 10.31 |
| CVaR95, daily (%) | 13.01 |
| Worst day (%) | -23 |
| Worst month (%) | -95.21 |
| Positive months (%) | 34.35 |
| Positive years (%) | 10 |
| Mean monthly (R) | -12.2 |
| Newey-West t, monthly | -7.028 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-15.37, -9.164] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.04852, -0.02587] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 2.271e-10 |
| Expectancy gross (R/trade) | -0.03719 |
| Total gross (R) | -2778 |
| Sharpe gross, annualised | -1.53 |
| Win rate gross (%) | 33.36 |
| Profit factor gross | 0.9438 |
| Cost breakdown per trade (R) | mean_gross_R -0.03719; mean_spread_R 0.1118; mean_comm_R 0.05944; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.03719 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.0334 |
| Second half mean (R/trade) | -0.04058 |
| First half trades (n) | 35253 |
| Second half trades (n) | 39438 |
| First half Sharpe | -1.431 |
| Second half Sharpe | -1.602 |
| MAE median (R) | -1.107 |
| MAE p10 (R) | -2.033 |
| MFE median (R) | 0.878 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.3636 |
| MAE median of winners (R) | -0.4206 |
| n_months | 230 |
| Net R by year | 2007 -145.6; 2008 -156.9; 2009 -196.6; 2010 20.19; 2011 -90.38; 2012 -29.35; 2013 -75.29; 2014 -203.7; 2015 -154.9; 2016 -219.4; 2017 -41.15; 2018 -231.5; 2019 -210.8; 2020 -42.49; 2021 -255.5; 2022 -153.8; 2023 -103.3; 2024 -172.9; 2025 -317.1 |
