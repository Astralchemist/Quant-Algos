# timemap: time & neighbours map, part A best cell

| Metric | Value |
|---|---|
| Edge / variant | timemap EURCAD h10 wd1 |
| Trades (n) | 780 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 0.4605 |
| Avg holding (h) | 0.9833 |
| Turnover (trades/yr) | 41.05 |
| Win rate (%) | 56.15 |
| Avg win (R) | 1.422 |
| Avg loss (R) | -1.233 |
| Payoff ratio | 1.154 |
| Expectancy net (R/trade) | 0.2581 |
| Expectancy net (% equity/trade) | 0.2581 |
| Profit factor | 1.477 |
| Total net (R) | 201.3 |
| Total return (%) | 551.5 |
| CAGR at stated risk (%) | 10.37 |
| Annualised vol (%) | 11.17 |
| Sharpe, annualised from monthly | 0.9487 |
| Sortino, annualised from monthly | 1.824 |
| Calmar / MAR | 0.8315 |
| Omega(0), daily | 1.477 |
| Max drawdown (R) | -12.44 |
| Max drawdown (%) | -12.47 |
| Max drawdown duration (days) | 372 |
| Ulcer index (%) | 3.547 |
| Time under water (%) | 61.76 |
| Skew, per trade | -0.2226 |
| Excess kurtosis, per trade | 5.833 |
| Skew, monthly | 0.36 |
| Excess kurtosis, monthly | 0.8795 |
| Tail ratio (p95/p5), daily | 1.421 |
| VaR95, daily (%) | 0.4134 |
| CVaR95, daily (%) | 1.615 |
| Worst day (%) | -11.92 |
| Worst month (%) | -9.366 |
| Positive months (%) | 47.37 |
| Positive years (%) | 68.42 |
| Mean monthly (R) | 0.883 |
| Newey-West t, monthly | 4.806 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.5384, 1.245] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.1604, 0.3552] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Deflated Sharpe | 2.373e-35 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.075 |
| DSR trials (n) | 17040 |
| DSR trials source | PREREGISTERED_timemap.md NCELLS + noise draws + passive fade |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.0115 |
| PBO configs (n) | 2280 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 5.531 |
| Expectancy gross (R/trade) | 0.3658 |
| Total gross (R) | 285.3 |
| Sharpe gross, annualised | 1.33 |
| Win rate gross (%) | 58.21 |
| Profit factor gross | 1.74 |
| Cost breakdown per trade (R) | mean_gross_R 0.3658; mean_spread_R 0.1077; mean_total_cost_R 0.1077; mean_net_R 0.2581 |
| Breakeven cost multiplier (x actual cost) | 3.397 |
| Half split date | 2018-07-03 |
| First half mean (R/trade) | 0.2744 |
| Second half mean (R/trade) | 0.2417 |
| First half trades (n) | 391 |
| Second half trades (n) | 389 |
| First half Sharpe | 0.4939 |
| Second half Sharpe | 1.454 |
| n_months | 228 |
| Net R by year | 2007 0; 2008 0; 2009 0; 2010 0; 2011 13.99; 2012 0.6302; 2013 12.29; 2014 16.4; 2015 11.72; 2016 17.19; 2017 20.63; 2018 14.88; 2019 11.04; 2020 15.42; 2021 18.19; 2022 32.72; 2023 20.07; 2024 -0.9075; 2025 -2.915 |
| family | pre-registered time map, part A: pair x server hour x weekday, one H1 bar open->close |
| selected | EURCAD h10 wd1 (best 2017-25 check t in timemap.out) |
| unit | R = 10 pips (source reports pips) |
| costs | spread + commission per pair-hour taken from stored timemap_cells.csv (originally from 2026 IC spread table) |
| status | pre-registered test FAILED (0 survivors of 4,224, PROTOCOL_REPORT.md); this battery is EXPLORATORY |
| dsr_trials | 17040 = 4,224 prereg cells + 3x4,224 matched-noise draws + 144 passive-fade cells |
| repro_max_abs_diff | n_disc 0; n_chk 0; gross_chk 0; net_chk 1.421e-14; t_chk 2.842e-14; dir 0 |
| pbo_partA | 0.0115 |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS |
| Trades (n) | 780 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 0.4605 |
| Avg holding (h) | 0.9833 |
| Turnover (trades/yr) | 41.05 |
| Win rate (%) | 58.21 |
| Avg win (R) | 1.478 |
| Avg loss (R) | -1.194 |
| Payoff ratio | 1.238 |
| Expectancy net (R/trade) | 0.3658 |
| Expectancy net (% equity/trade) | 0.3658 |
| Profit factor | 1.74 |
| Total net (R) | 285.3 |
| Total return (%) | 1406 |
| CAGR at stated risk (%) | 15.34 |
| Annualised vol (%) | 11.29 |
| Sharpe, annualised from monthly | 1.33 |
| Sortino, annualised from monthly | 2.942 |
| Calmar / MAR | 1.299 |
| Omega(0), daily | 1.74 |
| Max drawdown (R) | -11.81 |
| Max drawdown (%) | -11.81 |
| Max drawdown duration (days) | 246 |
| Ulcer index (%) | 2.842 |
| Time under water (%) | 56.72 |
| Skew, per trade | -0.2226 |
| Excess kurtosis, per trade | 5.833 |
| Skew, monthly | 0.4304 |
| Excess kurtosis, monthly | 0.7707 |
| Tail ratio (p95/p5), daily | 1.534 |
| VaR95, daily (%) | 0.3058 |
| CVaR95, daily (%) | 1.507 |
| Worst day (%) | -11.81 |
| Worst month (%) | -8.935 |
| Positive months (%) | 51.32 |
| Positive years (%) | 78.95 |
| Mean monthly (R) | 1.251 |
| Newey-West t, monthly | 6.48 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.8744, 1.641] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.2681, 0.4629] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.3658 |
| Total gross (R) | 285.3 |
| Sharpe gross, annualised | 1.33 |
| Win rate gross (%) | 58.21 |
| Profit factor gross | 1.74 |
| Cost breakdown per trade (R) | mean_gross_R 0.3658; mean_spread_R 0; mean_total_cost_R 0; mean_net_R 0.3658 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-03 |
| First half mean (R/trade) | 0.3821 |
| Second half mean (R/trade) | 0.3494 |
| First half trades (n) | 391 |
| Second half trades (n) | 389 |
| First half Sharpe | 0.7662 |
| Second half Sharpe | 1.978 |
| n_months | 228 |
| Net R by year | 2007 0; 2008 0; 2009 0; 2010 0; 2011 19.59; 2012 6.23; 2013 17.89; 2014 21.99; 2015 17.32; 2016 22.79; 2017 26.22; 2018 20.37; 2019 16.64; 2020 21.02; 2021 23.79; 2022 38.31; 2023 25.67; 2024 4.8; 2025 2.685 |
