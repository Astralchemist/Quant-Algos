# duka_night_fade_caution: V2 on the 2011-2019 holdout (prereg; FAIL per ~/duka/holdout.out)

| Metric | Value |
|---|---|
| Edge / variant | V2 holdout 2011-2019 (prereg) |
| Trades (n) | 3756 |
| Start | 2011-01-03 |
| End | 2020-01-01 |
| Years | 8.992 |
| Risk per trade (fraction of equity) | 0.002544 |
| Exposure (% of time) | 11.1 |
| Avg holding (h) | 5 |
| Turnover (trades/yr) | 417.7 |
| Win rate (%) | 87.75 |
| Avg win (R) | 0.05979 |
| Avg loss (R) | -0.4132 |
| Payoff ratio | 0.1447 |
| Expectancy net (R/trade) | 0.001866 |
| Expectancy net (% equity/trade) | 0.0004747 |
| Profit factor | 1.037 |
| Total net (R) | 7.01 |
| Total return (%) | 1.753 |
| CAGR at stated risk (%) | 0.1935 |
| Annualised vol (%) | 0.9325 |
| Sharpe, annualised from monthly | 0.2105 |
| Sortino, annualised from monthly | 0.2921 |
| Calmar / MAR | 0.0654 |
| Omega(0), daily | 1.043 |
| Max drawdown (R) | -11.79 |
| Max drawdown (%) | -2.959 |
| Max drawdown duration (days) | 1345 |
| Ulcer index (%) | 1.309 |
| Time under water (%) | 92.04 |
| Skew, per trade | -3.944 |
| Excess kurtosis, per trade | 15.95 |
| Skew, monthly | -0.4257 |
| Excess kurtosis, monthly | -0.3432 |
| Tail ratio (p95/p5), daily | 0.2527 |
| VaR95, daily (%) | 0.1489 |
| CVaR95, daily (%) | 0.2378 |
| Worst day (%) | -0.5081 |
| Worst month (%) | -0.5808 |
| Positive months (%) | 57.8 |
| Positive years (%) | 60 |
| Mean monthly (R) | 0.06431 |
| Newey-West t, monthly | 0.6525 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.1079, 0.2374] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.004315, 0.008059] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.7334 |
| Deflated Sharpe | 0.2366 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.1307 |
| DSR trials (n) | 232 |
| DSR trials source | 116 configs (11 prereg V0-V10 + 105 new) x 2 windows; ledger: ~/duka/RUNS.md #4-#5 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.6926 |
| PBO configs (n) | 116 |
| PBO splits (S) | 12 |
| PBO combinations | 924 |
| PBO median logit | -1.303 |
| Scrambled-dates statistic | net pips vs 2000 circular shifts of the caution flags (as holdout_eval.py) |
| Scrambled-dates percentile | 0.9895 |
| Expectancy gross (R/trade) | 0.03076 |
| Total gross (R) | 115.5 |
| Sharpe gross, annualised | 3.426 |
| Win rate gross (%) | 88.21 |
| Profit factor gross | 1.653 |
| Cost breakdown per trade (R) | mean_gross_R 0.03076; mean_comm_R 0.02889; mean_total_cost_R 0.02889; mean_net_R 0.001866 |
| Breakeven cost multiplier (x actual cost) | 1.065 |
| Breakeven cost (pips round turn) | 1.384 |
| Half split date | 2015-07-04 |
| First half mean (R/trade) | 0.005602 |
| Second half mean (R/trade) | -0.001938 |
| First half trades (n) | 1895 |
| Second half trades (n) | 1861 |
| First half Sharpe | 0.6752 |
| Second half Sharpe | -0.2132 |
| n_months | 109 |
| Net R by year | 2011 2.102; 2012 5.498; 2013 3.569; 2014 0.6822; 2015 -1.629; 2016 1.659; 2017 -3.56; 2018 -1.893; 2019 1.184; 2020 -0.6022 |
| source | ~/duka/night_conditions_full.csv; flags from holdout_eval.py copy |
| reproduced | holdout_repro.out V0-V10 rows identical to ~/duka/holdout.out (tolerance 0 pips) |
| risk per R | 0.00254 (3% / /maxDD R/, criterion-6 sizing) |
| R | net pips / 45-pip stop |
| times | exit_time = 04:00 flat time (upper bound) |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | V2 GROSS of the 1.3-pip cost (still net of IC spread) |
| Trades (n) | 3756 |
| Start | 2011-01-03 |
| End | 2020-01-01 |
| Years | 8.992 |
| Risk per trade (fraction of equity) | 0.007621 |
| Exposure (% of time) | 11.1 |
| Avg holding (h) | 5 |
| Turnover (trades/yr) | 417.7 |
| Win rate (%) | 88.21 |
| Avg win (R) | 0.08829 |
| Avg loss (R) | -0.3995 |
| Payoff ratio | 0.221 |
| Expectancy net (R/trade) | 0.03076 |
| Expectancy net (% equity/trade) | 0.02344 |
| Profit factor | 1.653 |
| Total net (R) | 115.5 |
| Total return (%) | 140.2 |
| CAGR at stated risk (%) | 10.23 |
| Annualised vol (%) | 2.829 |
| Sharpe, annualised from monthly | 3.426 |
| Sortino, annualised from monthly | 11.39 |
| Calmar / MAR | 3.518 |
| Omega(0), daily | 1.816 |
| Max drawdown (R) | -4.026 |
| Max drawdown (%) | -2.909 |
| Max drawdown duration (days) | 153 |
| Ulcer index (%) | 0.6724 |
| Time under water (%) | 59.41 |
| Skew, per trade | -3.944 |
| Excess kurtosis, per trade | 15.95 |
| Skew, monthly | -0.3055 |
| Excess kurtosis, monthly | -0.4067 |
| Tail ratio (p95/p5), daily | 0.4025 |
| VaR95, daily (%) | 0.3937 |
| CVaR95, daily (%) | 0.66 |
| Worst day (%) | -1.456 |
| Worst month (%) | -0.8594 |
| Positive months (%) | 83.49 |
| Positive years (%) | 90 |
| Mean monthly (R) | 1.06 |
| Newey-West t, monthly | 10.32 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.8775, 1.244] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.02457, 0.03695] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.03076 |
| Total gross (R) | 115.5 |
| Sharpe gross, annualised | 3.426 |
| Win rate gross (%) | 88.21 |
| Profit factor gross | 1.653 |
| Cost breakdown per trade (R) | mean_gross_R 0.03076; mean_comm_R 0.02889; mean_total_cost_R 0; mean_net_R 0.03076 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Breakeven cost (pips round turn) | n/a |
| Half split date | 2015-07-04 |
| First half mean (R/trade) | 0.03449 |
| Second half mean (R/trade) | 0.02695 |
| First half trades (n) | 1895 |
| Second half trades (n) | 1861 |
| First half Sharpe | 4.104 |
| Second half Sharpe | 2.853 |
| n_months | 109 |
| Net R by year | 2011 16.29; 2012 17.05; 2013 14.43; 2014 12.09; 2015 11.4; 2016 14.6; 2017 8.747; 2018 9.864; 2019 11.61; 2020 -0.5733 |
