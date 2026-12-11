# mega_zscore_sweep2: metric battery, NET at worst-case prior cost (EXPLORATORY, seen data)

| Metric | Value |
|---|---|
| Edge / variant | mega_zscore_sweep2 selected config {'L': 720.0, 'ez': 2.5, 'xz': 0.0, 'sl': 5.0, 'hold': 168.0, 'be': 1.0, 'tp': 0.0, 'ptp': 0.0, 'trail': 1.0, 'gate': 1.0, 'dir': -1.0} |
| Trades (n) | 430 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 22.67 |
| Avg holding (h) | 125.5 |
| Turnover (trades/yr) | 22.63 |
| Win rate (%) | 45.81 |
| Avg win (R) | 0.896 |
| Avg loss (R) | -0.9201 |
| Payoff ratio | 0.9739 |
| Expectancy net (R/trade) | -0.08805 |
| Expectancy net (% equity/trade) | -0.08805 |
| Profit factor | 0.8234 |
| Total net (R) | -37.86 |
| Total return (%) | -33.28 |
| CAGR at stated risk (%) | -2.108 |
| Annualised vol (%) | 5.914 |
| Sharpe, annualised from monthly | -0.3369 |
| Sortino, annualised from monthly | -0.4963 |
| Calmar / MAR | -0.05057 |
| Omega(0), daily | 0.8124 |
| Max drawdown (R) | -52.15 |
| Max drawdown (%) | -41.68 |
| Max drawdown duration (days) | 5468 |
| Ulcer index (%) | 23.15 |
| Time under water (%) | 95.54 |
| Skew, per trade | 1.11 |
| Excess kurtosis, per trade | 1.143 |
| Skew, monthly | 1.273 |
| Excess kurtosis, monthly | 6.522 |
| Tail ratio (p95/p5), daily | 1.783 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.04205 |
| Worst day (%) | -2.397 |
| Worst month (%) | -5.481 |
| Positive months (%) | 31.14 |
| Positive years (%) | 31.58 |
| Mean monthly (R) | -0.1661 |
| Newey-West t, monthly | -1.57 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.3663, 0.04711] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.2067, 0.03343] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.08532 |
| Deflated Sharpe | 1.875e-163 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.835 |
| DSR trials (n) | 103473 |
| DSR trials source | 93312 real configs in the stored grid (93312 per mega_sweep/CONCLUSIONS.md) + 10161 NEW exploratory variants run by failed-edges (reruns/mega_zscore_sweep2/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 7.77e-05 |
| PBO configs (n) | 93312 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 5.429 |
| Random-direction twin mean (R/month) | -0.2793 |
| Real minus twin (R/month) | 0.1133 |
| Twin Sharpe | -0.6175 |
| Real minus twin Sharpe | 0.2805 |
| Expectancy gross (R/trade) | 0.0377 |
| Total gross (R) | 16.21 |
| Sharpe gross, annualised | 0.1419 |
| Win rate gross (%) | 50.23 |
| Profit factor gross | 1.085 |
| Cost breakdown per trade (R) | mean_gross_R 0.0377; mean_spread_R 0.01873; mean_comm_R 0.01663; mean_swap_R 0.08041; mean_slip_R 0.009981; mean_total_cost_R 0.1258; mean_net_R -0.08805 |
| Breakeven cost multiplier (x actual cost) | 0.2998 |
| Half split date | 2016-08-17 |
| First half mean (R/trade) | -0.02722 |
| Second half mean (R/trade) | -0.1425 |
| First half trades (n) | 203 |
| Second half trades (n) | 227 |
| First half Sharpe | -0.1139 |
| Second half Sharpe | -0.6084 |
| n_months | 228 |
| pbo_metric | monthly Sharpe, all real configs, prior cost |
| pbo_data_cost | 0.003186 |
| dsr_programwide_492246_trials | 2.361e-187 |
| frozen_rule_survivors_real_prior | 0 |
| frozen_rule_survivors_null_prior | 0 |
| repro_selected_monthly_maxabs_diff_R | 4.727 |
| Net R by year | 2007 5.6; 2008 -0.0488; 2009 -2.774; 2010 6.97; 2011 -1.793; 2012 -6.762; 2013 -8.142; 2014 -3.985; 2015 1.473; 2016 9.167; 2017 -10.09; 2018 -4.912; 2019 -10.95; 2020 4.307; 2021 -5.088; 2022 -2.524; 2023 -9.02; 2024 3.854; 2025 -3.146 |
| family | z-score + partial TP/trailing (sweep2.py) |
| selection_rule | best real config by discovery NW t (lag 3) at prior cost, >=100 discovery trades |
| selected_config | L 720; ez 2.5; xz 0; sl 5; hold 168; be 1; tp 0; ptp 0; trail 1; gate 1; dir -1 |
| stored_prior_raw | ~/Development/algo-scan/mega_sweep/sweep2_raw.npz |
| stored_data_raw | ~/Development/algo-scan/protocol_2026-11-08/data/sweep2_raw.npz |
| stored_gross_raw | ~/Development/algo-scan/protocol_2026-11-08/gross/sweep2_raw.npz |
| status | EXPLORATORY (seen data); stored grids reproduced separately (RUN.md) |
| risk | 1% of equity per trade (R) - no stated risk in the source |
| cost_split_note | prior mode: round-trip cost split into spread/commission/slippage by the sweep.prep formula at the entry bar |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | mega_zscore_sweep2 selected config {'L': 720.0, 'ez': 2.5, 'xz': 0.0, 'sl': 5.0, 'hold': 168.0, 'be': 1.0, 'tp': 0.0, 'ptp': 0.0, 'trail': 1.0, 'gate': 1.0, 'dir': -1.0} |
| Trades (n) | 430 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 22.8 |
| Avg holding (h) | 126.3 |
| Turnover (trades/yr) | 22.63 |
| Win rate (%) | 52.33 |
| Avg win (R) | 0.9331 |
| Avg loss (R) | -0.9103 |
| Payoff ratio | 1.025 |
| Expectancy net (R/trade) | 0.05429 |
| Expectancy net (% equity/trade) | 0.05429 |
| Profit factor | 1.125 |
| Total net (R) | 23.34 |
| Total return (%) | 22.89 |
| CAGR at stated risk (%) | 1.091 |
| Annualised vol (%) | 6.463 |
| Sharpe, annualised from monthly | 0.1901 |
| Sortino, annualised from monthly | 0.3576 |
| Calmar / MAR | 0.05571 |
| Omega(0), daily | 1.134 |
| Max drawdown (R) | -21.52 |
| Max drawdown (%) | -19.58 |
| Max drawdown duration (days) | 3269 |
| Ulcer index (%) | 8.701 |
| Time under water (%) | 94.09 |
| Skew, per trade | 1.059 |
| Excess kurtosis, per trade | 1.004 |
| Skew, monthly | 1.968 |
| Excess kurtosis, monthly | 8.978 |
| Tail ratio (p95/p5), daily | 2.366 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.03639 |
| Worst day (%) | -2 |
| Worst month (%) | -5 |
| Positive months (%) | 35.53 |
| Positive years (%) | 42.11 |
| Mean monthly (R) | 0.1024 |
| Newey-West t, monthly | 0.8983 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.1122, 0.3299] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.0665, 0.1737] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.8082 |
| Deflated Sharpe | 4.156e-176 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.835 |
| DSR trials (n) | 103473 |
| DSR trials source | 93312 real configs in the stored grid (93312 per mega_sweep/CONCLUSIONS.md) + 10161 NEW exploratory variants run by failed-edges (reruns/mega_zscore_sweep2/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| Random-direction twin mean (R/month) | -0.028 |
| Real minus twin (R/month) | 0.1304 |
| Twin Sharpe | -0.0615 |
| Real minus twin Sharpe | 0.2516 |
| Expectancy gross (R/trade) | 0.05429 |
| Total gross (R) | 23.34 |
| Sharpe gross, annualised | 0.1901 |
| Win rate gross (%) | 52.33 |
| Profit factor gross | 1.125 |
| Cost breakdown per trade (R) | mean_gross_R 0.05429; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_slip_R 0; mean_total_cost_R 0; mean_net_R 0.05429 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-08-17 |
| First half mean (R/trade) | 0.08579 |
| Second half mean (R/trade) | 0.02611 |
| First half trades (n) | 203 |
| Second half trades (n) | 227 |
| First half Sharpe | 0.2388 |
| Second half Sharpe | 0.1352 |
| n_months | 228 |
| Net R by year | 2007 8.148; 2008 2.821; 2009 -1.858; 2010 9.533; 2011 -0.1888; 2012 -5.14; 2013 -5.752; 2014 -0.6734; 2015 4.301; 2016 14.44; 2017 -7.742; 2018 -2.601; 2019 -4.334; 2020 8.422; 2021 -3.341; 2022 2.434; 2023 -2.028; 2024 7.748; 2025 -0.8397 |
