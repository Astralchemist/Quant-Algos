# index_weekly_mr (EXPLORATORY)

| Metric | Value |
|---|---|
| Edge / variant | index MR selected |
| Trades (n) | 276 |
| Start | 2006-01-01 |
| End | 2025-12-31 |
| Years | 20 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 45.94 |
| Avg holding (h) | 460.5 |
| Turnover (trades/yr) | 13.8 |
| Win rate (%) | 50.36 |
| Avg win (R) | 0.6233 |
| Avg loss (R) | -0.9723 |
| Payoff ratio | 0.6411 |
| Expectancy net (R/trade) | -0.1687 |
| Expectancy net (% equity/trade) | -0.1687 |
| Profit factor | 0.6504 |
| Total net (R) | -46.56 |
| Total return (%) | -37.88 |
| CAGR at stated risk (%) | -2.352 |
| Annualised vol (%) | 4.473 |
| Sharpe, annualised from monthly | -0.5205 |
| Sortino, annualised from monthly | -0.5939 |
| Calmar / MAR | -0.0557 |
| Omega(0), daily | 0.6477 |
| Max drawdown (R) | -53.65 |
| Max drawdown (%) | -42.23 |
| Max drawdown duration (days) | 6559 |
| Ulcer index (%) | 27.29 |
| Time under water (%) | 96.78 |
| Skew, per trade | 0.2236 |
| Excess kurtosis, per trade | -1.299 |
| Skew, monthly | -1.261 |
| Excess kurtosis, monthly | 3.817 |
| Tail ratio (p95/p5), daily | 0.6551 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.02593 |
| Worst day (%) | -4.075 |
| Worst month (%) | -5.536 |
| Positive months (%) | 29.58 |
| Positive years (%) | 30 |
| Mean monthly (R) | -0.194 |
| Newey-West t, monthly | -2.277 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.3725, -0.02793] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.3004, -0.04695] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.005712 |
| Deflated Sharpe | 8.586e-169 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.493 |
| DSR trials (n) | 60369 |
| DSR trials source | index variants + 11-05 scan configs |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 180 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 2.95 |
| Expectancy gross (R/trade) | -0.1497 |
| Total gross (R) | -41.33 |
| Sharpe gross, annualised | -0.4645 |
| Win rate gross (%) | 50.36 |
| Profit factor gross | 0.6839 |
| Cost breakdown per trade (R) | mean_gross_R -0.1497; mean_spread_R 0.01265; mean_comm_R 0.006326; mean_total_cost_R 0.01898; mean_net_R -0.1687 |
| Breakeven cost multiplier (x actual cost) | -7.89 |
| Half split date | 2016-02-08 |
| First half mean (R/trade) | -0.1524 |
| Second half mean (R/trade) | -0.1873 |
| First half trades (n) | 147 |
| Second half trades (n) | 129 |
| First half Sharpe | -0.3992 |
| Second half Sharpe | -0.634 |
| MAE median (R) | -0.893 |
| MAE p10 (R) | -1.274 |
| MFE median (R) | 0.4259 |
| MFE p90 (R) | 0.9797 |
| MFE median of losers (R) | 0.06438 |
| MAE median of winners (R) | -0.4907 |
| n_months | 240 |
| Net R by year | 2006 -1.435; 2007 5.687; 2008 -13.86; 2009 -2.025; 2010 -2.202; 2011 0.7652; 2012 -3.923; 2013 -3.565; 2014 4.545; 2015 -1.344; 2016 -3.427; 2017 -11.07; 2018 -5.243; 2019 2.678; 2020 -9.368; 2021 3.545; 2022 -2.912; 2023 -6.241; 2024 4.256; 2025 -1.427 |
| family | index daily z mean reversion, NAS100/US30/SPX daily bars (Yahoo cache data/idx_*.csv), 2006-2025 |
| selected | L 40; zth 2.5; stop 3.5; hold 30 |
| selection | best fit-period t in results/index_scan.csv (ledger: 'best fit -1.44', AGENT_NOTES.md) |
| costs | 3 index points round trip (2 spread + 1 commission), as index_mr.py |
| status | EXPLORATORY (seen data) |
| dsr_trials | 60369 = 307 index variants + 60,062 scan configs (RUNS.md inconsistency #1) |
| pbo_source_grid_180 | 0 |
| risk | 1% per trade assumed (source gives ATR units) |
| note | index_mr.py signals on the bar's own close and enters at that bar's open (look-ahead in the source); kept as is for reproduction |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS |
| Trades (n) | 276 |
| Start | 2006-01-01 |
| End | 2025-12-31 |
| Years | 20 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 45.94 |
| Avg holding (h) | 460.5 |
| Turnover (trades/yr) | 13.8 |
| Win rate (%) | 50.36 |
| Avg win (R) | 0.6431 |
| Avg loss (R) | -0.9542 |
| Payoff ratio | 0.674 |
| Expectancy net (R/trade) | -0.1497 |
| Expectancy net (% equity/trade) | -0.1497 |
| Profit factor | 0.6839 |
| Total net (R) | -41.33 |
| Total return (%) | -34.53 |
| CAGR at stated risk (%) | -2.096 |
| Annualised vol (%) | 4.449 |
| Sharpe, annualised from monthly | -0.4645 |
| Sortino, annualised from monthly | -0.5378 |
| Calmar / MAR | -0.0527 |
| Omega(0), daily | 0.6815 |
| Max drawdown (R) | -49.49 |
| Max drawdown (%) | -39.76 |
| Max drawdown duration (days) | 6559 |
| Ulcer index (%) | 25.4 |
| Time under water (%) | 96.13 |
| Skew, per trade | 0.2251 |
| Excess kurtosis, per trade | -1.296 |
| Skew, monthly | -1.198 |
| Excess kurtosis, monthly | 3.745 |
| Tail ratio (p95/p5), daily | 0.679 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 0.02545 |
| Worst day (%) | -4.025 |
| Worst month (%) | -5.426 |
| Positive months (%) | 29.58 |
| Positive years (%) | 30 |
| Mean monthly (R) | -0.1722 |
| Newey-West t, monthly | -2.034 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.3504, -0.006809] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.2808, -0.02724] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.01292 |
| Expectancy gross (R/trade) | -0.1497 |
| Total gross (R) | -41.33 |
| Sharpe gross, annualised | -0.4645 |
| Win rate gross (%) | 50.36 |
| Profit factor gross | 0.6839 |
| Cost breakdown per trade (R) | mean_gross_R -0.1497; mean_spread_R 0; mean_comm_R 0; mean_total_cost_R 0; mean_net_R -0.1497 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-02-08 |
| First half mean (R/trade) | -0.1273 |
| Second half mean (R/trade) | -0.1752 |
| First half trades (n) | 147 |
| Second half trades (n) | 129 |
| First half Sharpe | -0.3178 |
| Second half Sharpe | -0.6027 |
| MAE median (R) | -0.893 |
| MAE p10 (R) | -1.274 |
| MFE median (R) | 0.4259 |
| MFE p90 (R) | 0.9797 |
| MFE median of losers (R) | 0.06438 |
| MAE median of winners (R) | -0.4907 |
| n_months | 240 |
| Net R by year | 2006 -1.033; 2007 6.259; 2008 -13.45; 2009 -1.808; 2010 -1.839; 2011 1.124; 2012 -3.593; 2013 -3.311; 2014 4.928; 2015 -1.039; 2016 -3.04; 2017 -10.65; 2018 -4.996; 2019 2.744; 2020 -9.206; 2021 3.658; 2022 -2.849; 2023 -6.155; 2024 4.31; 2025 -1.375 |
