# duka_night_fade_caution/V0_baseline: V0 on the 2011-2019 holdout (prereg; FAIL per ~/duka/holdout.out)

| Metric | Value |
|---|---|
| Edge / variant | V0 holdout 2011-2019 (prereg) |
| Trades (n) | 3960 |
| Start | 2011-01-03 |
| End | 2020-01-01 |
| Years | 8.992 |
| Risk per trade (fraction of equity) | 0.002017 |
| Exposure (% of time) | 11.28 |
| Avg holding (h) | 5 |
| Turnover (trades/yr) | 440.4 |
| Win rate (%) | 87.68 |
| Avg win (R) | 0.0598 |
| Avg loss (R) | -0.4229 |
| Payoff ratio | 0.1414 |
| Expectancy net (R/trade) | 0.0003182 |
| Expectancy net (% equity/trade) | 6.418e-05 |
| Profit factor | 1.006 |
| Total net (R) | 1.26 |
| Total return (%) | 0.2235 |
| CAGR at stated risk (%) | 0.02483 |
| Annualised vol (%) | 0.768 |
| Sharpe, annualised from monthly | 0.03643 |
| Sortino, annualised from monthly | 0.04881 |
| Calmar / MAR | 0.00842 |
| Omega(0), daily | 1.007 |
| Max drawdown (R) | -14.91 |
| Max drawdown (%) | -2.949 |
| Max drawdown duration (days) | 1345 |
| Ulcer index (%) | 1.442 |
| Time under water (%) | 93.53 |
| Skew, per trade | -3.898 |
| Excess kurtosis, per trade | 15.45 |
| Skew, monthly | -0.4021 |
| Excess kurtosis, monthly | -0.3284 |
| Tail ratio (p95/p5), daily | 0.2198 |
| VaR95, daily (%) | 0.1267 |
| CVaR95, daily (%) | 0.1978 |
| Worst day (%) | -0.403 |
| Worst month (%) | -0.5278 |
| Positive months (%) | 56.88 |
| Positive years (%) | 50 |
| Mean monthly (R) | 0.01156 |
| Newey-West t, monthly | 0.1035 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.193, 0.2098] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.005861, 0.006434] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.5434 |
| Deflated Sharpe | 0.1063 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.1307 |
| DSR trials (n) | 232 |
| DSR trials source | 116 configs (11 prereg V0-V10 + 105 new) x 2 windows; ledger: ~/duka/RUNS.md #4-#5 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.6926 |
| PBO configs (n) | 116 |
| PBO splits (S) | 12 |
| PBO combinations | 924 |
| PBO median logit | -1.303 |
| Expectancy gross (R/trade) | 0.02921 |
| Total gross (R) | 115.7 |
| Sharpe gross, annualised | 3.317 |
| Win rate gross (%) | 88.11 |
| Profit factor gross | 1.601 |
| Cost breakdown per trade (R) | mean_gross_R 0.02921; mean_comm_R 0.02889; mean_total_cost_R 0.02889; mean_net_R 0.0003182 |
| Breakeven cost multiplier (x actual cost) | 1.011 |
| Breakeven cost (pips round turn) | 1.314 |
| Half split date | 2015-07-04 |
| First half mean (R/trade) | 0.004537 |
| Second half mean (R/trade) | -0.003812 |
| First half trades (n) | 1959 |
| Second half trades (n) | 2001 |
| First half Sharpe | 0.5746 |
| Second half Sharpe | -0.413 |
| n_months | 109 |
| Net R by year | 2011 2.762; 2012 5.201; 2013 1.137; 2014 1.631; 2015 -3.852; 2016 -1.259; 2017 -4.144; 2018 -1.052; 2019 1.439; 2020 -0.6022 |
| source | ~/duka/night_conditions_full.csv; flags from holdout_eval.py copy |
| reproduced | holdout_repro.out V0-V10 rows identical to ~/duka/holdout.out (tolerance 0 pips) |
| risk per R | 0.00202 (3% / /maxDD R/, criterion-6 sizing) |
| R | net pips / 45-pip stop |
| times | exit_time = 04:00 flat time (upper bound) |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | V0 GROSS of the 1.3-pip cost (still net of IC spread) |
| Trades (n) | 3960 |
| Start | 2011-01-03 |
| End | 2020-01-01 |
| Years | 8.992 |
| Risk per trade (fraction of equity) | 0.00702 |
| Exposure (% of time) | 11.28 |
| Avg holding (h) | 5 |
| Turnover (trades/yr) | 440.4 |
| Win rate (%) | 88.11 |
| Avg win (R) | 0.08832 |
| Avg loss (R) | -0.4086 |
| Payoff ratio | 0.2161 |
| Expectancy net (R/trade) | 0.02921 |
| Expectancy net (% equity/trade) | 0.0205 |
| Profit factor | 1.601 |
| Total net (R) | 115.7 |
| Total return (%) | 124.4 |
| CAGR at stated risk (%) | 9.404 |
| Annualised vol (%) | 2.695 |
| Sharpe, annualised from monthly | 3.317 |
| Sortino, annualised from monthly | 10.98 |
| Calmar / MAR | 3.358 |
| Omega(0), daily | 1.752 |
| Max drawdown (R) | -4.273 |
| Max drawdown (%) | -2.8 |
| Max drawdown duration (days) | 188 |
| Ulcer index (%) | 0.7361 |
| Time under water (%) | 60.99 |
| Skew, per trade | -3.898 |
| Excess kurtosis, per trade | 15.45 |
| Skew, monthly | -0.248 |
| Excess kurtosis, monthly | -0.4032 |
| Tail ratio (p95/p5), daily | 0.3598 |
| VaR95, daily (%) | 0.3897 |
| CVaR95, daily (%) | 0.6383 |
| Worst day (%) | -1.342 |
| Worst month (%) | -1.026 |
| Positive months (%) | 82.57 |
| Positive years (%) | 90 |
| Mean monthly (R) | 1.061 |
| Newey-West t, monthly | 9.376 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.8602, 1.267] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.02303, 0.03532] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.02921 |
| Total gross (R) | 115.7 |
| Sharpe gross, annualised | 3.317 |
| Win rate gross (%) | 88.11 |
| Profit factor gross | 1.601 |
| Cost breakdown per trade (R) | mean_gross_R 0.02921; mean_comm_R 0.02889; mean_total_cost_R 0; mean_net_R 0.02921 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Breakeven cost (pips round turn) | n/a |
| Half split date | 2015-07-04 |
| First half mean (R/trade) | 0.03343 |
| Second half mean (R/trade) | 0.02508 |
| First half trades (n) | 1959 |
| Second half trades (n) | 2001 |
| First half Sharpe | 4.137 |
| Second half Sharpe | 2.675 |
| n_months | 109 |
| Net R by year | 2011 17.26; 2012 16.81; 2013 12.52; 2014 13.76; 2015 10.01; 2016 13.21; 2017 8.48; 2018 11.66; 2019 12.5; 2020 -0.5733 |
