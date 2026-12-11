# LN-001 Vendor-F1-EURAUD prior-range fade, QuantConnect LEAN port

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LN-001 Vendor-F1-EURAUD prior-range fade, QuantConnect LEAN port: SHELVED (power); failure mode SELECT (+ BUG, POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | SHELVED (power) |
| Failure mode | SELECT (+ BUG, POWER) |
| Market | EURAUD |
| Horizon | Entry 22:55-23:59 server, TP/SL or flat by 04:00; median trade 20 min |
| Tested | 2026-11-02 07:22-07:30 (runs 1-10) |
| Pre-registered | no (exploratory; runs 7-10 are successive versions on one sample) |
| Configs / comparisons | 10 runs; 4 produced trades with P&L (runs 7-10); code changes between runs not recorded |
| Source repo | ~/Development/lean-work |
| Sample data | Dukascopy bid-only M5 bars · EURAUD · 2025-01-01..2026-10-30 · M5 bars (161,877 lines) · 365 round trips (731 orders) · in-sample only |
| Latency design | Decision on M5 bar close in 22:55-23:59 · minutes to 5 h · market entry, TP/SL filled at the exact level · bar-close |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The Vendor-F1-EURAUD rule, ported to an independent engine (LEAN), reproduces the vendor's profit on EURAUD. The rule is: fade the outer 30 % of the prior session range at 23:00, TP 4, SL 45.

## What it is about
This is the first reconstruction from the MyFxBook spec (`~/myfxbook-algos/systems/Vendor-F1-EURAUD/algo.py`). It runs in QuantConnect's open-source LEAN engine to check it outside MT5. It is the "range-fade" version, later found to match the vendor's side less well than "fade the last hour" (59 % vs 88 %, `~/vendor-F1-research/research_momo.py` docstring).

## How it was tested
- `EuraudM5.py` in `quantconnect/lean:latest` via `run_backtest.sh` (`RUNS.md`).
- Costs: `ConstantFeeModel(3.5, "AUD")` and `ConstantSlippageModel(0.00006)` (`EuraudM5.py` Initialize).
- Sizing: 0.02 lots per 100 AUD of equity, cap 10 lots, compounding (`EuraudM5.py`; `README.md`).
- Bid-only data; no live spread series (`README.md`: Known gaps).
- No holdout, no null, no walk-forward.

## Result
- Run 7: net -34.800 %, win 11 %, Sharpe -9.421 (`RUNS.md` row 7; `run7.log` STATISTICS lines 1493-1520).
- Run 8: net -20.543 %, win 19 %, Sharpe -5.199 (`run8.log` STATISTICS lines 1492-1519).
- Run 10: net 94.459 %, win 74 %, Sharpe 1.073, drawdown 39.700 % (`results/EuraudSessionFade-summary.json` statistics).
- Run 10 Probabilistic Sharpe Ratio 44.924 % (`results/EuraudSessionFade-summary.json`).
- Run 10: 365 trades, PF 1.5121, largest loss -2835.16 vs average loss -259.40 (`EuraudSessionFade-summary.json` tradeStatistics).
- Total fees $2558.50 on 731 orders (`EuraudSessionFade-summary.json`).
- Vendor's published max DD is 6.03 % (`~/myfxbook-algos/summary.csv`).

## Why it does not work
- Selection: run 10 is the best of four versions on the same 22 months (`RUNS.md`: Multiplicity note).
- Power: PSR 44.9 % means a true Sharpe above zero is not shown.
- Bug in the cost model (inference): 2558.50 / 731 = 3.5 per order, a flat fee whatever the lot size.
- A 10-lot order at 3.5 AUD per side per 100k should pay about 35 AUD, so costs are understated (inference).
- Fill model: bid-only bars and TP/SL filled at the exact level flatter a 4-pip target (inference).
- Drawdown 39.7 % vs the vendor's 6.03 %, so the port does not reproduce the vendor either.

## What would revive it
A rerun with per-lot fees, a real spread series and fixed size, on data not used to build it. The cost-correct tests DK-001 to DK-003 already make that unlikely.

## Evidence
- ~/Development/lean-work/EuraudM5.py, README.md, RUNS.md, run7.log, run8.log, run10.log, results/EuraudSessionFade-summary.json
- copies: evidence/LN-001/EuraudM5.py, evidence/LN-001/RUNS.md, evidence/LN-001/README.md, evidence/LN-001/EuraudSessionFade-summary.json, evidence/LN-001/run10.log
