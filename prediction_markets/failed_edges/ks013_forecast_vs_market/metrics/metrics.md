# kalshi_forecast: pre-registered forecast-vs-market rule, HOLDOUT (REJECTED in source)

| Metric | Value |
|---|---|
| Edge / variant | prereg rule, HOLDOUT 2026-04-01..2026-11-07 |
| Trades (n) | 10654 |
| Start | 2026-03-31 |
| End | 2026-11-08 |
| Years | 0.6065 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 100 |
| Avg holding (h) | 26.72 |
| Turnover (trades/yr) | 1.757e+04 |
| Win rate (%) | 38.12 |
| Avg win (R) | 1.224 |
| Avg loss (R) | -1.052 |
| Payoff ratio | 1.164 |
| Expectancy net (R/trade) | -0.1842 |
| Expectancy net (% equity/trade) | -0.01842 |
| Profit factor | 0.717 |
| Total net (R) | -1963 |
| Total return (%) | -86.3 |
| CAGR at stated risk (%) | -96.23 |
| Annualised vol (%) | 45.71 |
| Sharpe, annualised from monthly | -5.725 |
| Sortino, annualised from monthly | -3.009 |
| Calmar / MAR | -1.108 |
| Omega(0), daily | 0.3452 |
| Max drawdown (R) | -1992 |
| Max drawdown (%) | -86.81 |
| Max drawdown duration (days) | 217 |
| Ulcer index (%) | 60.75 |
| Time under water (%) | 98.65 |
| Skew, per trade | 7.84 |
| Excess kurtosis, per trade | 82.82 |
| Skew, monthly | 0.6802 |
| Excess kurtosis, monthly | -0.1694 |
| Tail ratio (p95/p5), daily | 0.9679 |
| VaR95, daily (%) | 3.013 |
| CVaR95, daily (%) | 3.295 |
| Worst day (%) | -3.679 |
| Worst month (%) | -38.86 |
| Positive months (%) | 0 |
| Positive years (%) | 0 |
| Mean monthly (R) | -218.1 |
| Newey-West t, monthly | -5.735 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [n/a, n/a] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.2334, -0.1363] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.005469 |
| Deflated Sharpe | 0.0009291 |
| DSR benchmark SR0 (monthly, non-ann.) | 0.3684 |
| DSR trials (n) | 270 |
| DSR trials source | 270 variants run here (1 prereg rule + edge x sd x lead x side grid); prereg: ~/kalshi/forecast/PREREGISTERED_forecast_vs_market.md |
| DSR SR-variance source | variance of per-config monthly SR across the grid |
| PBO (CSCV) | 0.0165 |
| PBO configs (n) | 270 |
| PBO splits (S) | 16 |
| PBO combinations | 2000 |
| PBO median logit | 2.769 |
| Scrambled-dates statistic | holdout mean $/contract vs 200 shuffled-date forecasts (compare.py null) |
| Scrambled-dates percentile | 0.005 |
| Expectancy gross (R/trade) | -0.142 |
| Total gross (R) | -1513 |
| Sharpe gross, annualised | -5.261 |
| Win rate gross (%) | 38.12 |
| Profit factor gross | 0.7706 |
| Cost breakdown per trade (R) | mean_gross_R -0.142; mean_comm_R 0.04224; mean_total_cost_R 0.04224; mean_net_R -0.1842 |
| Breakeven cost multiplier (x actual cost) | -3.361 |
| Half split date | 2026-07-21 |
| First half mean (R/trade) | -0.1644 |
| Second half mean (R/trade) | -0.2046 |
| First half trades (n) | 5397 |
| Second half trades (n) | 5257 |
| First half Sharpe | -5.091 |
| Second half Sharpe | -5.897 |
| n_months | 9 |
| Net R by year | 2026 -1963 |
| reproduction | events 2985, decisions 5953, trades 18234; DISCOVERY n=7580 mean P&L -3.24c/contract; HOLDOUT n=10654 mean P&L -2.62c/contract; NULL holdout median -2.12c 95th -1.84c;  |
| source headline | HOLDOUT n=10654 -2.62c; DISCOVERY n=7580 -3.24c; null 95th -1.84c (04-raw-outputs/forecast_vs_market_20261109_1317.txt) |
| R | P&L per contract / price paid; 0.1% equity per contract |
| PBO periods | daily, S=16, 2000 of 12870 combos sampled |

## GROSS (zero cost)

| Metric | Value |
|---|---|
| Edge / variant | gross of taker fee |
| Trades (n) | 10654 |
| Start | 2026-03-31 |
| End | 2026-11-08 |
| Years | 0.6065 |
| Risk per trade (fraction of equity) | 0.001 |
| Exposure (% of time) | 100 |
| Avg holding (h) | 26.72 |
| Turnover (trades/yr) | 1.757e+04 |
| Win rate (%) | 38.12 |
| Avg win (R) | 1.251 |
| Avg loss (R) | -1 |
| Payoff ratio | 1.251 |
| Expectancy net (R/trade) | -0.142 |
| Expectancy net (% equity/trade) | -0.0142 |
| Profit factor | 0.7706 |
| Total net (R) | -1513 |
| Total return (%) | -78.51 |
| CAGR at stated risk (%) | -92.08 |
| Annualised vol (%) | 38.34 |
| Sharpe, annualised from monthly | -5.261 |
| Sortino, annualised from monthly | -2.943 |
| Calmar / MAR | -1.156 |
| Omega(0), daily | 0.4333 |
| Max drawdown (R) | -1561 |
| Max drawdown (%) | -79.65 |
| Max drawdown duration (days) | 217 |
| Ulcer index (%) | 53.25 |
| Time under water (%) | 98.65 |
| Skew, per trade | 7.883 |
| Excess kurtosis, per trade | 83.4 |
| Skew, monthly | 0.318 |
| Excess kurtosis, monthly | -0.3654 |
| Tail ratio (p95/p5), daily | 1.122 |
| VaR95, daily (%) | 2.775 |
| CVaR95, daily (%) | 3.063 |
| Worst day (%) | -3.437 |
| Worst month (%) | -32.44 |
| Positive months (%) | 0 |
| Positive years (%) | 0 |
| Mean monthly (R) | -168.1 |
| Newey-West t, monthly | -5.402 |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [n/a, n/a] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.1912, -0.09402] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | 0.002907 |
| Expectancy gross (R/trade) | -0.142 |
| Total gross (R) | -1513 |
| Sharpe gross, annualised | -5.261 |
| Win rate gross (%) | 38.12 |
| Profit factor gross | 0.7706 |
| Cost breakdown per trade (R) | mean_gross_R -0.142; mean_comm_R 0.04224; mean_total_cost_R 0; mean_net_R -0.142 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2026-07-21 |
| First half mean (R/trade) | -0.1229 |
| Second half mean (R/trade) | -0.1616 |
| First half trades (n) | 5397 |
| Second half trades (n) | 5257 |
| First half Sharpe | -5.034 |
| Second half Sharpe | -5.273 |
| n_months | 9 |
| Net R by year | 2026 -1513 |
