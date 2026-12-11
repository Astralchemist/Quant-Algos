# continuation/D_time_FX: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Continuation D time FX, NET |
| Trades (n) | 56110 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.3 |
| Avg holding (h) | 27.18 |
| Turnover (trades/yr) | 2953 |
| Win rate (%) | 43.2 |
| Avg win (R) | 0.8766 |
| Avg loss (R) | -0.7921 |
| Payoff ratio | 1.107 |
| Expectancy net (R/trade) | -0.07115 |
| Expectancy net (% equity/trade) | -0.07115 |
| Profit factor | 0.8418 |
| Total net (R) | -3993 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -89.49 |
| Annualised vol (%) | 90.81 |
| Sharpe, annualised from monthly | -2.284 |
| Sortino, annualised from monthly | -2.037 |
| Calmar / MAR | -0.8949 |
| Omega(0), daily | 0.6777 |
| Max drawdown (R) | -4025 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6875 |
| Ulcer index (%) | 98.07 |
| Time under water (%) | 99.72 |
| Skew, per trade | 1.081 |
| Excess kurtosis, per trade | 2.258 |
| Skew, monthly | 0.2029 |
| Excess kurtosis, monthly | -0.04355 |
| Tail ratio (p95/p5), daily | 0.9763 |
| VaR95, daily (%) | 8.75 |
| CVaR95, daily (%) | 11.34 |
| Worst day (%) | -35.41 |
| Worst month (%) | -82.26 |
| Positive months (%) | 25.97 |
| Positive years (%) | 5 |
| Mean monthly (R) | -17.54 |
| Newey-West t, monthly | -10.18 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-20.98, -14.12] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.08423, -0.05838] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 3.424e-18 |
| Deflated Sharpe | 5.475e-118 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.105 |
| DSR trials (n) | 1228 |
| DSR trials source | 4 pre-registered FX cells (PREREGISTERED_continuation.md) + 8 reported gold/crypto cells + new variants: 1228 rows total, FX columns in PBO 360 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.034 |
| PBO configs (n) | 360 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 1.066 |
| Random-direction twin mean (R/trade) | -0.05668 |
| Real minus twin (R/trade) | -0.01447 |
| Twin Sharpe | -2.583 |
| Real minus twin Sharpe | 0.2988 |
| Expectancy gross (R/trade) | -0.00724 |
| Total gross (R) | -406.2 |
| Sharpe gross, annualised | -0.2427 |
| Win rate gross (%) | 45.36 |
| Profit factor gross | 0.9826 |
| Cost breakdown per trade (R) | mean_gross_R -0.00724; mean_spread_R 0.02833; mean_comm_R 0.01646; mean_swap_R 0.01913; mean_total_cost_R 0.06392; mean_net_R -0.07115 |
| Breakeven cost multiplier (x actual cost) | -0.1133 |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.05809 |
| Second half mean (R/trade) | -0.08327 |
| First half trades (n) | 26993 |
| Second half trades (n) | 29117 |
| First half Sharpe | -1.969 |
| Second half Sharpe | -2.589 |
| MAE median (R) | -0.7066 |
| MAE p10 (R) | -1.231 |
| MFE median (R) | 0.6493 |
| MFE p90 (R) | 1.864 |
| MFE median of losers (R) | 0.3302 |
| MAE median of winners (R) | -0.3106 |
| n_months | 231 |
| Net R by year | 2007 -112.5; 2008 -173.8; 2009 -93.14; 2010 -88.86; 2011 -78.39; 2012 -285.7; 2013 -251.6; 2014 -309; 2015 -135.6; 2016 -151.3; 2017 -311.1; 2018 -204.1; 2019 -345.1; 2020 -82.18; 2021 -271; 2022 -246.8; 2023 -176.9; 2024 -331.2; 2025 -349.7 |
| ledger headline | FX D time: 07-16 -0.044, 17-25 -0.067 R/trade (continuation.out; RUNS.md #56) |
| label | pre-registered FX cell = confirmatory FAIL; variants EXPLORATORY |

Notes:
- risk 1% per trade (PRIOR); FX pooled 19 pairs; costs = duka fallback (h1f sealed); swap = worse side, triple Wed (source rule)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | Continuation D time FX, GROSS |
| Trades (n) | 56110 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 100.3 |
| Avg holding (h) | 27.18 |
| Turnover (trades/yr) | 2953 |
| Win rate (%) | 45.36 |
| Avg win (R) | 0.9009 |
| Avg loss (R) | -0.7618 |
| Payoff ratio | 1.183 |
| Expectancy net (R/trade) | -0.00724 |
| Expectancy net (% equity/trade) | -0.00724 |
| Profit factor | 0.9826 |
| Total net (R) | -406.2 |
| Total return (%) | -99.9 |
| CAGR at stated risk (%) | -30.61 |
| Annualised vol (%) | 88.74 |
| Sharpe, annualised from monthly | -0.2378 |
| Sortino, annualised from monthly | -0.3322 |
| Calmar / MAR | -0.3061 |
| Omega(0), daily | 0.9607 |
| Max drawdown (R) | -598.8 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 5213 |
| Ulcer index (%) | 92.41 |
| Time under water (%) | 99.15 |
| Skew, per trade | 1.081 |
| Excess kurtosis, per trade | 2.228 |
| Skew, monthly | 0.3241 |
| Excess kurtosis, monthly | 0.1724 |
| Tail ratio (p95/p5), daily | 1.174 |
| VaR95, daily (%) | 7.962 |
| CVaR95, daily (%) | 10.46 |
| Worst day (%) | -33.33 |
| Worst month (%) | -64.78 |
| Positive months (%) | 45.02 |
| Positive years (%) | 50 |
| Mean monthly (R) | -1.806 |
| Newey-West t, monthly | -1.164 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-4.722, 1.093] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02039, 0.005674] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.1519 |
| Expectancy gross (R/trade) | -0.00724 |
| Total gross (R) | -406.2 |
| Sharpe gross, annualised | -0.2427 |
| Win rate gross (%) | 45.36 |
| Profit factor gross | 0.9826 |
| Cost breakdown per trade (R) | mean_gross_R -0.00724; mean_spread_R 0.02833; mean_comm_R 0.01646; mean_swap_R 0.01913; mean_total_cost_R 0; mean_net_R -0.00724 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.002794 |
| Second half mean (R/trade) | -0.01136 |
| First half trades (n) | 26993 |
| Second half trades (n) | 29117 |
| First half Sharpe | -0.1564 |
| Second half Sharpe | -0.3071 |
| MAE median (R) | -0.7066 |
| MAE p10 (R) | -1.231 |
| MFE median (R) | 0.6493 |
| MFE p90 (R) | 1.864 |
| MFE median of losers (R) | 0.3198 |
| MAE median of winners (R) | -0.3193 |
| n_months | 231 |
| Net R by year | 2007 34.38; 2008 -69.53; 2009 12; 2010 40.11; 2011 60.52; 2012 -49.38; 2013 -68.12; 2014 -65.07; 2015 8.546; 2016 6.611; 2017 -106.4; 2018 11.53; 2019 -98.09; 2020 129.6; 2021 -22.56; 2022 -68.31; 2023 32.86; 2024 -85.32; 2025 -115.2 |
