# mega_grid_search_r1: AUDCAD grid candidate, NET at data cost, 2007-2025 (EXPLORATORY; holdout untouched)

| Metric | Value |
|---|---|
| Edge / variant | search r1 candidate AUDCAD grid basket (data cost) |
| Trades (n) | 267 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 1.82 |
| Avg holding (h) | 11.35 |
| Turnover (trades/yr) | 14.05 |
| Win rate (%) | 99.63 |
| Avg win (R) | 0.02197 |
| Avg loss (R) | -0.1972 |
| Payoff ratio | 0.1114 |
| Expectancy net (R/trade) | 0.02115 |
| Expectancy net (% equity/trade) | 0.02115 |
| Profit factor | 29.64 |
| Total net (R) | 5.646 |
| Total return (%) | 5.807 |
| CAGR at stated risk (%) | 0.2976 |
| Annualised vol (%) | 0.1301 |
| Sharpe, annualised from monthly | 2.284 |
| Sortino, annualised from monthly | 6.741 |
| Calmar / MAR | 1.509 |
| Omega(0), daily | 29.64 |
| Max drawdown (R) | -0.1972 |
| Max drawdown (%) | -0.1972 |
| Max drawdown duration (days) | 175 |
| Ulcer index (%) | 0.01517 |
| Time under water (%) | 2.501 |
| Skew, per trade | -1.189 |
| Excess kurtosis, per trade | 29.92 |
| Skew, monthly | 0.5116 |
| Excess kurtosis, monthly | 6.298 |
| Tail ratio (p95/p5), daily | 11.92 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 4.179e-05 |
| Worst day (%) | -0.1972 |
| Worst month (%) | -0.1921 |
| Positive months (%) | 56.14 |
| Positive years (%) | 78.95 |
| Mean monthly (R) | 0.02476 |
| Newey-West t, monthly | 8.602 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.01863, 0.03102] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.01806, 0.02376] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Deflated Sharpe | 1 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.2673 |
| DSR trials (n) | 20000 |
| DSR trials source | 20,000 real configs searched in round 1 (protocol_2026-11-08/search.log, CANDIDATE.json N_tested); round 2 added 1,000,000 (NO_CANDIDATE.json) |
| DSR SR-variance source | null variance 1/(T-1) (Lo 2002) - no grid of trial Sharpes available |
| Random-direction twin mean (R/trade) | -0.0004818 |
| Real minus twin (R/trade) | 0.02163 |
| Twin Sharpe | -0.01681 |
| Real minus twin Sharpe | 2.301 |
| Expectancy gross (R/trade) | 0.02242 |
| Total gross (R) | 5.986 |
| Sharpe gross, annualised | 2.337 |
| Win rate gross (%) | 99.63 |
| Profit factor gross | 32.71 |
| Cost breakdown per trade (R) | mean_gross_R 0.02242; mean_spread_R 0.001275; mean_swap_R 0; mean_total_cost_R 0.001275; mean_net_R 0.02115 |
| Breakeven cost multiplier (x actual cost) | 17.59 |
| Half split date | 2018-05-25 |
| First half mean (R/trade) | 0.01984 |
| Second half mean (R/trade) | 0.02233 |
| First half trades (n) | 127 |
| Second half trades (n) | 140 |
| First half Sharpe | 1.434 |
| Second half Sharpe | 3.274 |
| n_months | 228 |
| repro_vs_CANDIDATE_json | n 267; n_stored 267; t 8.624; t_stored 8.624; meanR 0.02115; meanR_stored 0.02115; identical_to_grid_sim True |
| dsr_trials_note | n_trials 20,000 (round 1). 84 NEW variants run here are reported in variants.csv; with them n = 20084 |
| Net R by year | 2007 0; 2008 0; 2009 0; 2010 0; 2011 0.1874; 2012 0.3617; 2013 0.1237; 2014 0.421; 2015 0.4434; 2016 0.4011; 2017 0.3588; 2018 0.4536; 2019 0.3783; 2020 0.4296; 2021 0.3427; 2022 0.2932; 2023 0.5184; 2024 0.6336; 2025 0.2994 |
| candidate | [20.06, 2.434, 3, 0.08941, 12.6, 0, 288] |
| source | protocol_2026-11-08/search/CANDIDATE.json |
| repro | n 267; n_stored 267; t 8.624; t_stored 8.624; meanR 0.02115; meanR_stored 0.02115; identical_to_grid_sim True |

Notes:
- swap: data mode charges NO swap (swc=0) although legs are held for days - PROTOCOL_REPORT caveat

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross |
| Trades (n) | 267 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 1.82 |
| Avg holding (h) | 11.35 |
| Turnover (trades/yr) | 14.05 |
| Win rate (%) | 99.63 |
| Avg win (R) | 0.02321 |
| Avg loss (R) | -0.1888 |
| Payoff ratio | 0.123 |
| Expectancy net (R/trade) | 0.02242 |
| Expectancy net (% equity/trade) | 0.02242 |
| Profit factor | 32.71 |
| Total net (R) | 5.986 |
| Total return (%) | 6.168 |
| CAGR at stated risk (%) | 0.3155 |
| Annualised vol (%) | 0.1348 |
| Sharpe, annualised from monthly | 2.337 |
| Sortino, annualised from monthly | 7.5 |
| Calmar / MAR | 1.672 |
| Omega(0), daily | 32.71 |
| Max drawdown (R) | -0.1888 |
| Max drawdown (%) | -0.1888 |
| Max drawdown duration (days) | 174 |
| Ulcer index (%) | 0.01367 |
| Time under water (%) | 2.481 |
| Skew, per trade | -0.7769 |
| Excess kurtosis, per trade | 27.06 |
| Skew, monthly | 0.7514 |
| Excess kurtosis, monthly | 5.554 |
| Tail ratio (p95/p5), daily | 11.28 |
| VaR95, daily (%) | -0 |
| CVaR95, daily (%) | 4.001e-05 |
| Worst day (%) | -0.1888 |
| Worst month (%) | -0.1831 |
| Positive months (%) | 56.14 |
| Positive years (%) | 78.95 |
| Mean monthly (R) | 0.02626 |
| Newey-West t, monthly | 8.776 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.01989, 0.03272] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.01948, 0.02494] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Expectancy gross (R/trade) | 0.02242 |
| Total gross (R) | 5.986 |
| Sharpe gross, annualised | 2.337 |
| Win rate gross (%) | 99.63 |
| Profit factor gross | 32.71 |
| Cost breakdown per trade (R) | mean_gross_R 0.02242; mean_spread_R 0.001275; mean_swap_R 0; mean_total_cost_R 0; mean_net_R 0.02242 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2018-05-25 |
| First half mean (R/trade) | 0.02108 |
| Second half mean (R/trade) | 0.02364 |
| First half trades (n) | 127 |
| Second half trades (n) | 140 |
| First half Sharpe | 1.481 |
| Second half Sharpe | 3.348 |
| n_months | 228 |
| Net R by year | 2007 0; 2008 0; 2009 0; 2010 0; 2011 0.1927; 2012 0.3832; 2013 0.1625; 2014 0.459; 2015 0.4656; 2016 0.4147; 2017 0.3713; 2018 0.4853; 2019 0.4193; 2020 0.4511; 2021 0.373; 2022 0.304; 2023 0.5387; 2024 0.6565; 2025 0.3094 |
