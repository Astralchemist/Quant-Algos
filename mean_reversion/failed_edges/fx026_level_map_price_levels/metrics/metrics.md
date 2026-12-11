# level_map: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | Level map best discovery cell PIV_R1 TOUCH bounce 72h (unit = round-trip cost) |
| Trades (n) | 39483 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 99.99 |
| Avg holding (h) | 100.1 |
| Turnover (trades/yr) | 2078 |
| Win rate (%) | 49.18 |
| Avg win (R) | 55.05 |
| Avg loss (R) | -51.78 |
| Payoff ratio | 1.063 |
| Expectancy net (R/trade) | 0.766 |
| Expectancy net (% equity/trade) | 0.0766 |
| Profit factor | 1.029 |
| Total net (R) | 3.024e+04 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -100 |
| Annualised vol (%) | 771.2 |
| Sharpe, annualised from monthly | 0.2064 |
| Sortino, annualised from monthly | 0.3395 |
| Calmar / MAR | -1 |
| Omega(0), daily | 1.053 |
| Max drawdown (R) | -3.044e+04 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 2309 |
| Ulcer index (%) | 99.88 |
| Time under water (%) | 97.26 |
| Skew, per trade | 1.296 |
| Excess kurtosis, per trade | 21.92 |
| Skew, monthly | 1.382 |
| Excess kurtosis, monthly | 8.71 |
| Tail ratio (p95/p5), daily | 0.9626 |
| VaR95, daily (%) | 53.91 |
| CVaR95, daily (%) | 80.48 |
| Worst day (%) | -225 |
| Worst month (%) | -660.8 |
| Positive months (%) | 53.07 |
| Positive years (%) | 47.37 |
| Mean monthly (R) | 132.6 |
| Newey-West t, monthly | 0.8724 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-169, 456.9] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.6844, 2.247] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.8244 |
| Deflated Sharpe | 7.376e-64 |
| DSR benchmark SR0 (monthly, non-ann.) | 1.135 |
| DSR trials (n) | 1026 |
| DSR trials source | 570 pre-registered cells (PREREGISTERED_level_map.md) + 456 new horizon cells = 1026 (null map not counted) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.0105 |
| PBO configs (n) | 1026 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.071 |
| Random-direction twin mean (R/trade) | -0.07629 |
| Real minus twin (R/trade) | 0.8423 |
| Twin Sharpe | -0.02676 |
| Real minus twin Sharpe | 0.2331 |
| Expectancy gross (R/trade) | 1.766 |
| Total gross (R) | 6.973e+04 |
| Sharpe gross, annualised | 0.4773 |
| Win rate gross (%) | 50.01 |
| Profit factor gross | 1.068 |
| Cost breakdown per trade (R) | mean_gross_R 1.766; mean_total_cost_R 1; mean_net_R 0.766 |
| Breakeven cost multiplier (x actual cost) | 1.766 |
| Half split date | 2016-07-03 |
| First half mean (R/trade) | 3.088 |
| Second half mean (R/trade) | -1.41 |
| First half trades (n) | 19103 |
| Second half trades (n) | 20380 |
| First half Sharpe | 0.6803 |
| Second half Sharpe | -0.5303 |
| n_months | 228 |
| Net R by year | 2007 -6870; 2008 2.494e+04; 2009 6935; 2010 1.54e+04; 2011 -3020; 2012 -6261; 2013 -5713; 2014 3899; 2015 1.127e+04; 2016 1.741e+04; 2017 -7760; 2018 3213; 2019 1603; 2020 -1.309e+04; 2021 1930; 2022 -2346; 2023 -0.01847; 2024 -6264; 2025 -5035 |
| ledger headline | 0 PASS, 0 CANDIDATE of 570 cells; best real PIV_R1 bounce 72h edge/cost 3.90 disc, -0.48 chk (level_map.out; RUNS.md #37) |
| selected cell | best discovery edge/cost (as listed first in level_map.out) - selection on discovery is the prereg's own ranking |
| label | pre-registered map = confirmatory FAIL; new horizons EXPLORATORY (seen data) |

Notes:
- R here = cost units (1 = realistic round trip); risk_pct 0.001 per cost unit is a PRIOR used only for % metrics; events overlap (72 h holds, 19 pairs pooled); null_twin = same cell on pseudo-levels (prereg null)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | PIV_R1 TOUCH bounce 72h GROSS |
| Trades (n) | 39483 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 99.99 |
| Avg holding (h) | 100.1 |
| Turnover (trades/yr) | 2078 |
| Win rate (%) | 50.01 |
| Avg win (R) | 55.13 |
| Avg loss (R) | -51.66 |
| Payoff ratio | 1.067 |
| Expectancy net (R/trade) | 1.766 |
| Expectancy net (% equity/trade) | 0.1766 |
| Profit factor | 1.068 |
| Total net (R) | 6.973e+04 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -100 |
| Annualised vol (%) | 768.9 |
| Sharpe, annualised from monthly | 0.4773 |
| Sortino, annualised from monthly | 0.8397 |
| Calmar / MAR | -1 |
| Omega(0), daily | 1.127 |
| Max drawdown (R) | -1.791e+04 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 2309 |
| Ulcer index (%) | 99.87 |
| Time under water (%) | 95.14 |
| Skew, per trade | 1.296 |
| Excess kurtosis, per trade | 21.92 |
| Skew, monthly | 1.392 |
| Excess kurtosis, monthly | 8.831 |
| Tail ratio (p95/p5), daily | 0.9902 |
| VaR95, daily (%) | 53.15 |
| CVaR95, daily (%) | 79.4 |
| Worst day (%) | -223.8 |
| Worst month (%) | -640.8 |
| Positive months (%) | 56.58 |
| Positive years (%) | 52.63 |
| Mean monthly (R) | 305.8 |
| Newey-West t, monthly | 2.021 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [5.953, 629.1] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.3156, 3.247] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9874 |
| Expectancy gross (R/trade) | 1.766 |
| Total gross (R) | 6.973e+04 |
| Sharpe gross, annualised | 0.4773 |
| Win rate gross (%) | 50.01 |
| Profit factor gross | 1.068 |
| Cost breakdown per trade (R) | mean_gross_R 1.766; mean_total_cost_R 0; mean_net_R 1.766 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-03 |
| First half mean (R/trade) | 4.088 |
| Second half mean (R/trade) | -0.4104 |
| First half trades (n) | 19103 |
| Second half trades (n) | 20380 |
| First half Sharpe | 0.9023 |
| Second half Sharpe | -0.1548 |
| n_months | 228 |
| Net R by year | 2007 -4980; 2008 2.673e+04; 2009 8812; 2010 1.724e+04; 2011 -981.2; 2012 -4068; 2013 -3527; 2014 6018; 2015 1.338e+04; 2016 1.957e+04; 2017 -5581; 2018 5369; 2019 3703; 2020 -1.091e+04; 2021 4103; 2022 -257; 2023 2131; 2024 -4149; 2025 -2873 |
