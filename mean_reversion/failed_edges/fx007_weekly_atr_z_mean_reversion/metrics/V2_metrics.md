# weekly_mr_holdout16 V2

| Metric | Value |
|---|---|
| Edge / variant | weekly_mr_holdout16 V2 |
| Trades (n) | 12415 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 82.81 |
| Avg holding (h) | 41.38 |
| Turnover (trades/yr) | 653.4 |
| Win rate (%) | 46.98 |
| Avg win (R) | 0.782 |
| Avg loss (R) | -0.7483 |
| Payoff ratio | 1.045 |
| Expectancy net (R/trade) | -0.02945 |
| Expectancy net (% equity/trade) | -0.02945 |
| Profit factor | 0.9258 |
| Total net (R) | -365.6 |
| Total return (%) | -98.44 |
| CAGR at stated risk (%) | -19.67 |
| Annualised vol (%) | 34.41 |
| Sharpe, annualised from monthly | -0.5591 |
| Sortino, annualised from monthly | -0.6745 |
| Calmar / MAR | -0.1973 |
| Omega(0), daily | 0.896 |
| Max drawdown (R) | -489.2 |
| Max drawdown (%) | -99.71 |
| Max drawdown duration (days) | 6803 |
| Ulcer index (%) | 92.26 |
| Time under water (%) | 99.7 |
| Skew, per trade | 0.5173 |
| Excess kurtosis, per trade | -0.4005 |
| Skew, monthly | -0.3272 |
| Excess kurtosis, monthly | -0.1759 |
| Tail ratio (p95/p5), daily | 0.8654 |
| VaR95, daily (%) | 3.611 |
| CVaR95, daily (%) | 5.59 |
| Worst day (%) | -24.4 |
| Worst month (%) | -27.64 |
| Positive months (%) | 45.18 |
| Positive years (%) | 26.32 |
| Mean monthly (R) | -1.604 |
| Newey-West t, monthly | -2.446 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-2.842, -0.3292] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.05333, -0.00617] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.00651 |
| Deflated Sharpe | 6.831e-46 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.7598 |
| DSR trials (n) | 61333 |
| DSR trials source | see dsr_trials |
| DSR SR-variance source | variance of monthly SR across the 236 base-cost variants (fix_pbo_dsr.py) |
| PBO (CSCV) | 0.005051 |
| PBO configs (n) | 236 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 4.766 |
| Random-direction twin mean (R/trade) | -0.04426 |
| Real minus twin (R/trade) | 0.01481 |
| Twin Sharpe | -1.215 |
| Real minus twin Sharpe | 0.6558 |
| Expectancy gross (R/trade) | 0.01379 |
| Total gross (R) | 171.3 |
| Sharpe gross, annualised | 0.265 |
| Win rate gross (%) | 48.98 |
| Profit factor gross | 1.037 |
| Cost breakdown per trade (R) | mean_gross_R 0.01379; mean_spread_R 0.008579; mean_comm_R 0.01107; mean_swap_R 0.0196; mean_slip_R 0.003994; mean_total_cost_R 0.04324; mean_net_R -0.02945 |
| Breakeven cost multiplier (x actual cost) | 0.319 |
| Half split date | 2016-07-07 |
| First half mean (R/trade) | -0.04687 |
| Second half mean (R/trade) | -0.009446 |
| First half trades (n) | 6636 |
| Second half trades (n) | 5779 |
| First half Sharpe | -0.8854 |
| Second half Sharpe | -0.1871 |
| MAE median (R) | -0.6461 |
| MAE p10 (R) | -1.182 |
| MFE median (R) | 0.6087 |
| MFE p90 (R) | 1.531 |
| MFE median of losers (R) | 0.2971 |
| MAE median of winners (R) | -0.3058 |
| n_months | 228 |
| pbo_allvariants_incl_costs | 0 |
| dsr_allvariants_incl_costs | 8.849e-142 |
| dsr_sr0_monthly_allvariants_incl_costs | 1.485 |
| dsr_sr_variance_source_allvariants_incl_costs | variance of per-config monthly SR across the grid |
| pbo_n_configs_allvariants_incl_costs | 629 |
| pbo_n_combos_allvariants_incl_costs | 12870 |
| pbo_logit_median_allvariants_incl_costs | 6.444 |
| Net R by year | 2007 -78.77; 2008 -28.16; 2009 -29.99; 2010 -23.87; 2011 -82.55; 2012 -16.19; 2013 12.47; 2014 -31.33; 2015 -4.134; 2016 -70; 2017 17.88; 2018 -38.95; 2019 -1.825; 2020 -37.82; 2021 -39.99; 2022 -0.2716; 2023 50.57; 2024 1.895; 2025 35.42 |
| family | weekly ATR-z MR, 16 fresh pairs (holdout_mp), H1 2007-2025, pre-registered holdout |
| variant | V2 |
| rule | z(168) /z/>=2.5 fade, exit z 0.1, stop 3.5 ATR, 36 bars; gate ATR/price>=0.12% and /z/<=3.2 |
| costs | IC-style spread table (mp_eval.py SPREAD) + $7/lot + 0.15 pip slip/side + swap (3 IC pairs, else -1 pip/night) |
| ledger | holdout_mp/mp_holdout.out: n 12415, mean R -0.029 |
| status | pre-registered test FAILED (source); this battery: post-hoc description |
| dsr_trials | 61333 = 629 variants here + V1/V2 + 60702 family-history trials (run_wmr.LEDGER_TRIALS) |
| pbo_all_variants | 0 |

Notes:
- PBO/DSR recomputed on base-cost variants only (fix_pbo_dsr.py); the *_allvariants_incl_costs fields mixed in cost-multiplier rows.

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS |
| Trades (n) | 12415 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 82.81 |
| Avg holding (h) | 41.38 |
| Turnover (trades/yr) | 653.4 |
| Win rate (%) | 48.98 |
| Avg win (R) | 0.7943 |
| Avg loss (R) | -0.7355 |
| Payoff ratio | 1.08 |
| Expectancy net (R/trade) | 0.01379 |
| Expectancy net (% equity/trade) | 0.01379 |
| Profit factor | 1.037 |
| Total net (R) | 171.3 |
| Total return (%) | 233.6 |
| CAGR at stated risk (%) | 6.547 |
| Annualised vol (%) | 34.01 |
| Sharpe, annualised from monthly | 0.265 |
| Sortino, annualised from monthly | 0.3793 |
| Calmar / MAR | 0.07662 |
| Omega(0), daily | 1.053 |
| Max drawdown (R) | -157.2 |
| Max drawdown (%) | -85.44 |
| Max drawdown duration (days) | 5726 |
| Ulcer index (%) | 67.04 |
| Time under water (%) | 96.55 |
| Skew, per trade | 0.5067 |
| Excess kurtosis, per trade | -0.4178 |
| Skew, monthly | -0.3312 |
| Excess kurtosis, monthly | -0.109 |
| Tail ratio (p95/p5), daily | 0.9531 |
| VaR95, daily (%) | 3.354 |
| CVaR95, daily (%) | 5.364 |
| Worst day (%) | -23.85 |
| Worst month (%) | -26.27 |
| Positive months (%) | 54.82 |
| Positive years (%) | 52.63 |
| Mean monthly (R) | 0.7512 |
| Newey-West t, monthly | 1.133 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.5207, 2.038] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.01019, 0.03728] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.8722 |
| Expectancy gross (R/trade) | 0.01379 |
| Total gross (R) | 171.3 |
| Sharpe gross, annualised | 0.265 |
| Win rate gross (%) | 48.98 |
| Profit factor gross | 1.037 |
| Cost breakdown per trade (R) | mean_gross_R 0.01379; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_slip_R 0; mean_total_cost_R 0; mean_net_R 0.01379 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-07 |
| First half mean (R/trade) | -0.01017 |
| Second half mean (R/trade) | 0.04131 |
| First half trades (n) | 6636 |
| Second half trades (n) | 5779 |
| First half Sharpe | -0.1917 |
| Second half Sharpe | 0.8102 |
| MAE median (R) | -0.6461 |
| MAE p10 (R) | -1.182 |
| MFE median (R) | 0.6087 |
| MFE p90 (R) | 1.531 |
| MFE median of losers (R) | 0.2867 |
| MAE median of winners (R) | -0.3141 |
| n_months | 228 |
| Net R by year | 2007 -57.06; 2008 -8.091; 2009 -10.7; 2010 0.5615; 2011 -54.78; 2012 15.24; 2013 40.32; 2014 -3.841; 2015 24.67; 2016 -39.69; 2017 50.6; 2018 -6.138; 2019 27.98; 2020 -5.817; 2021 -9.933; 2022 31.22; 2023 79.55; 2024 33.5; 2025 63.68 |
