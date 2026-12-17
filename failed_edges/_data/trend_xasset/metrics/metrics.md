# trend_xasset: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | trend_xasset prereg rule, NET (FX/gold to 2025-12, crypto fee 0.05% PRIOR) |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2026-11 |
| Years | 18.92 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 39.16 |
| CAGR at stated risk (%) | 1.762 |
| Annualised vol (%) | 5.078 |
| Sharpe, annualised from monthly | 0.3693 |
| Sortino, annualised from monthly | 0.6556 |
| Calmar / MAR | 0.09285 |
| Omega(0), daily | 1.069 |
| Omega(0), monthly | 1.341 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -18.98 |
| Max drawdown duration (days) | 3500 |
| Ulcer index (%) | 7.934 |
| Time under water (%) | 87.22 |
| Skew, monthly | 0.8887 |
| Excess kurtosis, monthly | 2.187 |
| Tail ratio (p95/p5), daily | 1.043 |
| VaR95, daily (%) | 0.4318 |
| CVaR95, daily (%) | 0.6981 |
| Worst day (%) | -2.249 |
| Worst month (%) | -4.627 |
| Positive months (%) | 50.66 |
| Positive years (%) | 57.89 |
| Mean monthly (R) | 0.001563 |
| Newey-West t, monthly | 1.66 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-0.0002359, 0.003501] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.9529 |
| Deflated Sharpe | 0.0003936 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.3205 |
| DSR trials (n) | 6912 |
| DSR trials source | 1 pre-registered rule (PREREGISTERED_trend.md) + 6911 variants run here (reruns/trend_xasset/VARIANTS.md; 1152 strategies x 6 cost levels) |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.1999 |
| PBO configs (n) | 1152 |
| PBO splits (S) | 16 |
| PBO combinations | 12870 |
| PBO median logit | 1.175 |
| Random-direction twin mean (R/month) | -0.001833 |
| Real minus twin (R/month) | 0.003396 |
| Twin Sharpe | -0.4338 |
| Real minus twin Sharpe | 0.8031 |
| Scrambled-dates statistic | timing null (200 circular shifts of weekly signals, seed 20261108): annualised %/yr; null_twin = sign-flip |
| Scrambled-dates percentile | 0.86 |
| First half Sharpe | 0.2561 |
| Second half Sharpe | 0.48 |
| n_months | 227 |
| dsr_alt_null_variance | 0.01183 |
| dsr_alt_sr0 | 0.2507 |
| weekly_ann_pct_original_def | 1.431 |
| weekly_nw_t_lag4_original_def | 1.322 |
| timing_null_95th_ann_pct | 1.763 |
| Net R by year | 2008 0.09006; 2009 0.02193; 2010 0.06999; 2011 0.05312; 2012 -0.005024; 2013 0.01047; 2014 -0.03772; 2015 -0.03128; 2016 -0.03861; 2017 -0.04331; 2018 -0.0005092; 2019 0.01723; 2020 0.112; 2021 0.02045; 2022 0.00116; 2023 -0.02201; 2024 0.05465; 2025 0.1092; 2026 -0.02712 |
| source rule | protocol_2026-11-08/PREREGISTERED_trend.md; script trend.py (copied) |
| ledger headline | +1.52 %/yr, NW t +1.41, maxDD 22.9% (trend.out; RUNS.md #44) |
| reproduction | reruns/trend_xasset/trend_repro.out identical to trend.out (to printed precision) |
| battery period | FX/gold cut < 2026-01-01 (gold 2026 dropped vs the source); crypto to 2026-11-07 |
| label | pre-registered rule = confirmatory FAIL; all other rows EXPLORATORY (seen data) |

Notes:
- period-level input only (pct per month): trade metrics not available
- dsr uses V = variance of trial monthly SRs of the same-direction variants at cost 1x (mirror-image direction flips excluded from V, included in N); dsr_alt_null_variance uses V = 1/(T-1)
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
- unit: fractional portfolio returns; 'R' fields = fraction of capital (risk_pct=1). 10% vol target per asset.

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | trend_xasset prereg rule, GROSS (no spread/fee; crypto funding kept: it is a cash flow) |
| Trades (n) | n/a |
| Start | 2008-01 |
| End | 2026-11 |
| Years | 18.92 |
| Risk per trade (fraction of equity) | 1 |
| Total net (R) | n/a |
| Total return (%) | 43.49 |
| CAGR at stated risk (%) | 1.927 |
| Annualised vol (%) | 5.074 |
| Sharpe, annualised from monthly | 0.4015 |
| Sortino, annualised from monthly | 0.7196 |
| Calmar / MAR | 0.1077 |
| Omega(0), daily | 1.075 |
| Omega(0), monthly | 1.376 |
| Max drawdown (R) | n/a |
| Max drawdown (%) | -17.89 |
| Max drawdown duration (days) | 3469 |
| Ulcer index (%) | 7.391 |
| Time under water (%) | 85.9 |
| Skew, monthly | 0.8909 |
| Excess kurtosis, monthly | 2.188 |
| Tail ratio (p95/p5), daily | 1.055 |
| VaR95, daily (%) | 0.4293 |
| CVaR95, daily (%) | 0.6976 |
| Worst day (%) | -2.249 |
| Worst month (%) | -4.6 |
| Positive months (%) | 50.66 |
| Positive years (%) | 63.16 |
| Mean monthly (R) | 0.001698 |
| Newey-West t, monthly | 1.805 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [-9.785e-05, 0.003636] |
| Bootstrap block (months) | 6 |
| Probabilistic Sharpe (SR*=0) | 0.9661 |
| First half Sharpe | 0.2862 |
| Second half Sharpe | 0.5143 |
| n_months | 227 |
| Net R by year | 2008 0.09168; 2009 0.02298; 2010 0.07125; 2011 0.05456; 2012 -0.003249; 2013 0.01202; 2014 -0.03584; 2015 -0.03; 2016 -0.03707; 2017 -0.04124; 2018 0.001448; 2019 0.01944; 2020 0.1137; 2021 0.02192; 2022 0.002518; 2023 -0.02026; 2024 0.0565; 2025 0.1109; 2026 -0.02587 |

Notes:
- period-level input only (pct per month): trade metrics not available
- daily VaR/CVaR/worst day/omega/tail from the daily portfolio series
