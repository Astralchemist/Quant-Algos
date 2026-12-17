# crypto_carry/rule_B: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | crypto carry rule B, NET (fees 0.10% spot + 0.05% perp per side = PRIOR) |
| Trades (n) | n/a |
| Start | 2020-01 |
| End | 2026-10 |
| Years | 6.833 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 59.85 |
| CAGR at stated risk (%) | 7.105 |
| Annualised vol (%) | 3.67 |
| Sharpe, annualised from monthly | 1.893 |
| Sortino, annualised from monthly | 24.18 |
| Calmar / MAR | 5.918 |
| Omega(0), daily | 5.149 |
| Omega(0), monthly | 17.45 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -1.201 |
| Max drawdown duration (days) | 396 |
| Ulcer index (%) | 0.3348 |
| Time under water (%) | 39.02 |
| Skew, monthly | 2.746 |
| Excess kurtosis, monthly | 8.435 |
| Tail ratio (p95/p5), daily | 4.793 |
| VaR95, daily (%) | 0.02246 |
| CVaR95, daily (%) | 0.04464 |
| Worst day (%) | -0.5917 |
| Worst month (%) | -0.3359 |
| Positive months (%) | 75.61 |
| Positive years (%) | 71.43 |
| Mean monthly (R) | 0.005791 |
| Newey-West t, monthly | 3.107 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.002367, 0.01032] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 1 |
| Deflated Sharpe | 0.7726 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.5028 |
| DSR trials (n) | 1523 |
| DSR trials source | 2 pre-registered rules A,B (PREREGISTERED_carry.md) + 1521 variants run here (reruns/crypto_carry/VARIANTS.md) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0 |
| PBO configs (n) | 252 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 2.428 |
| Random-direction twin mean (R/month) | -0.007899 |
| Real minus twin (R/month) | 0.01369 |
| Twin Sharpe | -2.759 |
| Real minus twin Sharpe | 4.652 |
| Scrambled-dates statistic | B timing null: 200 circular shifts of the switch (seed 20261108), %/yr |
| Scrambled-dates percentile | 1 |
| First half Sharpe | 2.322 |
| Second half Sharpe | 1.813 |
| n_months | 82 |
| dsr_alt_null_variance | 0.9983 |
| dsr_alt_sr0 | 0.3748 |
| ann_pct_weekly_def | 6.916 |
| cost_breakdown_daily_mean_pct | gross 0.02251; fees_and_rebalance 0.003467; funding_part 0.02233 |
| breakeven_fee_multiplier | 6.493 |
| Net R by year | 2020 0.1159; 2021 0.2401; 2022 -0.0001002; 2023 0.03892; 2024 0.07643; 2025 0.006741; 2026 -0.003132 |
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
| Edge / variant | crypto carry rule B, GROSS (zero fees) |
| Trades (n) | n/a |
| Start | 2020-01 |
| End | 2026-10 |
| Years | 6.833 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 74.24 |
| CAGR at stated risk (%) | 8.465 |
| Annualised vol (%) | 3.545 |
| Sharpe, annualised from monthly | 2.317 |
| Sortino, annualised from monthly | 590.2 |
| Calmar / MAR | 266.3 |
| Omega(0), daily | 9.568 |
| Omega(0), monthly | 1135 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -0.03178 |
| Max drawdown duration (days) | 92 |
| Ulcer index (%) | 0.004029 |
| Time under water (%) | 3.659 |
| Skew, monthly | 2.911 |
| Excess kurtosis, monthly | 9.263 |
| Tail ratio (p95/p5), daily | 8.082 |
| VaR95, daily (%) | 0.01341 |
| CVaR95, daily (%) | 0.03589 |
| Worst day (%) | -0.5917 |
| Worst month (%) | -0.03178 |
| Positive months (%) | 97.56 |
| Positive years (%) | 100 |
| Mean monthly (R) | 0.006845 |
| Newey-West t, monthly | 3.794 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [0.003593, 0.01123] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 1 |
| First half Sharpe | 2.643 |
| Second half Sharpe | 2.992 |
| n_months | 82 |
| Net R by year | 2020 0.1278; 2021 0.2479; 2022 0.01773; 2023 0.04838; 2024 0.08207; 2025 0.0232; 2026 0.01423 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
