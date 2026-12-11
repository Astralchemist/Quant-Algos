# weekly_mr_holdout16 V1

| Metric | Value |
|---|---|
| Edge / variant | weekly_mr_holdout16 V1 |
| Trades (n) | 15169 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 88.35 |
| Avg holding (h) | 39.72 |
| Turnover (trades/yr) | 798.3 |
| Win rate (%) | 45.5 |
| Avg win (R) | 0.8357 |
| Avg loss (R) | -0.7819 |
| Payoff ratio | 1.069 |
| Expectancy net (R/trade) | -0.04592 |
| Expectancy net (% equity/trade) | -0.04592 |
| Profit factor | 0.8922 |
| Total net (R) | -696.6 |
| Total return (%) | -99.95 |
| CAGR at stated risk (%) | -33.13 |
| Annualised vol (%) | 39.22 |
| Sharpe, annualised from monthly | -0.9347 |
| Sortino, annualised from monthly | -1.056 |
| Calmar / MAR | -0.3314 |
| Omega(0), daily | 0.8451 |
| Max drawdown (R) | -744.9 |
| Max drawdown (%) | -99.99 |
| Max drawdown duration (days) | 6804 |
| Ulcer index (%) | 93.61 |
| Time under water (%) | 99.66 |
| Skew, per trade | 0.6108 |
| Excess kurtosis, per trade | -0.3154 |
| Skew, monthly | -0.2326 |
| Excess kurtosis, monthly | -0.5028 |
| Tail ratio (p95/p5), daily | 0.7885 |
| VaR95, daily (%) | 4.346 |
| CVaR95, daily (%) | 6.837 |
| Worst day (%) | -24.41 |
| Worst month (%) | -31.07 |
| Positive months (%) | 37.72 |
| Positive years (%) | 21.05 |
| Mean monthly (R) | -3.055 |
| Newey-West t, monthly | -3.957 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-4.496, -1.6] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.06898, -0.02338] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1.741e-05 |
| Deflated Sharpe | 1.676e-56 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.7598 |
| DSR trials (n) | 61333 |
| DSR trials source | see dsr_trials |
| DSR SR-variance source | variance of monthly SR across the 236 base-cost variants (fix_pbo_dsr.py) |
| PBO (CSCV) | 0.005051 |
| PBO configs (n) | 236 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 4.766 |
| Random-direction twin mean (R/trade) | -0.05322 |
| Real minus twin (R/trade) | 0.007298 |
| Twin Sharpe | -1.298 |
| Real minus twin Sharpe | 0.3635 |
| Expectancy gross (R/trade) | 0.004625 |
| Total gross (R) | 70.16 |
| Sharpe gross, annualised | 0.09605 |
| Win rate gross (%) | 47.77 |
| Profit factor gross | 1.012 |
| Cost breakdown per trade (R) | mean_gross_R 0.004625; mean_spread_R 0.01018; mean_comm_R 0.01301; mean_swap_R 0.02247; mean_slip_R 0.004887; mean_total_cost_R 0.05055; mean_net_R -0.04592 |
| Breakeven cost multiplier (x actual cost) | 0.09151 |
| Half split date | 2016-07-07 |
| First half mean (R/trade) | -0.05736 |
| Second half mean (R/trade) | -0.03459 |
| First half trades (n) | 7547 |
| Second half trades (n) | 7622 |
| First half Sharpe | -1.149 |
| Second half Sharpe | -0.719 |
| MAE median (R) | -0.6903 |
| MAE p10 (R) | -1.212 |
| MFE median (R) | 0.6354 |
| MFE p90 (R) | 1.607 |
| MFE median of losers (R) | 0.3124 |
| MAE median of winners (R) | -0.3175 |
| n_months | 228 |
| pbo_allvariants_incl_costs | 0 |
| dsr_allvariants_incl_costs | 7.283e-160 |
| dsr_sr0_monthly_allvariants_incl_costs | 1.485 |
| dsr_sr_variance_source_allvariants_incl_costs | variance of per-config monthly SR across the grid |
| pbo_n_configs_allvariants_incl_costs | 629 |
| pbo_n_combos_allvariants_incl_costs | 12870 |
| pbo_logit_median_allvariants_incl_costs | 6.444 |
| Net R by year | 2007 -97.97; 2008 -20.4; 2009 -33.38; 2010 -23.46; 2011 -49.28; 2012 -52.58; 2013 8.813; 2014 -87.93; 2015 -30.06; 2016 -85.54; 2017 3.728; 2018 -48.96; 2019 -34.17; 2020 -54.52; 2021 -59.66; 2022 -14.34; 2023 29.28; 2024 -50.89; 2025 4.764 |
| family | weekly ATR-z MR, 16 fresh pairs (holdout_mp), H1 2007-2025, pre-registered holdout |
| variant | V1 |
| rule | z(168) /z/>=2.5 fade, exit z 0.1, stop 3.5 ATR, 36 bars |
| costs | IC-style spread table (mp_eval.py SPREAD) + $7/lot + 0.15 pip slip/side + swap (3 IC pairs, else -1 pip/night) |
| ledger | holdout_mp/mp_holdout.out: n 15169, mean R -0.046 |
| status | pre-registered test FAILED (source); this battery: post-hoc description |
| dsr_trials | 61333 = 629 variants here + V1/V2 + 60702 family-history trials (run_wmr.LEDGER_TRIALS) |
| pbo_all_variants | 0 |

Notes:
- PBO/DSR recomputed on base-cost variants only (fix_pbo_dsr.py); the *_allvariants_incl_costs fields mixed in cost-multiplier rows.

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS |
| Trades (n) | 15169 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 88.35 |
| Avg holding (h) | 39.72 |
| Turnover (trades/yr) | 798.3 |
| Win rate (%) | 47.77 |
| Avg win (R) | 0.8481 |
| Avg loss (R) | -0.7667 |
| Payoff ratio | 1.106 |
| Expectancy net (R/trade) | 0.004625 |
| Expectancy net (% equity/trade) | 0.004625 |
| Profit factor | 1.012 |
| Total net (R) | 70.16 |
| Total return (%) | 1.914 |
| CAGR at stated risk (%) | 0.09985 |
| Annualised vol (%) | 38.44 |
| Sharpe, annualised from monthly | 0.09605 |
| Sortino, annualised from monthly | 0.1349 |
| Calmar / MAR | 0.001088 |
| Omega(0), daily | 1.017 |
| Max drawdown (R) | -168.2 |
| Max drawdown (%) | -91.79 |
| Max drawdown duration (days) | 6006 |
| Ulcer index (%) | 78.66 |
| Time under water (%) | 98.79 |
| Skew, per trade | 0.5999 |
| Excess kurtosis, per trade | -0.3329 |
| Skew, monthly | -0.2395 |
| Excess kurtosis, monthly | -0.4802 |
| Tail ratio (p95/p5), daily | 0.8958 |
| VaR95, daily (%) | 4.039 |
| CVaR95, daily (%) | 6.51 |
| Worst day (%) | -23.85 |
| Worst month (%) | -26.2 |
| Positive months (%) | 50.88 |
| Positive years (%) | 52.63 |
| Mean monthly (R) | 0.3077 |
| Newey-West t, monthly | 0.4071 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-1.13, 1.755] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.01852, 0.0273] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.6614 |
| Expectancy gross (R/trade) | 0.004625 |
| Total gross (R) | 70.16 |
| Sharpe gross, annualised | 0.09605 |
| Win rate gross (%) | 47.77 |
| Profit factor gross | 1.012 |
| Cost breakdown per trade (R) | mean_gross_R 0.004625; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_slip_R 0; mean_total_cost_R 0; mean_net_R 0.004625 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-07 |
| First half mean (R/trade) | -0.01514 |
| Second half mean (R/trade) | 0.02419 |
| First half trades (n) | 7547 |
| Second half trades (n) | 7622 |
| First half Sharpe | -0.3031 |
| Second half Sharpe | 0.5023 |
| MAE median (R) | -0.6903 |
| MAE p10 (R) | -1.212 |
| MFE median (R) | 0.6354 |
| MFE p90 (R) | 1.607 |
| MFE median of losers (R) | 0.3011 |
| MAE median of winners (R) | -0.3268 |
| n_months | 228 |
| Net R by year | 2007 -69.09; 2008 0.8784; 2009 -11.36; 2010 3.093; 2011 -18.35; 2012 -3.583; 2013 44.83; 2014 -34.16; 2015 3.069; 2016 -49.32; 2017 47.9; 2018 -4.116; 2019 22.07; 2020 -7.446; 2021 -4.265; 2022 23.34; 2023 69.68; 2024 4.725; 2025 52.26 |
