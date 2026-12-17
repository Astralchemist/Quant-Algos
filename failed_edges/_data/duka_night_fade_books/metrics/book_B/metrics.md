# book B: B GBPCAD + B EURAUD + B USDCAD

| Metric | Value |
|---|---|
| Edge / variant | book B (per-pair B rules), 2006-2025 |
| Trades (n) | 6992 |
| Start | 2006-01-03 |
| End | 2025-12-31 |
| Years | 19.99 |
| Risk per trade (fraction of equity) | 0.001184 |
| Exposure (% of time) | 3.882 |
| Avg holding (h) | 1.242 |
| Turnover (trades/yr) | 349.7 |
| Win rate (%) | 80.15 |
| Avg win (R) | 0.09646 |
| Avg loss (R) | -0.3894 |
| Payoff ratio | 0.2477 |
| Expectancy net (R/trade) | 1.538e-05 |
| Expectancy net (% equity/trade) | 1.821e-06 |
| Profit factor | 1 |
| Total net (R) | 0.1075 |
| Total return (%) | -0.0177 |
| CAGR at stated risk (%) | -0.0008853 |
| Annualised vol (%) | 0.5974 |
| Sharpe, annualised from monthly | 0.001066 |
| Sortino, annualised from monthly | 0.001401 |
| Calmar / MAR | -0.0003008 |
| Omega(0), daily | 1 |
| Max drawdown (R) | -25.34 |
| Max drawdown (%) | -2.943 |
| Max drawdown duration (days) | 5647 |
| Ulcer index (%) | 1.618 |
| Time under water (%) | 99.54 |
| Skew, per trade | -2.818 |
| Excess kurtosis, per trade | 8.076 |
| Skew, monthly | -0.6991 |
| Excess kurtosis, monthly | 1.219 |
| Tail ratio (p95/p5), daily | 0.3853 |
| VaR95, daily (%) | 0.07951 |
| CVaR95, daily (%) | 0.1202 |
| Worst day (%) | -0.3728 |
| Worst month (%) | -0.681 |
| Positive months (%) | 52.5 |
| Positive years (%) | 55 |
| Mean monthly (R) | 0.0004481 |
| Newey-West t, monthly | 0.004516 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.2, 0.1925] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.006288, 0.005966] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.5019 |
| Deflated Sharpe | 1.176e-136 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.608 |
| DSR trials (n) | 3152 |
| DSR trials source | 3152 = 3107 engine configs (grid_cfg.csv) + ledger {'caution V0-V10 (duka #5)': 11, 'cost variants (duka #6)': 18, 'books A/B rules (duka #11)': 5, 'in-sample design V0-V10 (duka #4)': 11} |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| Expectancy gross (R/trade) | 0.04727 |
| Total gross (R) | 330.5 |
| Sharpe gross, annualised | 3.298 |
| Win rate gross (%) | 82.35 |
| Profit factor gross | 1.725 |
| Cost breakdown per trade (R) | mean_gross_R 0.04727; mean_spread_R 0.01539; mean_comm_R 0.02572; mean_swap_R 0.006147; mean_total_cost_R 0.04726; mean_net_R 1.538e-05 |
| Breakeven cost multiplier (x actual cost) | 1 |
| Half split date | 2016-01-02 |
| First half mean (R/trade) | -0.004203 |
| Second half mean (R/trade) | 0.003677 |
| First half trades (n) | 3249 |
| Second half trades (n) | 3743 |
| First half Sharpe | -0.271 |
| Second half Sharpe | 0.2729 |
| MAE median (R) | -0.1117 |
| MAE p10 (R) | -0.61 |
| MFE median (R) | 0.1389 |
| MFE p90 (R) | 0.235 |
| MFE median of losers (R) | 0.07667 |
| MAE median of winners (R) | -0.07472 |
| n_months | 240 |
| Net R by year | 2006 -0.9981; 2007 -4.077; 2008 -12.31; 2009 0.3962; 2010 0.6332; 2011 0.1715; 2012 1.469; 2013 -1.178; 2014 0.2844; 2015 1.957; 2016 -0.3614; 2017 2.048; 2018 -2.108; 2019 0.9891; 2020 -8.986; 2021 12.07; 2022 9.995; 2023 -3.578; 2024 -5.189; 2025 8.888 |
| trial count for DSR | 3152 = 3107 engine configs (grid_cfg.csv) + ledger {'caution V0-V10 (duka #5)': 11, 'cost variants (duka #6)': 18, 'books A/B rules (duka #11)': 5, 'in-sample design V0-V10 (duka #4)': 11} |
| PBO | CSCV S=16, 3000 of 12870 combos, 3107 configs with >=50 trades, monthly pooled 3-pair net R 2006-2025 |
| engine | nf_engine.py (numba port of ~/duka/sim_candles.py / cost_eval.py), check: validate.csv vs ~/duka/cost_holdout.out & full_test.out |
| R | net pips / stop pips |
| risk | 3% / /max DD in R/ over 2006-2025 (source's 3%-DD sizing) |
