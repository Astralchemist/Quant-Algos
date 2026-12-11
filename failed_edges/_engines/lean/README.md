# LEAN cross-check of six failed edges

QuantConnect LEAN (open source, built from commit 2d3a3d2) re-ran six of our strategies on the same H1 bars, pairs and period as our own simulators.
The question: does an independent engine agree on the sign and rough size of each edge?
Install, data conversion and run commands: `INSTALL.md`. Per-strategy detail: `<slug>/COMPARE.md`.

## What ran
- **181 LEAN backtests** across 6 strategies, all 2007-2025 (2006 used only for warm-up). Each sits in `<slug>/variants/<id>/`.
- Every run with a source twin also has our simulator replayed on the same bars (`tools/oursim.py`), matched trade by trade (`tools/compare.py`).
- Run logs: `runs_existing.log` (base variants) and `runs_ext.log` (extensions). Roll-ups: `<slug>/variants.csv`.
- No base run was missing or broken, so nothing was re-run for this write-up. Some 19-pair runs hit the 1.5 GB heap cap at the final message only. Their statistics are complete (`INSTALL.md`, "Known engine messages").

| Strategy | Variants | From the source | LEAN-only or diagnostic extensions |
|---|---:|---:|---:|
| mr-weekly | 33 | 4 | 29 |
| fade-0200 | 29 | 6 | 23 |
| continuation | 26 | 4 | 22 |
| ict | 26 | 6 | 20 |
| session-breakout | 17 | 5 | 12 |
| donchian | 50 | 20 | 30 |

Extensions are: `_stopprice` twins (stop fills at the stop), cost twins (zero, 2x), and parameter sweeps.

## Agreement table
One base variant per strategy, observed costs. "Our sim" gives the source figure first, then our simulator replayed on LEAN's bars.

| Strategy | Pairs/period | LEAN trades | LEAN net % | LEAN Sharpe | LEAN max DD | Our sim (same rule) | Agree on sign? | Main reason for differences |
|---|---|---:|---:|---:|---:|---|---|---|
| Weekly MR, V1 (pre-registered) | 16 holdout pairs, 2007-2025, 0.2% risk | 15,299 | -94.649% | -1.655 | 94.700% | source -0.046 R (`mp_holdout.out:3`); replay -0.062 R | Yes. LEAN -0.093 R, more negative | Stop fill at bar close; source charged IC table + 0.15 pip slip |
| Weekly MR, 3 seen pairs | GBPCAD EURCAD AUDCAD, 2007-2025, 0.2% risk | 2,405 | 24.187% | -0.728 | 8.500% | source +0.067 R, 2011-2026 (`CORRECTION_2026-11-06.md:25`); replay +0.073 R | Yes. LEAN +0.046 R, smaller | Stop fill; source period includes sealed 2026 |
| 02:00 fade (mx 0, SL 1.5) | 5 FX pairs, 2007-2025, 0.2% risk | 5,295 | -41.345% | -0.897 | 47.200% | source +0.0625 R (`metrics/scan_1105_fade0200/metrics.md:18`); replay +0.058 R | **No.** LEAN -0.048 R | Stop fill: 59% of trades stop out, and the edge is smaller than the overshoot |
| Continuation, D time | 19 FX pairs, 2007-2025, 0.02% risk | 56,327 | -72.664% | -4.199 | 72.700% | source -0.044 / -0.067 R (`continuation.out:3`); replay -0.071 R | Yes. LEAN -0.115 R | Stop fill; ledger used sealed broker spread |
| ICT, FVG | 19 FX pairs, 2007-2025, 0.01% risk | 73,356 | -84.215% | -8.273 | 84.200% | source -0.061 / -0.103 R (`ict.out:4`); replay -0.121 R | Yes. LEAN -0.251 R, about 2x | Stop fill on tight structure stops; ledger used sealed broker spread |
| Session breakout (h7 L24 fade, hold 72) | 5 FX pairs, 2007-2025, 0.2% risk | 567 | 2.017% | -2.353 | 4.800% | scan +0.2400 / -0.0924 / +0.1034 ATR units (`scan_brk.csv:613`); replay +0.057 R | Yes, small positive. LEAN +0.019 R | Stop fill; scan is in ATR units and includes XAUUSD |
| Donchian all-hours (L168 fade, buf 0.25) | 5 FX pairs, 2007-2025, 0.02% risk | 8,728 | -19.567% | -4.683 | 20.100% | scan +0.0489 / -0.1134 / +0.0051 ATR units (`scan_brkall.csv:20`); replay -0.004 R | Yes (both negative). LEAN -0.124 R, far larger | Stop fill; scan is in ATR units and includes XAUUSD |

LEAN net %, Sharpe and max DD are LEAN's own "Net Profit", "Sharpe Ratio" and "Drawdown" in `<slug>/variants/<id>/STATISTICS.txt`.
They depend on the risk per trade, which differs between strategies. Mean R per trade is the comparable number.

## The one systematic difference: stop fills on H1 bars
- LEAN fills a triggered stop at the worse of the stop and the bar's close (`Lean/Common/Orders/Fills/FillModel.cs:374-391`). Our simulators fill at the stop, or at the open on a gap.
- On hourly bars the true path inside the hour is unknown. LEAN's rule is the pessimistic bound and ours is the optimistic one.
- The `_stopprice` twins swap only this rule. They land within about 0.01 R of our replay in most cells, and within 0.03 R in the ICT IFVG and SWEEP cells.
- So the ports are faithful, and most of the gap is the fill model.
- **Where this changes the answer:** the 02:00 fade. Its edge (+0.05 to +0.06 R) is smaller than the stop overshoot. Only an M5 or M1 replay can say which bound is closer to real fills.
- Everywhere else the sign does not change. Losing rules lose more in LEAN.

OtheVendor-F8s checked: entry at the signal bar's close quote vs the next open, bid/ask vs mid stop triggers, spread model, commission, swap, sizing, server-time alignment and look-ahead.
None changes a sign. The rollover spread at 00:00 server matters only for entries decided on that bar (fade `hour1`, see `fade-0200/COMPARE.md`).

## What could not be ported
- **RSI + stochastic M5 rebate EA (`~/failed-edges/edges/FX-008-rsi-stoch-m5-rebate-ea.md`).**
  - The EA source is not in the repo; only a review exists (`~/Development/algo-scan/V2_REVIEW.md`).
  - Its test used 2025-2026 M5 bars. The 2026 part is sealed (`~/failed-edges/reruns/scan_1105/RUN.md:9`), and the LEAN data built here is H1 only (`INSTALL.md`, step 5).
  - The review calls the trigger "internally contradictory" and both directions lost (-0.33 R, -0.23 R reversed). A port would test a rule nobody can state exactly.
- **The exact source cost line for continuation and ICT.** The ledgers used sealed h1f broker spreads wherever a pair had an h1f file (13 pairs for ICT, `reruns/ict/REPRODUCTION.md:3`). Both engines here use the Dukascopy fallback, which the source's own rerun also used.
- **2026 bars.** The weekly MR 3-pair figure (2011-2026) and the original scan's forward split include 2026. LEAN stops at 2025-12-31 by rule.
- **The exact four 02:00 fade survivors** were not saved. The six-config grid covers every tuple that fits the description.
- **Session and Donchian source numbers in R.** The scans report ATR units with XAUUSD included. Our replay in R on LEAN's universe stands in for them.
- **LN-001 (Vendor-F1-EURAUD, M5)** was ported to LEAN earlier, outside this folder, in Docker (`~/failed-edges/edges/LN-001-Vendor-F1-EURAUD-range-fade-lean-port.md`). It was not repeated.

## What LEAN's statistics add
- **PSR (probabilistic Sharpe ratio).** It is the chance the true Sharpe is above zero. It is 0% in every one of the 181 runs, including the profitable ones.
  - LEAN subtracts the US risk-free rate (`data/alternative/interest-rate/usa`) from daily returns.
  - At 0.2% risk a book making 1-2% a year sits below T-bills, so its Sharpe is negative. Example: weekly MR on 3 pairs made 24.187% with Sharpe -0.728.
  - Our own metrics report Sharpe with no risk-free rate (e.g. the fade's 0.6365, `metrics/scan_1105_fade0200/metrics.md:25`). The two are not comparable.
- **Capacity.** LEAN estimates how much capital fits before the trades move the market. Estimates run from $1.1M to $91M. Capacity is not what kills these edges; costs and fills are.
- **Turnover.** Daily traded value over equity ranges from 3.22% to 205.33%. The highest (over 180%) are the fade's lookback and late-hour sweeps and the ICT SWEEP cells.
- **Fees.** LEAN's "Total Fees" is commission only ($7/lot round trip); spread cost is inside the bid/ask fills. Example: the fade base run paid $22096.99 in commission.
- **Drawdown recovery** (days to regain a peak) and **Sortino** are reported per run in `STATISTICS.txt`.
- **Alpha, beta, Treynor and information ratio are 0 or meaningless here.** No benchmark is set, and LEAN's default (SPY) has no data on disk.

## Files
- `<slug>/COMPARE.md`: the comparison for each strategy, with source citations.
- `<slug>/variants.csv`: one row per variant: LEAN statistics, replay metrics, trade matching.
- `<slug>/variants/<id>/`: `config.json`, `lean.log`, `STATISTICS.txt`, `trades.csv`, LEAN summary json, `ours.csv`, `compare.json`.
- `specs/`: the variant definitions. `tools/`: conversion, run, replay and comparison scripts. `common/FeBase.cs`: shared costs, sizing and trade log.
- `tools/report.py` is an earlier draft generator. It was not used; it would copy `.cs` files into each strategy folder.

## Disk
`du -sh ~/failed-edges/lean` = 984 MB on 2026-11-12, of which `data/` is 154 MB. Free space on `/` was 36 GB.
