# leadlag/H2: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | lead-lag H2 (Nasdaq -> AUDJPY,EURJPY,GBPJPY,AUDUSD,NZDUSD), NET of observed spread |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -51.11 |
| CAGR at stated risk (%) | -3.897 |
| Annualised vol (%) | 7.792 |
| Sharpe, annualised from monthly | -0.4708 |
| Sortino, annualised from monthly | -0.6585 |
| Calmar / MAR | -0.06669 |
| Omega(0), daily | 0.9275 |
| Omega(0), monthly | 0.6967 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -58.43 |
| Max drawdown duration (days) | 5175 |
| Ulcer index (%) | 37.71 |
| Time under water (%) | 95.83 |
| Skew, monthly | 0.8665 |
| Excess kurtosis, monthly | 2.539 |
| Tail ratio (p95/p5), daily | 0.9713 |
| VaR95, daily (%) | 0.823 |
| CVaR95, daily (%) | 1.13 |
| Worst day (%) | -3.457 |
| Worst month (%) | -6.122 |
| Positive months (%) | 38.43 |
| Positive years (%) | 33.33 |
| Mean monthly (R) | -0.003057 |
| Newey-West t, monthly | -1.965 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.005957, -2.659e-05] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.03091 |
| Deflated Sharpe | 1.14e-05 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.1723 |
| DSR trials (n) | 1445 |
| DSR trials source | 2 pre-registered hypotheses (PREREGISTERED_leadlag.md) + 1444 variants of H2 here |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.528 |
| PBO configs (n) | 240 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | -0.09135 |
| Random-direction twin mean (R/month) | -0.003136 |
| Real minus twin (R/month) | 7.859e-05 |
| Twin Sharpe | -0.4937 |
| Real minus twin Sharpe | 0.02282 |
| Scrambled-dates statistic | timing null: 200 circular shifts of the daily signal (seed 20261108; own draw), %/yr; null_twin = reversed direction |
| Scrambled-dates percentile | 0.48 |
| Breakeven cost multiplier (x actual cost) | 0.01269 |
| First half Sharpe | -0.4071 |
| Second half Sharpe | -0.5355 |
| n_months | 216 |
| dsr_alt_null_variance | 2.655e-07 |
| dsr_alt_sr0 | 0.229 |
| Net R by year | 2008 0.1265; 2009 -0.005824; 2010 -0.1046; 2011 0.1106; 2012 -0.1348; 2013 -0.05594; 2014 -0.1038; 2015 0.00892; 2016 -0.1333; 2017 -0.095; 2018 0.006062; 2019 -0.1809; 2020 -0.04535; 2021 0.0131; 2022 0.1193; 2023 -0.06602; 2024 -0.06587; 2025 -0.05335 |
| ledger headline | H1 Brent->CAD -5.4 %/yr t -3.20 (gross -2.2); H2 Nasdaq->risk FX -3.5 %/yr t -1.89 (gross +0.05) (leadlag_clean.out; RUNS.md #49) |
| label | prereg rule = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- period-level input only (pct per month): trade metrics not available
- dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x (mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
- unit: fraction of capital; 10% vol target per pair; spread = median observed (as source)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | lead-lag H2, GROSS |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -4.303 |
| CAGR at stated risk (%) | -0.244 |
| Annualised vol (%) | 7.699 |
| Sharpe, annualised from monthly | 0.006125 |
| Sortino, annualised from monthly | 0.009725 |
| Calmar / MAR | -0.006705 |
| Omega(0), daily | 1.001 |
| Omega(0), monthly | 1.005 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -36.4 |
| Max drawdown duration (days) | 5175 |
| Ulcer index (%) | 20.33 |
| Time under water (%) | 93.98 |
| Skew, monthly | 0.8874 |
| Excess kurtosis, monthly | 2.58 |
| Tail ratio (p95/p5), daily | 1.006 |
| VaR95, daily (%) | 0.8009 |
| CVaR95, daily (%) | 1.105 |
| Worst day (%) | -3.437 |
| Worst month (%) | -5.885 |
| Positive months (%) | 45.83 |
| Positive years (%) | 44.44 |
| Mean monthly (R) | 3.929e-05 |
| Newey-West t, monthly | 0.02576 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.002758, 0.003013] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.5103 |
| First half Sharpe | -0.02181 |
| Second half Sharpe | 0.03534 |
| n_months | 216 |
| Net R by year | 2008 0.1505; 2009 0.01471; 2010 -0.08184; 2011 0.1395; 2012 -0.09717; 2013 -0.02306; 2014 -0.05765; 2015 0.04003; 2016 -0.1005; 2017 -0.04913; 2018 0.05223; 2019 -0.1292; 2020 0.002104; 2021 0.06134; 2022 0.1531; 2023 -0.03072; 2024 -0.02647; 2025 -0.009246 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
