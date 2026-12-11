# mega_grid: metric battery, NET at worst-case prior cost (EXPLORATORY, seen data)

| Metric | Value |
|---|---|
| Edge / variant | mega_grid selected config {'rsi_i': 2.0, 'step': 1.0, 'legs': 8.0, 'tpb': 0.3, 'stop': 8.0, 'gate': 0.0, 'hold': 240.0} |
| Trades (n) | 7570 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 32.87 |
| Avg holding (h) | 13.43 |
| Turnover (trades/yr) | 398.5 |
| Win rate (%) | 93.34 |
| Avg win (R) | 0.0407 |
| Avg loss (R) | -0.8981 |
| Payoff ratio | 0.04532 |
| Expectancy net (R/trade) | -0.0218 |
| Expectancy net (% equity/trade) | -0.0218 |
| Profit factor | 0.6354 |
| Total net (R) | -165 |
| Total return (%) | -81.29 |
| CAGR at stated risk (%) | -8.444 |
| Annualised vol (%) | 6.827 |
| Sharpe, annualised from monthly | -1.272 |
| Sortino, annualised from monthly | -1.251 |
| Calmar / MAR | -0.1036 |
| Omega(0), daily | 0.5878 |
| Max drawdown (R) | -165.2 |
| Max drawdown (%) | -81.47 |
| Max drawdown duration (days) | 6939 |
| Ulcer index (%) | 50.12 |
| Time under water (%) | 99.98 |
| Skew, per trade | -3.393 |
| Excess kurtosis, per trade | 12.25 |
| Skew, monthly | -1.365 |
| Excess kurtosis, monthly | 1.724 |
| Tail ratio (p95/p5), daily | 0.2848 |
| VaR95, daily (%) | 0.8855 |
| CVaR95, daily (%) | 1.354 |
| Worst day (%) | -5.916 |
| Worst month (%) | -8.215 |
| Positive months (%) | 46.49 |
| Positive years (%) | 10.53 |
| Mean monthly (R) | -0.7238 |
| Newey-West t, monthly | -5.528 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.9753, -0.4607] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02908, -0.01465] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.246e-12 |
| Deflated Sharpe | 1.54e-147 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.9877 |
| DSR trials (n) | 11579 |
| DSR trials source | 1458 real configs in the stored grid (1458 per mega_sweep/CONCLUSIONS.md) + 10121 NEW exploratory variants run by failed-edges (reruns/mega_grid/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 1458 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 5.429 |
| Random-direction twin mean (R/month) | -0.9877 |
| Real minus twin (R/month) | 0.2639 |
| Twin Sharpe | -1.749 |
| Real minus twin Sharpe | 0.4768 |
| Expectancy gross (R/trade) | 0.00119 |
| Total gross (R) | 9.008 |
| Sharpe gross, annualised | 0.07865 |
| Win rate gross (%) | 94.29 |
| Profit factor gross | 1.022 |
| Cost breakdown per trade (R) | mean_gross_R 0.00119; mean_spread_R 0.005865; mean_comm_R 0.006141; mean_swap_R 0.007215; mean_slip_R 0.003768; mean_total_cost_R 0.02299; mean_net_R -0.0218 |
| Breakeven cost multiplier (x actual cost) | 0.05176 |
| Half split date | 2016-07-01 |
| First half mean (R/trade) | -0.01657 |
| Second half mean (R/trade) | -0.0266 |
| First half trades (n) | 3621 |
| Second half trades (n) | 3949 |
| First half Sharpe | -0.9979 |
| Second half Sharpe | -1.524 |
| n_months | 228 |
| pbo_metric | monthly Sharpe, all real configs, prior cost |
| pbo_data_cost | 0 |
| dsr_programwide_492246_trials | 2.362e-196 |
| frozen_rule_survivors_real_prior | 0 |
| frozen_rule_survivors_null_prior | 0 |
| repro_selected_monthly_maxabs_diff_R | 4.095 |
| Net R by year | 2007 -5.043; 2008 -1.095; 2009 0.9606; 2010 -7.724; 2011 4.844; 2012 -8.979; 2013 -17.48; 2014 -20.11; 2015 -4.859; 2016 -1.764; 2017 -12.7; 2018 -11.4; 2019 -10.56; 2020 -5.528; 2021 -21.82; 2022 -12.22; 2023 -14.84; 2024 -4.482; 2025 -10.23 |
| family | grid basket (families.py grid, fixed) |
| selection_rule | best real config by discovery NW t (lag 3) at prior cost, >=100 discovery trades |
| selected_config | rsi_i 2; step 1; legs 8; tpb 0.3; stop 8; gate 0; hold 240 |
| stored_prior_raw | ~/Development/algo-scan/mega_sweep/grid_raw.npz |
| stored_data_raw | ~/Development/algo-scan/protocol_2026-11-08/data/grid_raw.npz |
| stored_gross_raw | ~/Development/algo-scan/protocol_2026-11-08/gross/grid_raw.npz |
| status | EXPLORATORY (seen data); stored grids reproduced separately (RUN.md) |
| risk | 1% of equity per trade (R) - no stated risk in the source |
| cost_split_note | prior mode: round-trip cost split into spread/commission/slippage by the sweep.prep formula at the entry bar |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | mega_grid selected config {'rsi_i': 2.0, 'step': 1.0, 'legs': 8.0, 'tpb': 0.3, 'stop': 8.0, 'gate': 0.0, 'hold': 240.0} |
| Trades (n) | 8166 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 24.83 |
| Avg holding (h) | 8.773 |
| Turnover (trades/yr) | 429.8 |
| Win rate (%) | 96.17 |
| Avg win (R) | 0.04195 |
| Avg loss (R) | -1.007 |
| Payoff ratio | 0.04166 |
| Expectancy net (R/trade) | 0.001746 |
| Expectancy net (% equity/trade) | 0.001746 |
| Profit factor | 1.045 |
| Total net (R) | 14.26 |
| Total return (%) | 13.26 |
| CAGR at stated risk (%) | 0.6576 |
| Annualised vol (%) | 5.709 |
| Sharpe, annualised from monthly | 0.1315 |
| Sortino, annualised from monthly | 0.1628 |
| Calmar / MAR | 0.03159 |
| Omega(0), daily | 1.053 |
| Max drawdown (R) | -21.73 |
| Max drawdown (%) | -20.82 |
| Max drawdown duration (days) | 4766 |
| Ulcer index (%) | 8.506 |
| Time under water (%) | 91.01 |
| Skew, per trade | -4.143 |
| Excess kurtosis, per trade | 19.56 |
| Skew, monthly | -1.328 |
| Excess kurtosis, monthly | 2.278 |
| Tail ratio (p95/p5), daily | 0.3782 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.1155 |
| Worst day (%) | -5.922 |
| Worst month (%) | -6.127 |
| Positive months (%) | 65.79 |
| Positive years (%) | 52.63 |
| Mean monthly (R) | 0.06254 |
| Newey-West t, monthly | 0.5992 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.1339, 0.2636] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.004026, 0.007294] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.7114 |
| Deflated Sharpe | 1.523e-44 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.9877 |
| DSR trials (n) | 11579 |
| DSR trials source | 1458 real configs in the stored grid (1458 per mega_sweep/CONCLUSIONS.md) + 10121 NEW exploratory variants run by failed-edges (reruns/mega_grid/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| Random-direction twin mean (R/month) | -0.03178 |
| Real minus twin (R/month) | 0.09432 |
| Twin Sharpe | -0.06724 |
| Real minus twin Sharpe | 0.1987 |
| Expectancy gross (R/trade) | 0.001746 |
| Total gross (R) | 14.26 |
| Sharpe gross, annualised | 0.1315 |
| Win rate gross (%) | 96.17 |
| Profit factor gross | 1.045 |
| Cost breakdown per trade (R) | mean_gross_R 0.001746; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_slip_R 0; mean_total_cost_R 0; mean_net_R 0.001746 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-01 |
| First half mean (R/trade) | 0.004015 |
| Second half mean (R/trade) | -0.0003213 |
| First half trades (n) | 3893 |
| Second half trades (n) | 4273 |
| First half Sharpe | 0.3215 |
| Second half Sharpe | -0.0231 |
| n_months | 228 |
| Net R by year | 2007 6.36; 2008 2.082; 2009 4.308; 2010 -3.831; 2011 9.767; 2012 1.623; 2013 -6.516; 2014 -7.739; 2015 4.647; 2016 7.706; 2017 -1.504; 2018 -2.219; 2019 -1.683; 2020 3.546; 2021 -8.735; 2022 -3.959; 2023 -3.783; 2024 12.03; 2025 2.162 |
