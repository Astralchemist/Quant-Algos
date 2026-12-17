# index_trend: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | H2 index+commodity trend (prereg), NET (PRIOR costs 2/5 bp) |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2026-11 |
| Years | 18.92 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 28.14 |
| CAGR at stated risk (%) | 1.319 |
| Annualised vol (%) | 5.276 |
| Sharpe, annualised from monthly | 0.2746 |
| Sortino, annualised from monthly | 0.4527 |
| Calmar / MAR | 0.08661 |
| Omega(0), daily | 1.055 |
| Omega(0), monthly | 1.244 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -15.23 |
| Max drawdown duration (days) | 2252 |
| Ulcer index (%) | 6.266 |
| Time under water (%) | 86.78 |
| Skew, monthly | 0.9302 |
| Excess kurtosis, monthly | 5.111 |
| Tail ratio (p95/p5), daily | 1.021 |
| VaR95, daily (%) | 0.4509 |
| CVaR95, daily (%) | 0.7141 |
| Worst day (%) | -2.545 |
| Worst month (%) | -4.817 |
| Positive months (%) | 52.42 |
| Positive years (%) | 57.89 |
| Mean monthly (R) | 0.001207 |
| Newey-West t, monthly | 1.181 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.0008284, 0.003222] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.8908 |
| Deflated Sharpe | 0.01132 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.2261 |
| DSR trials (n) | 5184 |
| DSR trials source | 1 pre-registered H2 rule + 5183 variants here (reruns/fx_carry/VARIANTS.md, H2 section) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.5401 |
| PBO configs (n) | 864 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | -0.1088 |
| Random-direction twin mean (R/month) | -0.001527 |
| Real minus twin (R/month) | 0.002734 |
| Twin Sharpe | -0.3484 |
| Real minus twin Sharpe | 0.623 |
| Scrambled-dates statistic | timing null: 200 circular shifts (seed 20261108, drawn after the H1 null), %/yr; null_twin = sign flip |
| Scrambled-dates percentile | 0.335 |
| Breakeven cost multiplier (x actual cost) | 8.554 |
| First half Sharpe | 0.08823 |
| Second half Sharpe | 0.4385 |
| n_months | 227 |
| dsr_alt_null_variance | 0.004834 |
| dsr_alt_sr0 | 0.2459 |
| Net R by year | 2008 0.1334; 2009 -0.02293; 2010 -0.03347; 2011 -0.06964; 2012 -0.00561; 2013 0.08316; 2014 0.03434; 2015 0.01079; 2016 -0.07854; 2017 0.06119; 2018 -0.009003; 2019 -0.04484; 2020 0.03858; 2021 0.09922; 2022 0.00561; 2023 0.01553; 2024 0.02182; 2025 0.03619; 2026 -0.00168 |
| ledger headline | H2 +1.11 %/yr t 0.98; timing-null median +1.69, 95th +3.45 (fxcarry_indextrend.out; RUNS.md #48) |
| label | prereg H2 = confirmatory FAIL; variants EXPLORATORY (seen data) |

Notes:
- period-level input only (pct per month): trade metrics not available
- dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x (mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
- unit: fraction of capital, 10% vol target per instrument; FRED daily closes; no roll/financing cost modelled

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | H2 index+commodity trend, GROSS |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2026-11 |
| Years | 18.92 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 32.88 |
| CAGR at stated risk (%) | 1.514 |
| Annualised vol (%) | 5.268 |
| Sharpe, annualised from monthly | 0.3114 |
| Sortino, annualised from monthly | 0.5185 |
| Calmar / MAR | 0.1033 |
| Omega(0), daily | 1.063 |
| Omega(0), monthly | 1.281 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -14.66 |
| Max drawdown duration (days) | 2163 |
| Ulcer index (%) | 5.808 |
| Time under water (%) | 85.9 |
| Skew, monthly | 0.936 |
| Excess kurtosis, monthly | 5.151 |
| Tail ratio (p95/p5), daily | 1.027 |
| VaR95, daily (%) | 0.449 |
| CVaR95, daily (%) | 0.7132 |
| Worst day (%) | -2.539 |
| Worst month (%) | -4.785 |
| Positive months (%) | 52.86 |
| Positive years (%) | 57.89 |
| Mean monthly (R) | 0.001367 |
| Newey-West t, monthly | 1.34 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.0006638, 0.003389] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.9194 |
| First half Sharpe | 0.1281 |
| Second half Sharpe | 0.4727 |
| n_months | 227 |
| Net R by year | 2008 0.1343; 2009 -0.02185; 2010 -0.03196; 2011 -0.06745; 2012 -0.003288; 2013 0.0857; 2014 0.03735; 2015 0.0127; 2016 -0.07652; 2017 0.06327; 2018 -0.006551; 2019 -0.04288; 2020 0.04003; 2021 0.101; 2022 0.007077; 2023 0.01756; 2024 0.02377; 2025 0.0383; 2026 -0.0002776 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
