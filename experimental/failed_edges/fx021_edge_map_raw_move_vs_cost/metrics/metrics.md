# mega_edge_map: selected cell, NET = move - 1 worst-case cost (EXPLORATORY, seen data)

| Metric | Value |
|---|---|
| Edge / variant | edge map cell 'zfade L24 z2.5' H=168h (best discovery edge/cost) |
| Trades (n) | 11188 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 99.98 |
| Avg holding (h) | 235.4 |
| Turnover (trades/yr) | 588.9 |
| Win rate (%) | 46.16 |
| Avg win (R) | 8.356 |
| Avg loss (R) | -8.235 |
| Payoff ratio | 1.015 |
| Expectancy net (R/trade) | -0.5767 |
| Expectancy net (% equity/trade) | -0.05767 |
| Profit factor | 0.8699 |
| Total net (R) | -6452 |
| Total return (%) | -99.93 |
| CAGR at stated risk (%) | -31.68 |
| Annualised vol (%) | 31.37 |
| Sharpe, annualised from monthly | -1.082 |
| Sortino, annualised from monthly | -1.208 |
| Calmar / MAR | -0.3169 |
| Omega(0), daily | 0.8153 |
| Max drawdown (R) | -6660 |
| Max drawdown (%) | -99.95 |
| Max drawdown duration (days) | 6368 |
| Ulcer index (%) | 85.62 |
| Time under water (%) | 99.54 |
| Skew, per trade | 0.1594 |
| Excess kurtosis, per trade | 7.609 |
| Skew, monthly | 0.0276 |
| Excess kurtosis, monthly | 1.355 |
| Tail ratio (p95/p5), daily | 0.9052 |
| VaR95, daily (%) | 3.336 |
| CVaR95, daily (%) | 5.116 |
| Worst day (%) | -27.89 |
| Worst month (%) | -28.42 |
| Positive months (%) | 37.28 |
| Positive years (%) | 15.79 |
| Mean monthly (R) | -28.3 |
| Newey-West t, monthly | -4.933 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-39.01, -17.59] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.8323, -0.3248] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 3.265e-06 |
| Deflated Sharpe | 0 |
| DSR benchmark SR0 (monthly, non-ann.) | 4.356 |
| DSR trials (n) | 960 |
| DSR trials source | 306 stored cells (mega_sweep/CONCLUSIONS.md) + 654 NEW cells run here |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.05385 |
| PBO configs (n) | 306 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| Random-direction twin mean (R/trade) | -0.9409 |
| Real minus twin (R/trade) | 0.3641 |
| Twin Sharpe | -1.862 |
| Real minus twin Sharpe | 0.7794 |
| Expectancy gross (R/trade) | 0.4233 |
| Total gross (R) | 4736 |
| Sharpe gross, annualised | 0.7961 |
| Win rate gross (%) | 51.53 |
| Profit factor gross | 1.108 |
| Cost breakdown per trade (R) | mean_gross_R 0.4233; mean_total_cost_R 1; mean_net_R -0.5767 |
| Breakeven cost multiplier (x actual cost) | 0.4233 |
| Half split date | 2016-07-06 |
| First half mean (R/trade) | -0.2829 |
| Second half mean (R/trade) | -0.8561 |
| First half trades (n) | 5453 |
| Second half trades (n) | 5735 |
| First half Sharpe | -0.4951 |
| Second half Sharpe | -1.865 |
| n_months | 228 |
| pbo_incl_new_cells | 0.007148 |
| Net R by year | 2007 -155.9; 2008 -260.5; 2009 81.52; 2010 -314.8; 2011 -242.6; 2012 -621; 2013 16.28; 2014 -271; 2015 -208; 2016 122.8; 2017 -276.6; 2018 -690.2; 2019 -226; 2020 -702.4; 2021 -667.9; 2022 -843.2; 2023 -704.9; 2024 -476.8; 2025 -11.17 |
| selection | highest discovery edge/cost among the 306 stored cells (source ranking) |
| repro_vs_stored_pkl | disc_edge_cost 0; chk_edge_cost 0; disc_t 0; per_year 0; null_edge_cost_note null uses a different RNG draw order here (new cells interleaved) - not compared; n_cells_matched 306; n_cells_stored 306 |
| stored | ~/Development/algo-scan/mega_sweep/edge_map.pkl |
| status | EXPLORATORY (seen data) |

Notes:
- units: 1 R = 1 worst-case round-trip cost of that event (cost unit); risk 0.1% equity per cost unit (scale choice)
- events overlap across pairs; per pair non-overlapping (source rule)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | GROSS (raw move) |
| Trades (n) | 11188 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 99.98 |
| Avg holding (h) | 235.4 |
| Turnover (trades/yr) | 588.9 |
| Win rate (%) | 51.53 |
| Avg win (R) | 8.433 |
| Avg loss (R) | -8.094 |
| Payoff ratio | 1.042 |
| Expectancy net (R/trade) | 0.4233 |
| Expectancy net (% equity/trade) | 0.04233 |
| Profit factor | 1.108 |
| Total net (R) | 4736 |
| Total return (%) | 5108 |
| CAGR at stated risk (%) | 23.13 |
| Annualised vol (%) | 31.31 |
| Sharpe, annualised from monthly | 0.7961 |
| Sortino, annualised from monthly | 1.316 |
| Calmar / MAR | 0.4144 |
| Omega(0), daily | 1.162 |
| Max drawdown (R) | -707 |
| Max drawdown (%) | -55.82 |
| Max drawdown duration (days) | 2040 |
| Ulcer index (%) | 21.82 |
| Time under water (%) | 92.36 |
| Skew, per trade | 0.1594 |
| Excess kurtosis, per trade | 7.609 |
| Skew, monthly | 0.02467 |
| Excess kurtosis, monthly | 1.425 |
| Tail ratio (p95/p5), daily | 1.106 |
| VaR95, daily (%) | 2.974 |
| CVaR95, daily (%) | 4.732 |
| Worst day (%) | -27.29 |
| Worst month (%) | -23.82 |
| Positive months (%) | 64.47 |
| Positive years (%) | 68.42 |
| Mean monthly (R) | 20.77 |
| Newey-West t, monthly | 3.657 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [10.25, 31.47] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [0.1677, 0.6752] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.9997 |
| Expectancy gross (R/trade) | 0.4233 |
| Total gross (R) | 4736 |
| Sharpe gross, annualised | 0.7961 |
| Win rate gross (%) | 51.53 |
| Profit factor gross | 1.108 |
| Cost breakdown per trade (R) | mean_gross_R 0.4233; mean_total_cost_R 0; mean_net_R 0.4233 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-07-06 |
| First half mean (R/trade) | 0.7171 |
| Second half mean (R/trade) | 0.1439 |
| First half trades (n) | 5453 |
| Second half trades (n) | 5735 |
| First half Sharpe | 1.168 |
| Second half Sharpe | 0.3518 |
| n_months | 228 |
| Net R by year | 2007 368.1; 2008 267.5; 2009 603.5; 2010 225.2; 2011 360.4; 2012 -16.04; 2013 621.3; 2014 340; 2015 400; 2016 726.8; 2017 334.4; 2018 -86.16; 2019 382; 2020 -103.4; 2021 -59.91; 2022 -240.2; 2023 -92.91; 2024 125.2; 2025 579.8 |
