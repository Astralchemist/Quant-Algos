# ict/SWEEP_FVG: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | ICT SWEEP_FVG H1, NET (duka-cost fallback) |
| Trades (n) | 17084 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 94.05 |
| Avg holding (h) | 29.92 |
| Turnover (trades/yr) | 899.3 |
| Win rate (%) | 36.87 |
| Avg win (R) | 1.525 |
| Avg loss (R) | -1.02 |
| Payoff ratio | 1.495 |
| Expectancy net (R/trade) | -0.08178 |
| Expectancy net (% equity/trade) | -0.08178 |
| Profit factor | 0.873 |
| Total net (R) | -1397 |
| Total return (%) | -100 |
| CAGR at stated risk (%) | -55.58 |
| Annualised vol (%) | 43.95 |
| Sharpe, annualised from monthly | -1.659 |
| Sortino, annualised from monthly | -1.638 |
| Calmar / MAR | -0.5558 |
| Omega(0), daily | 0.7558 |
| Max drawdown (R) | -1408 |
| Max drawdown (%) | -100 |
| Max drawdown duration (days) | 6888 |
| Ulcer index (%) | 95.26 |
| Time under water (%) | 99.92 |
| Skew, per trade | 0.677 |
| Excess kurtosis, per trade | -1.286 |
| Skew, monthly | -0.09459 |
| Excess kurtosis, monthly | -0.2368 |
| Tail ratio (p95/p5), daily | 0.947 |
| VaR95, daily (%) | 4.343 |
| CVaR95, daily (%) | 5.519 |
| Worst day (%) | -9.408 |
| Worst month (%) | -39.58 |
| Positive months (%) | 34.78 |
| Positive years (%) | 10 |
| Mean monthly (R) | -6.132 |
| Newey-West t, monthly | -7.229 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-7.773, -4.456] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1028, -0.06033] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 8.82e-13 |
| Deflated Sharpe | 0 |
| DSR benchmark SR0 (monthly, non-ann.) | 2.548 |
| DSR trials (n) | 1158 |
| DSR trials source | 6 pre-registered H1 cells + 6 M5 cells (PREREGISTERED_ict.md) + variants here: 1152 H1 rows total (reruns/ict/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 1002 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 5.654 |
| Random-direction twin mean (R/trade) | -0.08506 |
| Real minus twin (R/trade) | 0.003284 |
| Twin Sharpe | -1.982 |
| Real minus twin Sharpe | 0.3232 |
| Expectancy gross (R/trade) | -0.001474 |
| Total gross (R) | -25.18 |
| Sharpe gross, annualised | -0.03198 |
| Win rate gross (%) | 37.39 |
| Profit factor gross | 0.9975 |
| Cost breakdown per trade (R) | mean_gross_R -0.001474; mean_spread_R 0.0547; mean_comm_R 0.0256; mean_swap_R 0; mean_total_cost_R 0.0803; mean_net_R -0.08178 |
| Breakeven cost multiplier (x actual cost) | -0.01836 |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.07003 |
| Second half mean (R/trade) | -0.09229 |
| First half trades (n) | 8068 |
| Second half trades (n) | 9016 |
| First half Sharpe | -1.346 |
| Second half Sharpe | -1.978 |
| MAE median (R) | -1.033 |
| MAE p10 (R) | -1.535 |
| MFE median (R) | 0.9072 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.4573 |
| MAE median of winners (R) | -0.39 |
| n_months | 230 |
| Net R by year | 2007 -114.5; 2008 -33.25; 2009 -28.44; 2010 -101.1; 2011 -1.05; 2012 -94.49; 2013 -91.91; 2014 -120.1; 2015 53.06; 2016 -95.6; 2017 -147.5; 2018 -54.96; 2019 -109.6; 2020 -4.161; 2021 -81.97; 2022 -19.49; 2023 -84.93; 2024 -118.9; 2025 -149.3 |
| ledger headline | R/trade 07-16 -0.050, 17-25 -0.056 (ict.out; RUNS.md #52) |
| reproduction | reruns/ict/REPRODUCTION.md (cost source differs: h1f sealed) |
| label | pre-registered cell = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- pooled 19 pairs; risk 1% per trade (PRIOR: prereg defines R only); PBO over all H1 variant monthly-R columns, 2000 of C(16,8) CSCV splits

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | ICT SWEEP_FVG H1, GROSS |
| Trades (n) | 17084 |
| Start | 2007-01-01 |
| End | 2025-12-31 |
| Years | 19 |
| Risk per trade (fraction of equity) | 0.01 |
| Exposure (% of time) | 94.05 |
| Avg holding (h) | 29.92 |
| Turnover (trades/yr) | 899.3 |
| Win rate (%) | 37.39 |
| Avg win (R) | 1.583 |
| Avg loss (R) | -0.9476 |
| Payoff ratio | 1.67 |
| Expectancy net (R/trade) | -0.001474 |
| Expectancy net (% equity/trade) | -0.001474 |
| Profit factor | 0.9975 |
| Total net (R) | -25.18 |
| Total return (%) | -81.49 |
| CAGR at stated risk (%) | -8.497 |
| Annualised vol (%) | 42.91 |
| Sharpe, annualised from monthly | -0.03062 |
| Sortino, annualised from monthly | -0.04269 |
| Calmar / MAR | -0.09193 |
| Omega(0), daily | 0.9949 |
| Max drawdown (R) | -155 |
| Max drawdown (%) | -92.43 |
| Max drawdown duration (days) | 5647 |
| Ulcer index (%) | 75.74 |
| Time under water (%) | 99.27 |
| Skew, per trade | 0.6949 |
| Excess kurtosis, per trade | -1.291 |
| Skew, monthly | -0.07741 |
| Excess kurtosis, monthly | -0.3399 |
| Tail ratio (p95/p5), daily | 1.163 |
| VaR95, daily (%) | 4 |
| CVaR95, daily (%) | 4.768 |
| Worst day (%) | -8.347 |
| Worst month (%) | -32.37 |
| Positive months (%) | 50.43 |
| Positive years (%) | 50 |
| Mean monthly (R) | -0.1148 |
| Newey-West t, monthly | -0.1442 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-1.629, 1.391] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.02237, 0.0198] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.4468 |
| Expectancy gross (R/trade) | -0.001474 |
| Total gross (R) | -25.18 |
| Sharpe gross, annualised | -0.03198 |
| Win rate gross (%) | 37.39 |
| Profit factor gross | 0.9975 |
| Cost breakdown per trade (R) | mean_gross_R -0.001474; mean_spread_R 0.0547; mean_comm_R 0.0256; mean_swap_R 0; mean_total_cost_R 0; mean_net_R -0.001474 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2016-05-30 |
| First half mean (R/trade) | -0.003797 |
| Second half mean (R/trade) | 0.0006041 |
| First half trades (n) | 8068 |
| Second half trades (n) | 9016 |
| First half Sharpe | -0.09074 |
| Second half Sharpe | 0.02988 |
| MAE median (R) | -1.033 |
| MAE p10 (R) | -1.535 |
| MFE median (R) | 0.9072 |
| MFE p90 (R) | 2 |
| MFE median of losers (R) | 0.452 |
| MAE median of winners (R) | -0.3927 |
| n_months | 230 |
| Net R by year | 2007 -66.81; 2008 1.14; 2009 7.909; 2010 -57.13; 2011 52.7; 2012 -22.37; 2013 -19.88; 2014 -24; 2015 108.9; 2016 -35.98; 2017 -63.09; 2018 27.44; 2019 -12.78; 2020 77.99; 2021 12.56; 2022 53.22; 2023 3.28; 2024 -21.21; 2025 -48.11 |
