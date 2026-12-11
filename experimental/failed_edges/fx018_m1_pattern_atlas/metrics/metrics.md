# atlas_m1: M1 pattern atlas, best discovery pattern (period-level)

| Metric | Value |
|---|---|
| Edge / variant | atlas best discovery key: SEASON 675 240 fade EURCAD (period-level, R = 10 pips) |
| Trades (n) | n/a |
| Start | 2011-01 |
| End | 2025-12 |
| Years | 15 |
| Risk per trade (fraction of equity) | 0.01 |
| Total net (R) | 211.9 |
| Total return (%) | -15 |
| CAGR at stated risk (%) | -1.077 |
| Annualised vol (%) | 54.89 |
| Sharpe, annualised from monthly | 0.2574 |
| Sortino, annualised from monthly | 0.4073 |
| Calmar / MAR | -0.01084 |
| Omega(0), monthly | 1.222 |
| Max drawdown (R) | -407.8 |
| Max drawdown (%) | -99.4 |
| Max drawdown duration (days) | 2922 |
| Ulcer index (%) | 62.76 |
| Time under water (%) | 75.56 |
| Skew, monthly | 0.2543 |
| Excess kurtosis, monthly | 1.475 |
| Worst month (%) | -56.64 |
| Positive months (%) | 45.56 |
| Positive years (%) | 46.67 |
| Mean monthly (R) | 1.177 |
| Newey-West t, monthly | 0.9141 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-1.551, 3.936] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.8416 |
| Deflated Sharpe | 0 |
| DSR benchmark SR0 (monthly, non-ann.) | 5.745 |
| DSR trials (n) | 4392 |
| DSR trials source | atlas.py 4,392 tests (atlas.out) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 4392 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 6.595 |
| First half Sharpe | 1.418 |
| Second half Sharpe | -1.197 |
| n_months | 180 |
| Net R by year | 2011 116.7; 2012 57.48; 2013 31.81; 2014 103.2; 2015 115.9; 2016 158.6; 2017 32.09; 2018 -41.89; 2019 -32.64; 2020 -94.93; 2021 -14.42; 2022 -5.269; 2023 -69.08; 2024 -78.44; 2025 -67.16 |
| source | re-run reruns/atlas_m1/atlas.py (copy + DAY dump), out/atlas.out, out/atlas_keys.csv |
| repro_vs_stored_atlas_keys_max_abs_diff | disc_n 0; disc_net 0; disc_t 0; val_net 0; test_net 0; test_t 0 |
| pbo_all_keys | 0 |
| status | EXPLORATORY; plan fixed in atlas/PLAN.md |
| unit | monthly sum of pooled net pips / 10 (R = 10 pips) |
| selected | SEASON 675 240 fade EURCAD (highest discovery t) |

Notes:
- period-level input only (R per month): trade metrics not available
- daily VaR/CVaR/worst day not available from monthly input
