# scan_1105_fade0200: 02:00 fade survivor (EXPLORATORY)

| Metric | Value |
|---|---|
| Edge / variant | 02:00 fade survivor |
| Trades (n) | 5414 |
| Start | 2006-01-01 |
| End | 2025-12-31 |
| Years | 20 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 25.13 |
| Avg holding (h) | 13.37 |
| Turnover (trades/yr) | 270.7 |
| Win rate (%) | 40.93 |
| Avg win (R) | 1.636 |
| Avg loss (R) | -1.028 |
| Payoff ratio | 1.592 |
| Expectancy net (R/trade) | 0.06251 |
| Expectancy net (% equity/trade) | 0.06251 |
| Profit factor | 1.103 |
| Total net (R) | 338.4 |
| Total return (%) | 1750 |
| CAGR at stated risk (%) | 15.71 |
| Annualised vol (%) | 26.59 |
| Sharpe, annualised from monthly | 0.6365 |
| Sortino, annualised from monthly | 1.061 |
| Calmar / MAR | 0.3417 |
| Omega(0), daily | 1.145 |
| Max drawdown (R) | -58.57 |
| Max drawdown (%) | -45.96 |
| Max drawdown duration (days) | 695 |
| Ulcer index (%) | 17.16 |
| Time under water (%) | 93.25 |
| Skew, per trade | 0.3729 |
| Excess kurtosis, per trade | -1.823 |
| Skew, monthly | 0.097 |
| Excess kurtosis, monthly | 0.7726 |
| Tail ratio (p95/p5), daily | 1.08 |
| VaR95, daily (%) | 2.076 |
| CVaR95, daily (%) | 3.27 |
| Worst day (%) | -5.245 |
| Worst month (%) | -23.18 |
| Positive months (%) | 56.67 |
| Positive years (%) | 70 |
| Mean monthly (R) | 1.41 |
| Newey-West t, monthly | 3.066 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.5338, 2.295] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.02075, 0.1038] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9977 |
| Deflated Sharpe | 8.052e-22 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.8017 |
| DSR trials (n) | 60171 |
| DSR trials source | see dsr_trials |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.0003885 |
| PBO configs (n) | 4536 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 2.706 |
| Expectancy gross (R/trade) | 0.1094 |
| Total gross (R) | 592.5 |
| Sharpe gross, annualised | 1.111 |
| Win rate gross (%) | 40.95 |
| Profit factor gross | 1.189 |
| Cost breakdown per trade (R) | mean_gross_R 0.1094; mean_spread_R 0.01188; mean_comm_R 0.03283; mean_swap_R 0.002219; mean_total_cost_R 0.04692; mean_net_R 0.06251 |
| Breakeven cost multiplier (x actual cost) | 2.332 |
| Half split date | 2016-01-02 |
| First half mean (R/trade) | 0.06336 |
| Second half mean (R/trade) | 0.06181 |
| First half trades (n) | 2451 |
| Second half trades (n) | 2963 |
| First half Sharpe | 0.6427 |
| Second half Sharpe | 0.6336 |
| MAE median (R) | -1.044 |
| MAE p10 (R) | -1.566 |
| MFE median (R) | 1.156 |
| MFE p90 (R) | 2.137 |
| MFE median of losers (R) | 0.4944 |
| MAE median of winners (R) | -0.3864 |
| n_months | 240 |
| Net R by year | 2006 33.01; 2007 -13.47; 2008 32.09; 2009 -21.47; 2010 23.79; 2011 12.01; 2012 -20.18; 2013 20.72; 2014 55.16; 2015 33.64; 2016 -4.709; 2017 26.54; 2018 42.59; 2019 -2.41; 2020 19.3; 2021 25.17; 2022 -24.2; 2023 37.05; 2024 10.64; 2025 53.18 |
| family | 11-05 scan, time-of-day fade: at 02:00 server fade the prior 3-hour move >= 0.5 ATR, TP 2.5 ATR, max 72 h |
| selected_cfg (eh, L, th, max, dir, tp, sl, hold) | (2, 3, 0.5, 0, 0, 2.5, 1.5, 72) |
| pairs | 5 FX (gold excluded as in REPORT.md) |
| costs | IC spread table + commission + IC swap (fixed sign), no slippage (SLIP env 0 as the scan) |
| status | EXPLORATORY (seen data); 59k/60,062-config scan, REPORT.md; fade gates were never re-scored after the swap fix (CORRECTION bug 3) |
| dsr_trials | 60171 = 60,062 scan configs (RUNS.md inconsistency #1) + 109 new variants |
| pbo_0200_subgrid | 0.0003885 |
| pbo_n_cfgs | 4536 |
| R | ret (ATR units) / stop ATR |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS |
| Trades (n) | 5414 |
| Start | 2006-01-01 |
| End | 2025-12-31 |
| Years | 20 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 25.13 |
| Avg holding (h) | 13.37 |
| Turnover (trades/yr) | 270.7 |
| Win rate (%) | 40.95 |
| Avg win (R) | 1.683 |
| Avg loss (R) | -0.9819 |
| Payoff ratio | 1.714 |
| Expectancy net (R/trade) | 0.1094 |
| Expectancy net (% equity/trade) | 0.1094 |
| Profit factor | 1.189 |
| Total net (R) | 592.5 |
| Total return (%) | 2.331e+04 |
| CAGR at stated risk (%) | 31.36 |
| Annualised vol (%) | 26.66 |
| Sharpe, annualised from monthly | 1.111 |
| Sortino, annualised from monthly | 2.091 |
| Calmar / MAR | 0.7636 |
| Omega(0), daily | 1.269 |
| Max drawdown (R) | -49.94 |
| Max drawdown (%) | -41.07 |
| Max drawdown duration (days) | 556 |
| Ulcer index (%) | 12.48 |
| Time under water (%) | 88.81 |
| Skew, per trade | 0.3722 |
| Excess kurtosis, per trade | -1.825 |
| Skew, monthly | 0.1332 |
| Excess kurtosis, monthly | 0.7603 |
| Tail ratio (p95/p5), daily | 1.154 |
| VaR95, daily (%) | 1.977 |
| CVaR95, daily (%) | 3.12 |
| Worst day (%) | -4.955 |
| Worst month (%) | -22.11 |
| Positive months (%) | 65.42 |
| Positive years (%) | 80 |
| Mean monthly (R) | 2.469 |
| Newey-West t, monthly | 5.297 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [1.583, 3.389] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.06742, 0.1508] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.1094 |
| Total gross (R) | 592.5 |
| Sharpe gross, annualised | 1.111 |
| Win rate gross (%) | 40.95 |
| Profit factor gross | 1.189 |
| Cost breakdown per trade (R) | mean_gross_R 0.1094; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_total_cost_R 0; mean_net_R 0.1094 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-01-02 |
| First half mean (R/trade) | 0.1062 |
| Second half mean (R/trade) | 0.1121 |
| First half trades (n) | 2451 |
| Second half trades (n) | 2963 |
| First half Sharpe | 1.07 |
| Second half Sharpe | 1.151 |
| MAE median (R) | -1.044 |
| MAE p10 (R) | -1.566 |
| MFE median (R) | 1.156 |
| MFE p90 (R) | 2.137 |
| MFE median of losers (R) | 0.4943 |
| MAE median of winners (R) | -0.3866 |
| n_months | 240 |
| Net R by year | 2006 38.35; 2007 -7.338; 2008 36.53; 2009 -17.63; 2010 31.15; 2011 25.77; 2012 -1.893; 2013 38.08; 2014 73.62; 2015 43.59; 2016 8.077; 2017 41.92; 2018 57.63; 2019 16.84; 2020 36.32; 2021 38.38; 2022 -12.1; 2023 47.16; 2024 27.74; 2025 70.28 |
