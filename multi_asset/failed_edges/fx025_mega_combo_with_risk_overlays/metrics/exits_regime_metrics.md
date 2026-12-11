# exits_regime: weekly MR 19 pairs, best pick-period exit x gate, base cost (EXPLORATORY)

| Metric | Value |
|---|---|
| Edge / variant | weekly MR 19 pairs, X0 base (z-exit/36 bars/SL) / G1 ranging (ER<median) |
| Trades (n) | 4488 |
| Start | 2011-01-01 |
| End | 2025-12-31 |
| Years | 15 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | n/a |
| Avg holding (h) | n/a |
| Turnover (trades/yr) | 299.2 |
| Win rate (%) | 47.62 |
| Avg win (R) | 0.8532 |
| Avg loss (R) | -0.7906 |
| Payoff ratio | 1.079 |
| Expectancy net (R/trade) | -0.007889 |
| Expectancy net (% equity/trade) | -0.007889 |
| Profit factor | 0.981 |
| Total net (R) | -35.4 |
| Total return (%) | -42.89 |
| CAGR at stated risk (%) | -3.667 |
| Annualised vol (%) | 20.63 |
| Sharpe, annualised from monthly | -0.1144 |
| Sortino, annualised from monthly | -0.1604 |
| Calmar / MAR | -0.05664 |
| Omega(0), daily | 0.9745 |
| Max drawdown (R) | -87.66 |
| Max drawdown (%) | -64.74 |
| Max drawdown duration (days) | 4943 |
| Ulcer index (%) | 44.61 |
| Time under water (%) | 99.08 |
| Skew, per trade | 0.5665 |
| Excess kurtosis, per trade | -0.01503 |
| Skew, monthly | 0.1434 |
| Excess kurtosis, monthly | 0.0549 |
| Tail ratio (p95/p5), daily | 1.027 |
| VaR95, daily (%) | 2.033 |
| CVaR95, daily (%) | 2.956 |
| Worst day (%) | -9.194 |
| Worst month (%) | -15.66 |
| Positive months (%) | 48.33 |
| Positive years (%) | 46.67 |
| Mean monthly (R) | -0.1967 |
| Newey-West t, monthly | -0.4581 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-1.016, 0.6174] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.0416, 0.02671] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.3297 |
| Deflated Sharpe | 2.967e-09 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.403 |
| DSR trials (n) | 40 |
| DSR trials source | 40 exit x gate x cost rows (exits_regime.py) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 20 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| Half split date | 2018-07-04 |
| First half mean (R/trade) | -0.00762 |
| Second half mean (R/trade) | -0.008166 |
| First half trades (n) | 2276 |
| Second half trades (n) | 2212 |
| First half Sharpe | -0.1146 |
| Second half Sharpe | -0.1142 |
| n_months | 180 |
| repro_max_abs_diff_vs_stored_csv | base 0; stress 0 |
| Net R by year | 2011 3.591; 2012 -5.228; 2013 -9.196; 2014 -25.83; 2015 29.59; 2016 -28.33; 2017 16.13; 2018 13.81; 2019 -23.67; 2020 -27.69; 2021 4.165; 2022 8.695; 2023 25.86; 2024 -13.16; 2025 -4.129 |
| selection | highest pick-period (2011-18) monthly Sharpe at base cost (source sort order) |
| stored | mega_sweep/exits_base.csv |

Notes:
- exit_time = ENTRY time: exits_regime.py keeps only entry timestamps (source books by entry)
