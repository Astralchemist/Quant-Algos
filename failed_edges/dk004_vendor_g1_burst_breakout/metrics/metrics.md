# duka_Vendor-G1: burst breakout X2.0-P0-E1 (middle prereg cell), 2023-2024 holdout (FAIL in source)

| Metric | Value |
|---|---|
| Edge / variant | X2.0-P0-E1 prereg, 2023-2024 holdout |
| Trades (n) | 238 |
| Start | 2023-01-04 |
| End | 2024-12-30 |
| Years | 1.988 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 0.009114 |
| Avg holding (h) | 0.006678 |
| Turnover (trades/yr) | 119.7 |
| Win rate (%) | 66.39 |
| Avg win (R) | 0.1589 |
| Avg loss (R) | -0.6608 |
| Payoff ratio | 0.2405 |
| Expectancy net (R/trade) | -0.1166 |
| Expectancy net (% equity/trade) | -0.1166 |
| Profit factor | 0.475 |
| Total net (R) | -27.75 |
| Total return (%) | -24.41 |
| CAGR at stated risk (%) | -13.13 |
| Annualised vol (%) | 4.959 |
| Sharpe, annualised from monthly | -2.798 |
| Sortino, annualised from monthly | -2.25 |
| Calmar / MAR | -0.5351 |
| Omega(0), daily | 0.4566 |
| Max drawdown (R) | -28 |
| Max drawdown (%) | -24.54 |
| Max drawdown duration (days) | 726 |
| Ulcer index (%) | 15.99 |
| Time under water (%) | 100 |
| Skew, per trade | -1.14 |
| Excess kurtosis, per trade | -0.3468 |
| Skew, monthly | -0.1576 |
| Excess kurtosis, monthly | -0.8754 |
| Tail ratio (p95/p5), daily | 0.1628 |
| VaR95, daily (%) | 0.8372 |
| CVaR95, daily (%) | 0.9822 |
| Worst day (%) | -1.637 |
| Worst month (%) | -3.917 |
| Positive months (%) | 20.83 |
| Positive years (%) | 0 |
| Mean monthly (R) | -1.156 |
| Newey-West t, monthly | -4.355 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-1.619, -0.7208] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1686, -0.06208] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 8.167e-05 |
| Deflated Sharpe | 1.654e-06 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.1887 |
| DSR trials (n) | 132 |
| DSR trials source | 132 variants run here incl. 18 prereg x 2 cost runs; ledger ~/duka/RUNS.md #9-#10 |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.1485 |
| PBO configs (n) | 132 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 0.9534 |
| Expectancy gross (R/trade) | -0.05049 |
| Total gross (R) | -12.02 |
| Sharpe gross, annualised | -1.31 |
| Win rate gross (%) | 66.39 |
| Profit factor gross | 0.7473 |
| Cost breakdown per trade (R) | mean_gross_R -0.05049; mean_spread_R 0.03511; mean_comm_R 0.03101; mean_total_cost_R 0.06612; mean_net_R -0.1166 |
| Breakeven cost multiplier (x actual cost) | -0.7636 |
| Half split date | 2024-01-02 |
| First half mean (R/trade) | -0.1119 |
| Second half mean (R/trade) | -0.1209 |
| First half trades (n) | 113 |
| Second half trades (n) | 125 |
| First half Sharpe | -2.146 |
| Second half Sharpe | -3.728 |
| MAE median (R) | -0.2669 |
| MAE p10 (R) | -0.9706 |
| MFE median (R) | 0.2012 |
| MFE p90 (R) | 0.3027 |
| MFE median of losers (R) | 0.05242 |
| MAE median of winners (R) | -0.1163 |
| n_months | 24 |
| Net R by year | 2023 -12.64; 2024 -15.11 |
| reproduction | see reruns/duka_Vendor-G1/hg_check.out vs ~/duka/gold_holdout.out, gold_trail.out |
| R | $/lot / (SL 2.5 x 100 oz + $8) |
| risk | 1% per trade (stated; the source sizes to 3% DD) |
| PBO periods | daily, S=16, 2000 combos sampled |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross |
| Trades (n) | 238 |
| Start | 2023-01-04 |
| End | 2024-12-30 |
| Years | 1.988 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 0.009114 |
| Avg holding (h) | 0.006678 |
| Turnover (trades/yr) | 119.7 |
| Win rate (%) | 66.39 |
| Avg win (R) | 0.2249 |
| Avg loss (R) | -0.5944 |
| Payoff ratio | 0.3784 |
| Expectancy net (R/trade) | -0.05049 |
| Expectancy net (% equity/trade) | -0.05049 |
| Profit factor | 0.7473 |
| Total net (R) | -12.02 |
| Total return (%) | -11.52 |
| CAGR at stated risk (%) | -5.968 |
| Annualised vol (%) | 4.587 |
| Sharpe, annualised from monthly | -1.31 |
| Sortino, annualised from monthly | -1.406 |
| Calmar / MAR | -0.4519 |
| Omega(0), daily | 0.7335 |
| Max drawdown (R) | -13.98 |
| Max drawdown (%) | -13.21 |
| Max drawdown duration (days) | 726 |
| Ulcer index (%) | 8.197 |
| Time under water (%) | 100 |
| Skew, per trade | -1.141 |
| Excess kurtosis, per trade | -0.3428 |
| Skew, monthly | -0.007628 |
| Excess kurtosis, monthly | -0.9014 |
| Tail ratio (p95/p5), daily | 0.249 |
| VaR95, daily (%) | 0.7105 |
| CVaR95, daily (%) | 0.9387 |
| Worst day (%) | -1.506 |
| Worst month (%) | -2.834 |
| Positive months (%) | 37.5 |
| Positive years (%) | 0 |
| Mean monthly (R) | -0.5007 |
| Newey-West t, monthly | -2.069 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.9081, -0.1156] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1024, 0.004149] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.03744 |
| Expectancy gross (R/trade) | -0.05049 |
| Total gross (R) | -12.02 |
| Sharpe gross, annualised | -1.31 |
| Win rate gross (%) | 66.39 |
| Profit factor gross | 0.7473 |
| Cost breakdown per trade (R) | mean_gross_R -0.05049; mean_spread_R 0.03511; mean_comm_R 0.03101; mean_total_cost_R 0; mean_net_R -0.05049 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2024-01-02 |
| First half mean (R/trade) | -0.04575 |
| Second half mean (R/trade) | -0.05477 |
| First half trades (n) | 113 |
| Second half trades (n) | 125 |
| First half Sharpe | -0.9473 |
| Second half Sharpe | -1.825 |
| MAE median (R) | -0.2669 |
| MAE p10 (R) | -0.9706 |
| MFE median (R) | 0.2012 |
| MFE p90 (R) | 0.3027 |
| MFE median of losers (R) | 0.05242 |
| MAE median of winners (R) | -0.1163 |
| n_months | 24 |
| Net R by year | 2023 -5.17; 2024 -6.846 |
