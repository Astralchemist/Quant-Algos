# duka_qc571: QC #571 port, IC gold H1 2016-2026 (EXPLORATORY, seen data)

| Metric | Value |
|---|---|
| Edge / variant | QC571 baseline on IC gold H1 2016-2026 (seen) |
| Trades (n) | 218 |
| Start | 2016-02-24 |
| End | 2026-11-02 |
| Years | 10.69 |
| Risk per trade (fraction of equity) | 0.032 |
| Exposure (% of time) | 13.62 |
| Avg holding (h) | 58.53 |
| Turnover (trades/yr) | 20.4 |
| Win rate (%) | 27.06 |
| Avg win (R) | 0.9371 |
| Avg loss (R) | -0.2319 |
| Payoff ratio | 4.041 |
| Expectancy net (R/trade) | 0.08448 |
| Expectancy net (% equity/trade) | 0.2703 |
| Profit factor | 1.499 |
| Total net (R) | 18.42 |
| Total return (%) | 71.31 |
| CAGR at stated risk (%) | 5.165 |
| Annualised vol (%) | 10.66 |
| Sharpe, annualised from monthly | 0.5105 |
| Sortino, annualised from monthly | 1.369 |
| Calmar / MAR | 0.3311 |
| Omega(0), daily | 1.499 |
| Max drawdown (R) | -5.125 |
| Max drawdown (%) | -15.6 |
| Max drawdown duration (days) | 1624 |
| Ulcer index (%) | 8.008 |
| Time under water (%) | 91.94 |
| Skew, per trade | 2.04 |
| Excess kurtosis, per trade | 3.818 |
| Skew, monthly | 2.366 |
| Excess kurtosis, monthly | 7.593 |
| Tail ratio (p95/p5), daily | 3.515 |
| VaR95, daily (%) | 0.1378 |
| CVaR95, daily (%) | 0.8337 |
| Worst day (%) | -3.027 |
| Worst month (%) | -4.303 |
| Positive months (%) | 26.92 |
| Positive years (%) | 54.55 |
| Mean monthly (R) | 0.1417 |
| Newey-West t, monthly | 1.451 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.03618, 0.3461] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.01545, 0.1862] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.977 |
| Deflated Sharpe | 0.008658 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.3231 |
| DSR trials (n) | 117 |
| DSR trials source | 117 variants run here (6 stored lists + 11 kit adapters + grids); ledger ~/duka/RUNS.md #8 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.123 |
| PBO configs (n) | 111 |
| PBO splits (S) | 10 |
| PBO combinations | 252 |
| PBO median logit | 1.867 |
| Scrambled-dates statistic | total net return vs 200 random-entry strategies, same exits (strategy_kit.random_null) |
| Scrambled-dates percentile | 0.955 |
| Expectancy gross (R/trade) | 0.1224 |
| Total gross (R) | 26.69 |
| Sharpe gross, annualised | 0.7261 |
| Win rate gross (%) | 37.61 |
| Profit factor gross | 1.831 |
| Cost breakdown per trade (R) | mean_gross_R 0.1224; mean_total_cost_R 0.03794; mean_net_R 0.08448 |
| Breakeven cost multiplier (x actual cost) | 3.227 |
| Half split date | 2021-06-29 |
| First half mean (R/trade) | -0.01952 |
| Second half mean (R/trade) | 0.171 |
| First half trades (n) | 99 |
| Second half trades (n) | 119 |
| First half Sharpe | -0.16 |
| Second half Sharpe | 0.9204 |
| n_months | 130 |
| Net R by year | 2016 -1.666; 2017 -1.432; 2018 -1.296; 2019 -0.01998; 2020 3.596; 2021 -3.196; 2022 4.511; 2023 0.6038; 2024 5.817; 2025 10.89; 2026 0.6065 |
| null p (strategy_kit.random_null, 200 sims) | 0.045 |
| R | net equity return / 0.032 (native risk at 2.5 ATR stop) |
| PBO configs | 111 |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross |
| Trades (n) | 218 |
| Start | 2016-02-24 |
| End | 2026-11-02 |
| Years | 10.69 |
| Risk per trade (fraction of equity) | 0.032 |
| Exposure (% of time) | 13.62 |
| Avg holding (h) | 58.53 |
| Turnover (trades/yr) | 20.4 |
| Win rate (%) | 37.61 |
| Avg win (R) | 0.7172 |
| Avg loss (R) | -0.2362 |
| Payoff ratio | 3.036 |
| Expectancy net (R/trade) | 0.1224 |
| Expectancy net (% equity/trade) | 0.3917 |
| Profit factor | 1.831 |
| Total net (R) | 26.69 |
| Total return (%) | 122.7 |
| CAGR at stated risk (%) | 7.779 |
| Annualised vol (%) | 10.86 |
| Sharpe, annualised from monthly | 0.7261 |
| Sortino, annualised from monthly | 2.206 |
| Calmar / MAR | 0.5409 |
| Omega(0), daily | 1.831 |
| Max drawdown (R) | -4.826 |
| Max drawdown (%) | -14.38 |
| Max drawdown duration (days) | 1063 |
| Ulcer index (%) | 5.483 |
| Time under water (%) | 84.71 |
| Skew, per trade | 1.994 |
| Excess kurtosis, per trade | 3.647 |
| Skew, monthly | 2.362 |
| Excess kurtosis, monthly | 7.397 |
| Tail ratio (p95/p5), daily | 3.562 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.03791 |
| Worst day (%) | -2.997 |
| Worst month (%) | -3.303 |
| Positive months (%) | 31.54 |
| Positive years (%) | 63.64 |
| Mean monthly (R) | 0.2053 |
| Newey-West t, monthly | 2.063 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.02036, 0.4108] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.02299, 0.2239] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9989 |
| Expectancy gross (R/trade) | 0.1224 |
| Total gross (R) | 26.69 |
| Sharpe gross, annualised | 0.7261 |
| Win rate gross (%) | 37.61 |
| Profit factor gross | 1.831 |
| Cost breakdown per trade (R) | mean_gross_R 0.1224; mean_total_cost_R 0; mean_net_R 0.1224 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2021-06-29 |
| First half mean (R/trade) | 0.02976 |
| Second half mean (R/trade) | 0.1995 |
| First half trades (n) | 99 |
| Second half trades (n) | 119 |
| First half Sharpe | 0.2362 |
| Second half Sharpe | 1.055 |
| n_months | 130 |
| Net R by year | 2016 -0.219; 2017 -0.7884; 2018 -0.9232; 2019 1.165; 2020 4.809; 2021 -3.197; 2022 4.773; 2023 1.366; 2024 6.94; 2025 12.02; 2026 0.7393 |
