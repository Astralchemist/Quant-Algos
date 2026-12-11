# leadlag/H1: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | lead-lag H1 (Brent -> GBPCAD,EURCAD,AUDCAD,NZDCAD,USDCAD), NET of observed spread |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -65.53 |
| CAGR at stated risk (%) | -5.745 |
| Annualised vol (%) | 7.567 |
| Sharpe, annualised from monthly | -0.742 |
| Sortino, annualised from monthly | -0.8749 |
| Calmar / MAR | -0.08644 |
| Omega(0), daily | 0.8811 |
| Omega(0), monthly | 0.5741 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -66.46 |
| Max drawdown duration (days) | 6544 |
| Ulcer index (%) | 46.24 |
| Time under water (%) | 99.54 |
| Skew, monthly | -0.1452 |
| Excess kurtosis, monthly | -0.02563 |
| Tail ratio (p95/p5), daily | 0.9279 |
| VaR95, daily (%) | 0.7676 |
| CVaR95, daily (%) | 0.9979 |
| Worst day (%) | -2.262 |
| Worst month (%) | -5.963 |
| Positive months (%) | 44.91 |
| Positive years (%) | 27.78 |
| Mean monthly (R) | -0.004679 |
| Newey-West t, monthly | -3.191 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.007378, -0.001812] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.0008053 |
| Deflated Sharpe | 4.996e-10 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.2007 |
| DSR trials (n) | 1445 |
| DSR trials source | 2 pre-registered hypotheses (PREREGISTERED_leadlag.md) + 1444 variants of H1 here |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.6528 |
| PBO configs (n) | 240 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | -0.5891 |
| Random-direction twin mean (R/month) | -0.0009259 |
| Real minus twin (R/month) | -0.003753 |
| Twin Sharpe | -0.1487 |
| Real minus twin Sharpe | -0.5933 |
| Scrambled-dates statistic | timing null: 200 circular shifts of the daily signal (seed 20261108; own draw), %/yr; null_twin = reversed direction |
| Scrambled-dates percentile | 0.1 |
| Breakeven cost multiplier (x actual cost) | 0 |
| First half Sharpe | -1.107 |
| Second half Sharpe | -0.408 |
| n_months | 216 |
| dsr_alt_null_variance | 3.363e-11 |
| dsr_alt_sr0 | 0.229 |
| Net R by year | 2008 -0.048; 2009 -0.2089; 2010 -0.1191; 2011 -0.02915; 2012 -0.1063; 2013 0.03444; 2014 -0.1463; 2015 0.0007848; 2016 -0.1005; 2017 0.1119; 2018 -0.04271; 2019 0.01206; 2020 -0.109; 2021 0.1282; 2022 -0.05691; 2023 -0.1655; 2024 -0.06754; 2025 -0.0983 |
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
| Edge / variant | lead-lag H1, GROSS |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -36.66 |
| CAGR at stated risk (%) | -2.505 |
| Annualised vol (%) | 7.515 |
| Sharpe, annualised from monthly | -0.2997 |
| Sortino, annualised from monthly | -0.3877 |
| Calmar / MAR | -0.06433 |
| Omega(0), daily | 0.9502 |
| Omega(0), monthly | 0.8012 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -38.94 |
| Max drawdown duration (days) | 6270 |
| Ulcer index (%) | 27.53 |
| Time under water (%) | 99.07 |
| Skew, monthly | -0.1329 |
| Excess kurtosis, monthly | -0.03957 |
| Tail ratio (p95/p5), daily | 0.9571 |
| VaR95, daily (%) | 0.7465 |
| CVaR95, daily (%) | 0.9814 |
| Worst day (%) | -2.258 |
| Worst month (%) | -5.723 |
| Positive months (%) | 50 |
| Positive years (%) | 27.78 |
| Mean monthly (R) | -0.001877 |
| Newey-West t, monthly | -1.281 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.004562, 0.0009858] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.1014 |
| First half Sharpe | -0.6748 |
| Second half Sharpe | 0.04446 |
| n_months | 216 |
| Net R by year | 2008 -0.01732; 2009 -0.1786; 2010 -0.07141; 2011 -0.00355; 2012 -0.06629; 2013 0.06696; 2014 -0.1115; 2015 0.02376; 2016 -0.07854; 2017 0.1424; 2018 -0.009094; 2019 0.05194; 2020 -0.07563; 2021 0.1647; 2022 -0.02399; 2023 -0.1346; 2024 -0.02662; 2025 -0.05792 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
