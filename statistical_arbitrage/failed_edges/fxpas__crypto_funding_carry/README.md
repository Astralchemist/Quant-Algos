# FX-PASS Crypto funding carry (long spot, short perpetual)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="FX-PAS Crypto funding carry (long spot, short perpetual): a $10,000 account over time. Jan 2020 to Oct 2026, portfolio daily returns.  $10,000 became $15,661 net ($15,702 gross).  Max drawdown -4.8%." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | PASSED-WITH-CAVEATS |
| Failure mode | none (passed its frozen rules); caveats: DECAY, STRUCT |
| Market | Crypto: 11 Binance USDT coins, spot + perpetual |
| Horizon | Always-on (A) or daily switch (B); monthly rebalance |
| Tested | 2026-11-06 (exploratory, STRUCTURAL.md); 2026-11-08 16:28 (pre-registered, RUNS.md: #45) |
| Pre-registered | yes (`protocol_2026-11-08/PREREGISTERED_carry.md`, sha256 19ea2b9e2fcad611333e898036a3063b35082b0e13678b174f9160488f5f8c2a) |
| Configs / comparisons | 2 strategies (A judged, B reported against a 200-draw timing null) |
| Source repo | ~/Development/algo-scan |
| Sample data | Binance spot + perp M1 closes and 8 h funding · 11 coins · 2020-01 .. 2026-10 (`protocol_2026-11-08/carry_clean.out`: lines 2-12) · daily marks, weekly stats · 2,228-2,494 days per coin · disclosed: BTC funding summary seen before the prereg |
| Latency design | UTC daily close · held through funding settlements · market (fees are a PRIOR: spot 0.10%, perp 0.05% per side) · none (one-day execution lag) |

## At a glance

Net of costs, for `crypto carry rule A, NET (fees 0.10% spot + 0.05% perp per side = PRIOR)`. Names and definitions follow LEAN's own statistics report so the numbers line up with a LEAN backtest (Sharpe and Sortino here are annualised from monthly returns with no risk-free rate; Expectancy is LEAN's win rate x profit-loss ratio - loss rate). Full battery: [metrics/rule_A_metrics.md](metrics/rule_A_metrics.md).

| LEAN statistic | Value |
|---|---|
| Total Trades | n/a |
| Years tested | 6.833 |
| Net Profit | 55.73% |
| Compounding Annual Return | 6.697% |
| Drawdown | 4.575% |
| Sharpe Ratio | 1.638 |
| Sortino Ratio | 4.921 |
| Probabilistic Sharpe Ratio | 100% |
| Annual Standard Deviation | 4.016% |

Checks LEAN does not compute (overfitting and significance):

| Check | Value |
|---|---|
| Calmar / MAR | 1.464 |
| Positive months (%) | 80.49 |
| Newey-West t, monthly | 2.825 |
| Deflated Sharpe | 0.372 |
| Probability of backtest overfitting | 0 |

## The claim
Holding spot and shorting the perpetual on the same coin collects funding with little price risk, for a positive return after fees and basis moves (prereg: "Question").

## What it is about
Cash-and-carry or "basis trade" in crypto. Perp longs usually pay shorts a funding rate. It is a known structural trade used by funds and desks. Someone pays: leveraged longs.

## How it was tested
- A: always on, rebalanced monthly. B: on only while 7-day funding > 0 (prereg: "Strategies").
- Return on capital = notional / 1.5 (1.0 spot + 0.5 perp margin), a design input (prereg: "Capital").
- Pass (A): NW t > 2.0, both halves positive, worst day > -5% (prereg: "PASS").

## Result
- A, prior fees: +6.55%/yr on capital, NW t +4.08, halves +9.16 / +3.80, worst day -2.73%, maxDD 4.84% (`protocol_2026-11-08/carry_clean.out`: line 14).
- A verdict: "PASS" (`protocol_2026-11-08/carry_clean.out`: line 40).
- B, prior fees: +6.92%/yr, NW t +4.63; beats its timing null 95th of +4.84%/yr (`protocol_2026-11-08/carry_clean.out`: lines 19, 38).
- A by year: 2020 +11.0, 2021 +24.1, 2022 -4.3, 2023 +3.7, 2024 +7.7, 2025 +1.9, 2026 +0.8 %/yr (`protocol_2026-11-08/carry_clean.out`: line 15).
- BNB -0.24%/yr; SOL -1.70%/yr with basis -1.86 (`protocol_2026-11-08/carry_clean.out`: lines 28, 35).

## Why it does not work
It passed. These caveats could still make it fail live:
- Decay. "It earns >= 5%/yr going forward" is "Contradicted by the recent rows": 2025 +1.9, 2026 +0.8 %/yr (PROTOCOL_REPORT.md: carry section).
- Liquidation is NOT modelled. Perp rises within a month reached +71% (BTC) to +708% (DOGE). At 0.5 margin the short would have been liquidated without daily top-ups (PROTOCOL_REPORT.md: carry section).
- Exchange, counterparty, borrow and transfer risk are not modelled (prereg: "Not modelled").
- The exploratory study found 2025-2026 "compressed: 1-2 qualifying trades each, near zero return" (STRUCTURAL.md: "Problems").

## What would revive it
Not dead. A live forward record after 2026-11-07 with liquidation-safe margin (>= 1x notional) would confirm or kill it.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`crypto_carry`](../../../failed_edges/_data/crypto_carry/): [metrics](../../../failed_edges/_data/crypto_carry/metrics/), [reruns](../../../failed_edges/_data/crypto_carry/reruns/), [models3d](../../../failed_edges/_data/crypto_carry/models3d/)

## Evidence
- ~/Development/algo-scan/protocol_2026-11-08/PREREGISTERED_carry.md, carry.sha256, carry.py, carry_daily.py, carry_clean.out, carry.out; STRUCTURAL.md; `code/carry.py`
- copies under evidence/FX-PASS/


## 3D view
![FX-PAS](chart.png)

`cost_x_switchwindow_meanret.png` from the 3D model of this study.
