# crypto_carry/rule_A: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | crypto carry rule A, NET (fees 0.10% spot + 0.05% perp per side = PRIOR) |
| Trades (n) | n/a |
| Start | 2020-01 |
| End | 2026-10 |
| Years | 6.833 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 55.73 |
| CAGR at stated risk (%) | 6.697 |
| Annualised vol (%) | 4.016 |
| Sharpe, annualised from monthly | 1.638 |
| Sortino, annualised from monthly | 4.921 |
| Calmar / MAR | 1.464 |
| Omega(0), daily | 3.458 |
| Omega(0), monthly | 8.443 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -4.575 |
| Max drawdown duration (days) | 670 |
| Ulcer index (%) | 1.453 |
| Time under water (%) | 41.46 |
| Skew, monthly | 1.847 |
| Excess kurtosis, monthly | 7.9 |
| Tail ratio (p95/p5), daily | 3.349 |
| VaR95, daily (%) | 0.03248 |
| CVaR95, daily (%) | 0.08635 |
| Worst day (%) | -2.732 |
| Worst month (%) | -3.371 |
| Positive months (%) | 80.49 |
| Positive years (%) | 85.71 |
| Mean monthly (R) | 0.005481 |
| Newey-West t, monthly | 2.825 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.001866, 0.01014] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Deflated Sharpe | 0.372 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.5028 |
| DSR trials (n) | 1523 |
| DSR trials source | 2 pre-registered rules A,B (PREREGISTERED_carry.md) + 1521 variants run here (reruns/crypto_carry/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 252 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 2.428 |
| Random-direction twin mean (R/month) | -0.005544 |
| Real minus twin (R/month) | 0.01103 |
| Twin Sharpe | -1.649 |
| Real minus twin Sharpe | 3.287 |
| First half Sharpe | 1.745 |
| Second half Sharpe | 2.464 |
| n_months | 82 |
| dsr_alt_null_variance | 0.8578 |
| dsr_alt_sr0 | 0.3748 |
| ann_pct_weekly_def | 6.547 |
| cost_breakdown_daily_mean_pct | gross 0.01813; fees_and_rebalance 0.0001032; funding_part 0.01892 |
| breakeven_fee_multiplier | 175.7 |
| Net R by year | 2020 0.1102; 2021 0.2412; 2022 -0.04253; 2023 0.03684; 2024 0.07683; 2025 0.01858; 2026 0.008417 |
| source rule | protocol_2026-11-08/PREREGISTERED_carry.md; carry.py (copied) |
| ledger headline | A +6.55 %/yr NW t 4.08; B +6.92 %/yr t 4.63 (carry_clean.out; RUNS.md #45) |
| caveat | liquidation of the short perp NOT modelled; fees are a PRIOR |
| label | rules A/B confirmatory PASS (with caveats); variants EXPLORATORY (seen data) |

Notes:
- period-level input only (pct per month): trade metrics not available
- dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x (mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
- unit: fraction of capital (1.5x notional per prereg); null_twin = reverse (short spot/long perp)

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | crypto carry rule A, GROSS (zero fees) |
| Trades (n) | n/a |
| Start | 2020-01 |
| End | 2026-10 |
| Years | 6.833 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 56.12 |
| CAGR at stated risk (%) | 6.736 |
| Annualised vol (%) | 4.025 |
| Sharpe, annualised from monthly | 1.644 |
| Sortino, annualised from monthly | 4.949 |
| Calmar / MAR | 1.472 |
| Omega(0), daily | 3.484 |
| Omega(0), monthly | 8.487 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -4.575 |
| Max drawdown duration (days) | 670 |
| Ulcer index (%) | 1.452 |
| Time under water (%) | 41.46 |
| Skew, monthly | 1.837 |
| Excess kurtosis, monthly | 7.808 |
| Tail ratio (p95/p5), daily | 3.353 |
| VaR95, daily (%) | 0.03245 |
| CVaR95, daily (%) | 0.08587 |
| Worst day (%) | -2.732 |
| Worst month (%) | -3.371 |
| Positive months (%) | 80.49 |
| Positive years (%) | 85.71 |
| Mean monthly (R) | 0.005513 |
| Newey-West t, monthly | 2.835 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.001877, 0.01017] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 1 |
| First half Sharpe | 1.756 |
| Second half Sharpe | 2.465 |
| n_months | 82 |
| Net R by year | 2020 0.1127; 2021 0.2412; 2022 -0.04252; 2023 0.03684; 2024 0.07684; 2025 0.01858; 2026 0.00842 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
