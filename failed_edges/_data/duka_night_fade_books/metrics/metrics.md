# duka_night_fade_books: 'A shared' night fade, book A (3 pairs), Dukascopy M1 2006-2025 (EXPLORATORY, seen; prereg cost holdout 2006-10 inside)

| Metric | Value |
|---|---|
| Edge / variant | A shared, GBPCAD+EURAUD+USDCAD, 2006-2025 (book A) |
| Trades (n) | 8331 |
| Start | 2006-01-03 |
| End | 2025-12-31 |
| Years | 19.99 |
| Risk per trade (fraction of equity) | 0.001063 |
| Exposure (% of time) | 4.212 |
| Avg holding (h) | 1.176 |
| Turnover (trades/yr) | 416.7 |
| Win rate (%) | 86.09 |
| Avg win (R) | 0.06547 |
| Avg loss (R) | -0.4047 |
| Payoff ratio | 0.1618 |
| Expectancy net (R/trade) | 5.787e-05 |
| Expectancy net (% equity/trade) | 6.151e-06 |
| Profit factor | 1.001 |
| Total net (R) | 0.4821 |
| Total return (%) | 0.03068 |
| CAGR at stated risk (%) | 0.001534 |
| Annualised vol (%) | 0.5042 |
| Sharpe, annualised from monthly | 0.005081 |
| Sortino, annualised from monthly | 0.006469 |
| Calmar / MAR | 0.0005183 |
| Omega(0), daily | 1.001 |
| Max drawdown (R) | -28.22 |
| Max drawdown (%) | -2.96 |
| Max drawdown duration (days) | 3634 |
| Ulcer index (%) | 1.308 |
| Time under water (%) | 98.96 |
| Skew, per trade | -3.773 |
| Excess kurtosis, per trade | 14.25 |
| Skew, monthly | -1.113 |
| Excess kurtosis, monthly | 3.002 |
| Tail ratio (p95/p5), daily | 0.2492 |
| VaR95, daily (%) | 0.06941 |
| CVaR95, daily (%) | 0.1051 |
| Worst day (%) | -0.3137 |
| Worst month (%) | -0.7325 |
| Positive months (%) | 54.58 |
| Positive years (%) | 50 |
| Mean monthly (R) | 0.002009 |
| Newey-West t, monthly | 0.02057 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.2022, 0.1927] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.004859, 0.004976] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.509 |
| Deflated Sharpe | 2.846e-136 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.608 |
| DSR trials (n) | 3152 |
| DSR trials source | 3152 = 3107 engine configs (grid_cfg.csv) + ledger {'caution V0-V10 (duka #5)': 11, 'cost variants (duka #6)': 18, 'books A/B rules (duka #11)': 5, 'in-sample design V0-V10 (duka #4)': 11} |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 3107 |
| PBO splits (S) | 16 |
| PBO combinations | 3000 |
| PBO median logit | 7.348 |
| Expectancy gross (R/trade) | 0.03969 |
| Total gross (R) | 330.6 |
| Sharpe gross, annualised | 3.58 |
| Win rate gross (%) | 88.04 |
| Profit factor gross | 1.804 |
| Cost breakdown per trade (R) | mean_gross_R 0.03969; mean_spread_R 0.01372; mean_comm_R 0.02186; mean_swap_R 0.004048; mean_total_cost_R 0.03963; mean_net_R 5.787e-05 |
| Breakeven cost multiplier (x actual cost) | 1.001 |
| Half split date | 2016-01-02 |
| First half mean (R/trade) | -0.001411 |
| Second half mean (R/trade) | 0.001399 |
| First half trades (n) | 3976 |
| Second half trades (n) | 4355 |
| First half Sharpe | -0.1214 |
| Second half Sharpe | 0.125 |
| MAE median (R) | -0.08444 |
| MAE p10 (R) | -0.5511 |
| MFE median (R) | 0.1022 |
| MFE p90 (R) | 0.16 |
| MFE median of losers (R) | 0.05556 |
| MAE median of winners (R) | -0.06444 |
| n_months | 240 |
| opposite_direction_mean_R | -0.03288 |
| Net R by year | 2006 -0.437; 2007 -8.099; 2008 -13.37; 2009 -4.057; 2010 6.096; 2011 4.767; 2012 5.836; 2013 2.331; 2014 2.58; 2015 -1.255; 2016 0.9745; 2017 -3.14; 2018 -0.1438; 2019 0.7515; 2020 -7.722; 2021 12.61; 2022 4.056; 2023 -1.463; 2024 -4.577; 2025 4.747 |
| trial count for DSR | 3152 = 3107 engine configs (grid_cfg.csv) + ledger {'caution V0-V10 (duka #5)': 11, 'cost variants (duka #6)': 18, 'books A/B rules (duka #11)': 5, 'in-sample design V0-V10 (duka #4)': 11} |
| PBO | CSCV S=16, 3000 of 12870 combos, 3107 configs with >=50 trades, monthly pooled 3-pair net R 2006-2025 |
| engine | nf_engine.py (numba port of ~/duka/sim_candles.py / cost_eval.py), check: validate.csv vs ~/duka/cost_holdout.out & full_test.out |
| R | net pips / stop pips |
| risk | 3% / /max DD in R/ over 2006-2025 (source's 3%-DD sizing) |

Notes:
- no random-direction twin in the source pipeline; 'opposite_direction_mean_R' = same rule, follow direction

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross (mid-to-mid) |
| Trades (n) | 8331 |
| Start | 2006-01-03 |
| End | 2025-12-31 |
| Years | 19.99 |
| Risk per trade (fraction of equity) | 0.001063 |
| Exposure (% of time) | 4.212 |
| Avg holding (h) | 1.176 |
| Turnover (trades/yr) | 416.7 |
| Win rate (%) | 88.04 |
| Avg win (R) | 0.1011 |
| Avg loss (R) | -0.4129 |
| Payoff ratio | 0.245 |
| Expectancy net (R/trade) | 0.03969 |
| Expectancy net (% equity/trade) | 0.004219 |
| Profit factor | 1.804 |
| Total net (R) | 330.6 |
| Total return (%) | 42.09 |
| CAGR at stated risk (%) | 1.773 |
| Annualised vol (%) | 0.4909 |
| Sharpe, annualised from monthly | 3.58 |
| Sortino, annualised from monthly | 9.516 |
| Calmar / MAR | 2.114 |
| Omega(0), daily | 2.058 |
| Max drawdown (R) | -8.056 |
| Max drawdown (%) | -0.8387 |
| Max drawdown duration (days) | 430 |
| Ulcer index (%) | 0.1332 |
| Time under water (%) | 54.92 |
| Skew, per trade | -3.668 |
| Excess kurtosis, per trade | 13.69 |
| Skew, monthly | -0.7432 |
| Excess kurtosis, monthly | 1.935 |
| Tail ratio (p95/p5), daily | 0.5245 |
| VaR95, daily (%) | 0.05676 |
| CVaR95, daily (%) | 0.09018 |
| Worst day (%) | -0.2512 |
| Worst month (%) | -0.5206 |
| Positive months (%) | 84.17 |
| Positive years (%) | 100 |
| Mean monthly (R) | 1.378 |
| Newey-West t, monthly | 13.51 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [1.166, 1.585] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.03503, 0.04432] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.03969 |
| Total gross (R) | 330.6 |
| Sharpe gross, annualised | 3.58 |
| Win rate gross (%) | 88.04 |
| Profit factor gross | 1.804 |
| Cost breakdown per trade (R) | mean_gross_R 0.03969; mean_spread_R 0.01372; mean_comm_R 0.02186; mean_swap_R 0.004048; mean_total_cost_R 0; mean_net_R 0.03969 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-01-02 |
| First half mean (R/trade) | 0.03775 |
| Second half mean (R/trade) | 0.04145 |
| First half trades (n) | 3976 |
| Second half trades (n) | 4355 |
| First half Sharpe | 3.357 |
| Second half Sharpe | 3.81 |
| MAE median (R) | -0.08444 |
| MAE p10 (R) | -0.5511 |
| MFE median (R) | 0.1022 |
| MFE p90 (R) | 0.16 |
| MFE median of losers (R) | 0.04833 |
| MAE median of winners (R) | -0.06667 |
| n_months | 240 |
| Net R by year | 2006 9.628; 2007 5.203; 2008 1.173; 2009 10; 2010 25.82; 2011 22.67; 2012 21.49; 2013 18.61; 2014 19.2; 2015 16.3; 2016 18.98; 2017 13.8; 2018 17.71; 2019 16.04; 2020 12.28; 2021 28.75; 2022 21.35; 2023 17.19; 2024 11.97; 2025 22.47 |
