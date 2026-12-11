# kalshi_orderflow_24h: passive maker economics (0.5c half tick - markout), 300 s, seen 24h

| Metric | Value |
|---|---|
| Edge / variant | maker on every trade, 300 s markout, 24h seen data |
| Trades (n) | 22605 |
| Start | 2026-11-05 |
| End | 2026-11-06 |
| Years | 0.002738 |
| Risk per trade (fraction of equity) | 0.0001 |
| Exposure (% of time) | 91.52 |
| Avg holding (h) | 0.08333 |
| Turnover (trades/yr) | 8.255e+06 |
| Win rate (%) | 53.48 |
| Avg win (R) | 4.856 |
| Avg loss (R) | -5.571 |
| Payoff ratio | 0.8717 |
| Expectancy net (R/trade) | 0.005795 |
| Expectancy net (% equity/trade) | 5.795e-05 |
| Profit factor | 1.002 |
| Total net (R) | 131 |
| Total return (%) | 0.2111 |
| CAGR at stated risk (%) | 116 |
| Annualised vol (%) | n/a |
| Sharpe, annualised from monthly | n/a |
| Sortino, annualised from monthly | n/a |
| Calmar / MAR | 7.602 |
| Omega(0), daily | 1.086 |
| Max drawdown (R) | -5371 |
| Max drawdown (%) | -15.26 |
| Max drawdown duration (days) | 1 |
| Ulcer index (%) | 10.79 |
| Time under water (%) | 50 |
| Skew, per trade | 0.9367 |
| Excess kurtosis, per trade | 18.27 |
| Skew, monthly | n/a |
| Excess kurtosis, monthly | n/a |
| Tail ratio (p95/p5), daily | n/a |
| VaR95, daily (%) | 13.67 |
| CVaR95, daily (%) | 15.26 |
| Worst day (%) | -15.26 |
| Worst month (%) | 1.31 |
| Positive months (%) | 100 |
| Positive years (%) | 100 |
| Mean monthly (R) | 131 |
| Newey-West t, monthly | n/a |
| NW lag (months) | 3 |
| Block-bootstrap 95% CI, mean monthly (R) | [n/a, n/a] |
| Bootstrap block (months) | 6 |
| Block-bootstrap 95% CI, mean trade (R) | [-0.3609, 0.3902] |
| Bootstrap block (trades) | 20 |
| Probabilistic Sharpe (SR*=0) | n/a |
| Expectancy gross (R/trade) | 0.005795 |
| Total gross (R) | 131 |
| Sharpe gross, annualised | n/a |
| Win rate gross (%) | 53.48 |
| Profit factor gross | 1.002 |
| Cost breakdown per trade (R) | mean_gross_R 0.005795; mean_comm_R 0; mean_total_cost_R 0; mean_net_R 0.005795 |
| Breakeven cost multiplier (x actual cost) | n/a |
| Half split date | 2026-11-05 |
| First half mean (R/trade) | -0.27 |
| Second half mean (R/trade) | 0.1064 |
| First half trades (n) | 6042 |
| Second half trades (n) | 16563 |
| First half Sharpe | n/a |
| Second half Sharpe | n/a |
| n_months | 1 |
| Net R by year | 2026 131 |
| reproduction | leaks2_repro.out vs ~/kalshi/data/final/leaks2.txt (MARKOUT table) |
| per-trade t | 0.08833 |
| hourly NW t (lag 2) | 0.0223 |
| hours | 24 |
| R | 1 cent per contract |
| maker fee | 0 (source); hypothetical 0.0175 p(1-p) in the cost surface |

Notes:
- 24 h of data: Sharpe/PSR/DSR/PBO from monthly returns are not meaningful (1 month); see variants.csv t-stats
