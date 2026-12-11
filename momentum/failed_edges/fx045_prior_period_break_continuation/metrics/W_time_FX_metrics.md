# continuation/W_time_FX: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W time FX, NET |
| Trades (n) | 12286 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.9 |
| Avg holding (h) | 132.2 |
| Turnover (trades/yr) | 646.7 |
| Win rate (%) | 42.63 |
| Avg win (R) | 0.9133 |
| Avg loss (R) | -0.8324 |
| Payoff ratio | 1.097 |
| Expectancy net (R/trade) | -0.08832 |
| Expectancy net (% equity/trade) | -0.08832 |
| Profit factor | 0.8151 |
| Total net (R) | -1085 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -45.5 |
| Annualised vol (%) | 40.16 |
| Sharpe, annualised from monthly | -1.422 |
| Sortino, annualised from monthly | -1.565 |
| Calmar / MAR | -0.455 |
| Omega(0), daily | 0.7427 |
| Max drawdown (R) | -1130 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6553 |
| Ulcer index (%) | 90.66 |
| Time under water (%) | 99.13 |
| Skew, per trade | 1.476 |
| Excess kurtosis, per trade | 6.569 |
| Skew, monthly | 0.8374 |
| Excess kurtosis, monthly | 2.417 |
| Tail ratio (p95/p5), daily | 1.114 |
| VaR95, daily (%) | 3.218 |
| CVaR95, daily (%) | 4.755 |
| Worst day (%) | -12.51 |
| Worst month (%) | -33.09 |
| Positive months (%) | 29.82 |
| Positive years (%) | 10.53 |
| Mean monthly (R) | -4.759 |
| Newey-West t, monthly | -5.995 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-6.291, -3.15] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1154, -0.06022] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 2.855e-07 |
| Deflated Sharpe | 2.038e-76 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.105 |
| DSR trials (n) | 1228 |
| DSR trials source | 4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: 1228 rows total, FX columns in PBO 360 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.034 |
| PBO configs (n) | 360 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 1.066 |
| Random-direction twin mean (R/trade) | -0.07768 |
| Real minus twin (R/trade) | -0.01064 |
| Twin Sharpe | -1.662 |
| Real minus twin Sharpe | 0.2399 |
| Expectancy gross (R/trade) | -0.02107 |
| Total gross (R) | -258.8 |
| Sharpe gross, annualised | -0.337 |
| Win rate gross (%) | 44.73 |
| Profit factor gross | 0.9527 |
| Cost breakdown per trade (R) | mean_gross_R -0.02107; mean_spread_R 0.01408; mean_comm_R 0.007717; mean_swap_R 0.04546; mean_total_cost_R 0.06726; mean_net_R -0.08832 |
| Breakeven cost multiplier (x actual cost) | -0.3132 |
| Half split date | 2016-07-18 |
| First half mean (R/trade) | -0.06452 |
| Second half mean (R/trade) | -0.1108 |
| First half trades (n) | 5973 |
| Second half trades (n) | 6313 |
| First half Sharpe | -1.082 |
| Second half Sharpe | -1.741 |
| MAE median (R) | -0.769 |
| MAE p10 (R) | -1.129 |
| MFE median (R) | 0.6835 |
| MFE p90 (R) | 1.91 |
| MFE median of losers (R) | 0.3541 |
| MAE median of winners (R) | -0.3253 |
| n_months | 228 |
| Net R by year | 2007 31.19; 2008 -39.68; 2009 -73.7; 2010 -48.43; 2011 0.91; 2012 -45.1; 2013 -62.52; 2014 -87.98; 2015 -22.69; 2016 -55.1; 2017 -73.88; 2018 -52.82; 2019 -85.94; 2020 -64.38; 2021 -89.16; 2022 -26.97; 2023 -125.6; 2024 -26; 2025 -137.3 |
| ledger headline | FX W time: 07-16 -0.059, 17-25 -0.104 R/trade (continuation.out; RUNS.md #56) |
| label | pre-registered FX cell = confirmatory FAIL; variants EXPLORATORY |

Notes:
- risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Continuation W time FX, GROSS |
| Trades (n) | 12286 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.9 |
| Avg holding (h) | 132.2 |
| Turnover (trades/yr) | 646.7 |
| Win rate (%) | 44.73 |
| Avg win (R) | 0.9478 |
| Avg loss (R) | -0.8054 |
| Payoff ratio | 1.177 |
| Expectancy net (R/trade) | -0.02107 |
| Expectancy net (% equity/trade) | -0.02107 |
| Profit factor | 0.9527 |
| Total net (R) | -258.8 |
| Total return (%) | -96.23 |
| CAGR at stated risk (%) | -15.85 |
| Annualised vol (%) | 40.42 |
| Sharpe, annualised from monthly | -0.337 |
| Sortino, annualised from monthly | -0.4808 |
| Calmar / MAR | -0.1602 |
| Omega(0), daily | 0.9319 |
| Max drawdown (R) | -341.3 |
| Max drawdown (%) | -98.97 |
| Max drawdown duration (days) | 6553 |
| Ulcer index (%) | 78.9 |
| Time under water (%) | 98.89 |
| Skew, per trade | 1.455 |
| Excess kurtosis, per trade | 6.454 |
| Skew, monthly | 0.8748 |
| Excess kurtosis, monthly | 2.516 |
| Tail ratio (p95/p5), daily | 1.316 |
| VaR95, daily (%) | 3 |
| CVaR95, daily (%) | 4.013 |
| Worst day (%) | -12 |
| Worst month (%) | -29.4 |
| Positive months (%) | 44.3 |
| Positive years (%) | 31.58 |
| Mean monthly (R) | -1.135 |
| Newey-West t, monthly | -1.433 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.625, 0.4382] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.04817, 0.007105] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.08071 |
| Expectancy gross (R/trade) | -0.02107 |
| Total gross (R) | -258.8 |
| Sharpe gross, annualised | -0.337 |
| Win rate gross (%) | 44.73 |
| Profit factor gross | 0.9527 |
| Cost breakdown per trade (R) | mean_gross_R -0.02107; mean_spread_R 0.01408; mean_comm_R 0.007717; mean_swap_R 0.04546; mean_total_cost_R 0; mean_net_R -0.02107 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-18 |
| First half mean (R/trade) | -0.006727 |
| Second half mean (R/trade) | -0.03463 |
| First half trades (n) | 5973 |
| Second half trades (n) | 6313 |
| First half Sharpe | -0.1092 |
| Second half Sharpe | -0.5378 |
| MAE median (R) | -0.769 |
| MAE p10 (R) | -1.129 |
| MFE median (R) | 0.6835 |
| MFE p90 (R) | 1.91 |
| MFE median of losers (R) | 0.3445 |
| MAE median of winners (R) | -0.3317 |
| n_months | 228 |
| Net R by year | 2007 63.43; 2008 -14.86; 2009 -50.22; 2010 -18.82; 2011 33.12; 2012 4.627; 2013 -17.51; 2014 -31.19; 2015 9.909; 2016 -19.02; 2017 -28.73; 2018 -1.355; 2019 -29.54; 2020 -17.7; 2021 -29.26; 2022 16.15; 2023 -79.34; 2024 32.14; 2025 -80.66 |
