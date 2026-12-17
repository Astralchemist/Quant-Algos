# mega_combo: weekly MR (19 pairs) + night fade, full overlay stack, BASE cost (EXPLORATORY)

| Metric | Value |
|---|---|
| Edge / variant | + drawdown brake (full stack) (base cost) |
| Trades (n) | n/a |
| Start | 2011-01 |
| End | 2025-12 |
| Years | 15 |
| Risk per trade (fraction of equity) | 0.005 |
| Total net (R) | -14.06 |
| Total return (%) | -7.055 |
| CAGR at stated risk (%) | -0.4865 |
| Annualised vol (%) | 1.951 |
| Sharpe, annualised from monthly | -0.2402 |
| Sortino, annualised from monthly | -0.3052 |
| Calmar / MAR | -0.04014 |
| Omega(0), monthly | 0.8113 |
| Max drawdown (R) | -25.37 |
| Max drawdown (%) | -12.12 |
| Max drawdown duration (days) | 4901 |
| Ulcer index (%) | 8.18 |
| Time under water (%) | 93.89 |
| Skew, monthly | -0.6312 |
| Excess kurtosis, monthly | 2.349 |
| VaR95, daily (%) | 0.196 |
| CVaR95, daily (%) | 0.3878 |
| Worst day (%) | -1.69 |
| Worst month (%) | -2.25 |
| Positive months (%) | 40 |
| Positive years (%) | 26.67 |
| Mean monthly (R) | -0.0781 |
| Newey-West t, monthly | -0.9919 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.2287, 0.07384] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.1721 |
| Deflated Sharpe | 0.0003783 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.1775 |
| DSR trials (n) | 65 |
| First half Sharpe | -0.2529 |
| Second half Sharpe | -0.235 |
| n_months | 180 |
| dsr_note | no grid of trial Sharpes; n_trials = rows run here |
| repro_max_abs_diff_vs_stored_combo_csv | base 0; stress 0 |
| Net R by year | 2011 1.778; 2012 6.778; 2013 -2.206; 2014 -4.303; 2015 -0.2781; 2016 -9.298; 2017 -2.45; 2018 -2.214; 2019 -1.118; 2020 -0.3813; 2021 6.381; 2022 1.068; 2023 -2.637; 2024 -3.151; 2025 -2.026 |
| selected | + drawdown brake (full stack) (source's final row) |
| unit | daily stream R, 0.5% equity per R (source) |
| stored | ~/Development/algo-scan/mega_sweep/combo_base.csv / combo_stress.csv |
| stress_cost_sharpe | 0.2582 |

Notes:
- period-level input only (R per month): trade metrics not available
- daily VaR/CVaR/worst day not available from monthly input
