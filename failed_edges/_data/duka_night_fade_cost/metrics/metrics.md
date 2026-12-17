# duka_night_fade_cost: cost variant X4-M-C7 (base execution), prereg holdout 2006-2010

| Metric | Value |
|---|---|
| Edge / variant | X4-M-C7 prereg holdout 2006-2010 (FAIL in source) |
| Trades (n) | 1775 |
| Start | 2006-01-03 |
| End | 2010-12-31 |
| Years | 4.989 |
| Risk per trade (fraction of equity) | 0.001063 |
| Exposure (% of time) | 2.476 |
| Avg holding (h) | 0.7074 |
| Turnover (trades/yr) | 355.8 |
| Win rate (%) | 89.41 |
| Avg win (R) | 0.06589 |
| Avg loss (R) | -0.6619 |
| Payoff ratio | 0.09955 |
| Expectancy net (R/trade) | -0.01119 |
| Expectancy net (% equity/trade) | -0.00119 |
| Profit factor | 0.8403 |
| Total net (R) | -19.87 |
| Total return (%) | -2.096 |
| CAGR at stated risk (%) | -0.4238 |
| Annualised vol (%) | 0.5486 |
| Sharpe, annualised from monthly | -0.7699 |
| Sortino, annualised from monthly | -0.8468 |
| Calmar / MAR | -0.1432 |
| Omega(0), daily | 0.8236 |
| Max drawdown (R) | -28.22 |
| Max drawdown (%) | -2.96 |
| Max drawdown duration (days) | 1690 |
| Ulcer index (%) | 1.89 |
| Time under water (%) | 97.85 |
| Skew, per trade | -3.399 |
| Excess kurtosis, per trade | 10.19 |
| Skew, monthly | -1.608 |
| Excess kurtosis, monthly | 5.598 |
| Tail ratio (p95/p5), daily | 0.2106 |
| VaR95, daily (%) | 0.09748 |
| CVaR95, daily (%) | 0.1159 |
| Worst day (%) | -0.3137 |
| Worst month (%) | -0.7325 |
| Positive months (%) | 41.67 |
| Positive years (%) | 20 |
| Mean monthly (R) | -0.3311 |
| Newey-West t, monthly | -1.594 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.8012, 0.07145] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02497, 0.001987] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.02333 |
| Deflated Sharpe | 1.476e-60 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.607 |
| DSR trials (n) | 3125 |
| DSR trials source | 18 prereg cost variants + engine grid |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| Expectancy gross (R/trade) | 0.0292 |
| Total gross (R) | 51.83 |
| Sharpe gross, annualised | 2.173 |
| Win rate gross (%) | 90.25 |
| Profit factor gross | 1.47 |
| Cost breakdown per trade (R) | mean_gross_R 0.0292; mean_spread_R 0.01597; mean_comm_R 0.0219; mean_swap_R 0.002528; mean_total_cost_R 0.04039; mean_net_R -0.01119 |
| Breakeven cost multiplier (x actual cost) | 0.7229 |
| Half split date | 2008-07-03 |
| First half mean (R/trade) | -0.02617 |
| Second half mean (R/trade) | -0.001324 |
| First half trades (n) | 705 |
| Second half trades (n) | 1070 |
| First half Sharpe | -1.189 |
| Second half Sharpe | -0.2256 |
| MAE median (R) | -0.08778 |
| MAE p10 (R) | -0.6667 |
| MFE median (R) | 0.1111 |
| MFE p90 (R) | 0.2 |
| MFE median of losers (R) | 0.045 |
| MAE median of winners (R) | -0.07222 |
| n_months | 60 |
| Net R by year | 2006 -0.437; 2007 -8.099; 2008 -13.37; 2009 -4.057; 2010 6.096 |
| source table | ~/duka/cost_holdout.out |
| trial count for DSR | 3152 = 3107 engine configs (grid_cfg.csv) + ledger {'caution V0-V10 (duka #5)': 11, 'cost variants (duka #6)': 18, 'books A/B rules (duka #11)': 5, 'in-sample design V0-V10 (duka #4)': 11} |
| PBO | CSCV S=16, 3000 of 12870 combos, 3107 configs with >=50 trades, monthly pooled 3-pair net R 2006-2025 |
| engine | nf_engine.py (numba port of ~/duka/sim_candles.py / cost_eval.py), check: validate.csv vs ~/duka/cost_holdout.out & full_test.out |
| R | net pips / stop pips |
| risk | 3% / /max DD in R/ over 2006-2025 (source's 3%-DD sizing) |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross |
| Trades (n) | 1775 |
| Start | 2006-01-03 |
| End | 2010-12-31 |
| Years | 4.989 |
| Risk per trade (fraction of equity) | 0.001063 |
| Exposure (% of time) | 2.476 |
| Avg holding (h) | 0.7074 |
| Turnover (trades/yr) | 355.8 |
| Win rate (%) | 90.25 |
| Avg win (R) | 0.1011 |
| Avg loss (R) | -0.6368 |
| Payoff ratio | 0.1588 |
| Expectancy net (R/trade) | 0.0292 |
| Expectancy net (% equity/trade) | 0.003104 |
| Profit factor | 1.47 |
| Total net (R) | 51.83 |
| Total return (%) | 5.657 |
| CAGR at stated risk (%) | 1.109 |
| Annualised vol (%) | 0.5071 |
| Sharpe, annualised from monthly | 2.173 |
| Sortino, annualised from monthly | 4.17 |
| Calmar / MAR | 1.323 |
| Omega(0), daily | 1.557 |
| Max drawdown (R) | -8.056 |
| Max drawdown (%) | -0.8387 |
| Max drawdown duration (days) | 430 |
| Ulcer index (%) | 0.2239 |
| Time under water (%) | 67.33 |
| Skew, per trade | -3.351 |
| Excess kurtosis, per trade | 10.09 |
| Skew, monthly | -1.036 |
| Excess kurtosis, monthly | 4.237 |
| Tail ratio (p95/p5), daily | 0.3731 |
| VaR95, daily (%) | 0.07723 |
| CVaR95, daily (%) | 0.102 |
| Worst day (%) | -0.2512 |
| Worst month (%) | -0.5206 |
| Positive months (%) | 73.33 |
| Positive years (%) | 100 |
| Mean monthly (R) | 0.8638 |
| Newey-West t, monthly | 3.992 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.3921, 1.326] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.01668, 0.04118] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9993 |
| Expectancy gross (R/trade) | 0.0292 |
| Total gross (R) | 51.83 |
| Sharpe gross, annualised | 2.173 |
| Win rate gross (%) | 90.25 |
| Profit factor gross | 1.47 |
| Cost breakdown per trade (R) | mean_gross_R 0.0292; mean_spread_R 0.01597; mean_comm_R 0.0219; mean_swap_R 0.002528; mean_total_cost_R 0; mean_net_R 0.0292 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2008-07-03 |
| First half mean (R/trade) | 0.01892 |
| Second half mean (R/trade) | 0.03597 |
| First half trades (n) | 705 |
| Second half trades (n) | 1070 |
| First half Sharpe | 1.143 |
| Second half Sharpe | 3.536 |
| MAE median (R) | -0.08778 |
| MAE p10 (R) | -0.6667 |
| MFE median (R) | 0.1111 |
| MFE p90 (R) | 0.2 |
| MFE median of losers (R) | 0.04 |
| MAE median of winners (R) | -0.07667 |
| n_months | 60 |
| Net R by year | 2006 9.628; 2007 5.203; 2008 1.173; 2009 10; 2010 25.82 |
