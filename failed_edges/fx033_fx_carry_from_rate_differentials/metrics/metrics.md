# fx_carry: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | H1 FX carry (prereg), NET of observed spread |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -1.097 |
| CAGR at stated risk (%) | -0.06126 |
| Annualised vol (%) | 3.902 |
| Sharpe, annualised from monthly | 0.003821 |
| Sortino, annualised from monthly | 0.005051 |
| Calmar / MAR | -0.004171 |
| Omega(0), daily | 1.001 |
| Omega(0), monthly | 1.003 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -14.69 |
| Max drawdown duration (days) | 5965 |
| Ulcer index (%) | 8.774 |
| Time under water (%) | 99.07 |
| Skew, monthly | -0.676 |
| Excess kurtosis, monthly | 1.624 |
| Tail ratio (p95/p5), daily | 0.9003 |
| VaR95, daily (%) | 0.3942 |
| CVaR95, daily (%) | 0.6013 |
| Worst day (%) | -1.61 |
| Worst month (%) | -4.821 |
| Positive months (%) | 51.39 |
| Positive years (%) | 50 |
| Mean monthly (R) | 1.242e-05 |
| Newey-West t, monthly | 0.01567 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.001617, 0.001419] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.5064 |
| Deflated Sharpe | 0.1403 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.07473 |
| DSR trials (n) | 1728 |
| DSR trials source | 1 pre-registered H1 rule (PREREGISTERED_fxcarry_indextrend.md) + 1727 variants here |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.7719 |
| PBO configs (n) | 288 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | -0.3853 |
| Random-direction twin mean (R/month) | -7.71e-05 |
| Real minus twin (R/month) | 8.953e-05 |
| Twin Sharpe | -0.02372 |
| Real minus twin Sharpe | 0.02754 |
| Scrambled-dates statistic | timing null: 200 circular shifts of weekly carry weights (seed 20261108), %/yr; null_twin = anti-carry |
| Scrambled-dates percentile | 0.295 |
| Breakeven cost multiplier (x actual cost) | 1.384 |
| First half Sharpe | -0.2285 |
| Second half Sharpe | 0.3292 |
| n_months | 216 |
| dsr_alt_null_variance | 0.0003493 |
| dsr_alt_sr0 | 0.2324 |
| cost_breakdown_mean_daily_pct | price -0.006006; rate_accrual 0.006212; spread -0.0001483 |
| Net R by year | 2008 -0.1434; 2009 0.0589; 2010 -0.002975; 2011 0.003204; 2012 0.02566; 2013 -0.02522; 2014 0.01425; 2015 -0.02052; 2016 -0.002138; 2017 -0.01315; 2018 -0.002486; 2019 0.01069; 2020 -0.01691; 2021 0.02358; 2022 0.003716; 2023 0.02292; 2024 0.06663; 2025 -2.676e-05 |
| ledger headline | H1 total -0.01 %/yr t -0.01; accrual +1.61, price -1.62 %/yr (fxcarry_indextrend.out; RUNS.md #48) |
| label | prereg H1 = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- period-level input only (pct per month): trade metrics not available
- dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x (mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
- unit: fraction of capital, 10% vol target per pair; FX swap = FRED 3m rate differential (as prereg)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | H1 FX carry, GROSS (no spread) |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2025-12 |
| Years | 18 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | -0.4032 |
| CAGR at stated risk (%) | -0.02244 |
| Annualised vol (%) | 3.902 |
| Sharpe, annualised from monthly | 0.01377 |
| Sortino, annualised from monthly | 0.01824 |
| Calmar / MAR | -0.001531 |
| Omega(0), daily | 1.002 |
| Omega(0), monthly | 1.011 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -14.66 |
| Max drawdown duration (days) | 5965 |
| Ulcer index (%) | 8.529 |
| Time under water (%) | 99.07 |
| Skew, monthly | -0.6753 |
| Excess kurtosis, monthly | 1.621 |
| Tail ratio (p95/p5), daily | 0.9017 |
| VaR95, daily (%) | 0.394 |
| CVaR95, daily (%) | 0.6011 |
| Worst day (%) | -1.608 |
| Worst month (%) | -4.816 |
| Positive months (%) | 51.39 |
| Positive years (%) | 55.56 |
| Mean monthly (R) | 4.476e-05 |
| Newey-West t, monthly | 0.05646 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.001585, 0.001451] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.5232 |
| First half Sharpe | -0.2215 |
| Second half Sharpe | 0.3437 |
| n_months | 216 |
| Net R by year | 2008 -0.1431; 2009 0.05914; 2010 -0.0027; 2011 0.003464; 2012 0.02602; 2013 -0.02483; 2014 0.01466; 2015 -0.02027; 2016 -0.001807; 2017 -0.01274; 2018 -0.002134; 2019 0.01123; 2020 -0.01644; 2021 0.02402; 2022 0.00417; 2023 0.02332; 2024 0.06714; 2025 0.0005721 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
