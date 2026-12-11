# weekly_mr_base: weekly ATR-z MR, 3 CAD/AUD pairs (EXPLORATORY, seen data)

| Metric | Value |
|---|---|
| Edge / variant | weekly_mr_base selected (168/2.5/0.1/3.5/36), NET |
| Trades (n) | 2297 |
| Start | 2011-01-01 |
| End | 2025-12-31 |
| Years | 15 |
| Risk per trade (fraction of equity) | 0.002 |
| Exposure (% of time) | 50.24 |
| Avg holding (h) | 40.32 |
| Turnover (trades/yr) | 153.1 |
| Win rate (%) | 50.59 |
| Avg win (R) | 0.8906 |
| Avg loss (R) | -0.7863 |
| Payoff ratio | 1.133 |
| Expectancy net (R/trade) | 0.06196 |
| Expectancy net (% equity/trade) | 0.01239 |
| Profit factor | 1.159 |
| Total net (R) | 142.3 |
| Total return (%) | 32.33 |
| CAGR at stated risk (%) | 1.885 |
| Annualised vol (%) | 2.754 |
| Sharpe, annualised from monthly | 0.689 |
| Sortino, annualised from monthly | 1.119 |
| Calmar / MAR | 0.3186 |
| Omega(0), daily | 1.184 |
| Max drawdown (R) | -31.19 |
| Max drawdown (%) | -5.916 |
| Max drawdown duration (days) | 1494 |
| Ulcer index (%) | 1.927 |
| Time under water (%) | 88.53 |
| Skew, per trade | 0.5204 |
| Excess kurtosis, per trade | -0.2649 |
| Skew, monthly | -0.2074 |
| Excess kurtosis, monthly | -0.09309 |
| Tail ratio (p95/p5), daily | 1.11 |
| VaR95, daily (%) | 0.2081 |
| CVaR95, daily (%) | 0.3935 |
| Worst day (%) | -1.056 |
| Worst month (%) | -2.511 |
| Positive months (%) | 58.89 |
| Positive years (%) | 73.33 |
| Mean monthly (R) | 0.7906 |
| Newey-West t, monthly | 2.793 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.2396, 1.324] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.01561, 0.1086] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9951 |
| Deflated Sharpe | 2.128e-08 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.6206 |
| DSR trials (n) | 64191 |
| DSR trials source | ledgers (see provenance) + every variant run in reruns/weekly_mr_base |
| DSR SR-variance source | variance of monthly SR across the 2289 base-cost variants (fix_pbo_dsr.py) |
| PBO (CSCV) | 0.01865 |
| PBO configs (n) | 2289 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 6.636 |
| Random-direction twin mean (R/trade) | -0.02169 |
| Real minus twin (R/trade) | 0.08365 |
| Twin Sharpe | -0.2639 |
| Real minus twin Sharpe | 0.9529 |
| Scrambled-dates statistic | mean R/trade vs 200 circular timing shifts of the signal |
| Scrambled-dates percentile | 1 |
| Expectancy gross (R/trade) | 0.09957 |
| Total gross (R) | 228.7 |
| Sharpe gross, annualised | 1.116 |
| Win rate gross (%) | 51.68 |
| Profit factor gross | 1.269 |
| Cost breakdown per trade (R) | mean_gross_R 0.09957; mean_spread_R 0.009116; mean_comm_R 0.01488; mean_swap_R 0.009047; mean_slip_R 0.004569; mean_total_cost_R 0.03761; mean_net_R 0.06196 |
| Breakeven cost multiplier (x actual cost) | 2.647 |
| Half split date | 2018-07-09 |
| First half mean (R/trade) | 0.06243 |
| Second half mean (R/trade) | 0.0615 |
| First half trades (n) | 1128 |
| Second half trades (n) | 1169 |
| First half Sharpe | 0.6533 |
| Second half Sharpe | 0.7245 |
| MAE median (R) | -0.6385 |
| MAE p10 (R) | -1.195 |
| MFE median (R) | 0.7227 |
| MFE p90 (R) | 1.644 |
| MFE median of losers (R) | 0.3262 |
| MAE median of winners (R) | -0.3166 |
| n_months | 180 |
| pbo_allvariants_incl_costs | 0 |
| dsr_allvariants_incl_costs | 2.233e-29 |
| dsr_sr0_monthly_allvariants_incl_costs | 1.06 |
| dsr_sr_variance_source_allvariants_incl_costs | variance of per-config monthly SR across the grid |
| pbo_n_configs_allvariants_incl_costs | 3489 |
| pbo_n_combos_allvariants_incl_costs | 12870 |
| pbo_logit_median_allvariants_incl_costs | 8.157 |
| Net R by year | 2011 15.82; 2012 5.993; 2013 -5.419; 2014 18.13; 2015 27.33; 2016 28.14; 2017 -18.01; 2018 2.883; 2019 10.92; 2020 -9.025; 2021 28.41; 2022 9.976; 2023 22.31; 2024 -3.652; 2025 8.519 |
| family | weekly ATR-z mean reversion, GBPCAD/EURCAD/AUDCAD, H1, 2011-01..2025-12 (2026 sealed, cut) |
| rule | z(168) of close; enter next open when /z/>=2.5 (fade); exit z crosses 0.1, stop 3.5 ATR, max 36 bars |
| costs | IC spread table by minute + $7/lot commission + 0.15 pip/side slip + IC swap (MT5 sign) |
| status | EXPLORATORY (seen data) |
| trades_file | metrics/weekly_mr_base/trades.csv (from reruns/weekly_mr_base/run_wmr.py) |
| ledger_check | n=2297 mean +0.0620 R expected (results/true_r_trades.csv entries < 2026) |
| dsr_trials_breakdown | 11-05 scan configs (REPORT.md count table sum, RUNS.md inconsistency #1) 60062; exit study variants (RUNS.md #16) 450; environment conditions (~170, RUNS.md #17 / ENVIRONMENT.md) 170; final_eval scenarios (results/final_eval_fixed.txt) 12; gate_compare gates x costs (AGENT_NOTES_CLAUDE.md s.7) 8; variants run here (existing re-implemented + new) 3489 |
| pbo_existing_grid | 0.2483 |
| pbo_existing_grid_n | 1320 |
| timing_null_median_mean_R | -0.03263 |
| timing_null_p95_mean_R | -0.01935 |
| variants_existing | 1868 |
| variants_new | 1621 |
| lhs_sample | 1500 of 4,180,377,600 |

Notes:
- PBO/DSR recomputed on base-cost variants only (fix_pbo_dsr.py); the *_allvariants_incl_costs fields mixed in cost-multiplier rows.

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS (zero cost, same trades) |
| Trades (n) | 2297 |
| Start | 2011-01-01 |
| End | 2025-12-31 |
| Years | 15 |
| Risk per trade (fraction of equity) | 0.002 |
| Exposure (% of time) | 50.24 |
| Avg holding (h) | 40.32 |
| Turnover (trades/yr) | 153.1 |
| Win rate (%) | 51.68 |
| Avg win (R) | 0.91 |
| Avg loss (R) | -0.7671 |
| Payoff ratio | 1.186 |
| Expectancy net (R/trade) | 0.09957 |
| Expectancy net (% equity/trade) | 0.01991 |
| Profit factor | 1.269 |
| Total net (R) | 228.7 |
| Total return (%) | 57.28 |
| CAGR at stated risk (%) | 3.065 |
| Annualised vol (%) | 2.734 |
| Sharpe, annualised from monthly | 1.116 |
| Sortino, annualised from monthly | 2.022 |
| Calmar / MAR | 0.678 |
| Omega(0), daily | 1.312 |
| Max drawdown (R) | -23.74 |
| Max drawdown (%) | -4.52 |
| Max drawdown duration (days) | 615 |
| Ulcer index (%) | 1.245 |
| Time under water (%) | 83.67 |
| Skew, per trade | 0.5229 |
| Excess kurtosis, per trade | -0.2746 |
| Skew, monthly | -0.1831 |
| Excess kurtosis, monthly | -0.04905 |
| Tail ratio (p95/p5), daily | 1.175 |
| VaR95, daily (%) | 0.1984 |
| CVaR95, daily (%) | 0.3766 |
| Worst day (%) | -1.03 |
| Worst month (%) | -2.418 |
| Positive months (%) | 64.44 |
| Positive years (%) | 86.67 |
| Mean monthly (R) | 1.271 |
| Newey-West t, monthly | 4.542 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.7249, 1.8] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.05314, 0.1462] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.09957 |
| Total gross (R) | 228.7 |
| Sharpe gross, annualised | 1.116 |
| Win rate gross (%) | 51.68 |
| Profit factor gross | 1.269 |
| Cost breakdown per trade (R) | mean_gross_R 0.09957; mean_spread_R 0; mean_comm_R 0; mean_swap_R 0; mean_slip_R 0; mean_total_cost_R 0; mean_net_R 0.09957 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-07-09 |
| First half mean (R/trade) | 0.09677 |
| Second half mean (R/trade) | 0.1023 |
| First half trades (n) | 1128 |
| Second half trades (n) | 1169 |
| First half Sharpe | 1.022 |
| Second half Sharpe | 1.212 |
| MAE median (R) | -0.6385 |
| MAE p10 (R) | -1.195 |
| MFE median (R) | 0.7227 |
| MFE p90 (R) | 1.644 |
| MFE median of losers (R) | 0.3143 |
| MAE median of winners (R) | -0.3225 |
| n_months | 180 |
| Net R by year | 2011 19.07; 2012 12.2; 2013 0.2754; 2014 24.58; 2015 31.65; 2016 32.66; 2017 -12.18; 2018 8.195; 2019 16.29; 2020 -2.941; 2021 34.93; 2022 15.3; 2023 28.17; 2024 5.295; 2025 15.23 |
