# Run ledger and data validation: lean-work (EuraudM5 LEAN port)

Numbers are copied from the cited log/result file (LEAN `STATISTICS::` lines). Runs are
`./run_backtest.sh` in `quantconnect/lean:latest`, 2026-11-02. Only the final
`EuraudM5.py` is kept; the code change between runs is not recorded.
Account currency AUD (`run10.log`: `setting account currency to AUD`); LEAN prints `$` regardless.

| Run | Log | Outcome |
|---|---|---|
| 1 | `run1.log` | Failed at init: `Unable to locate symbol properties file: Data/symbol-properties/symbol-properties-database.csv` |
| 2 | `run2.log` | Failed at init: `'Security' object has no attribute 'SetLotSize'` |
| 3 | `run3.log` | Custom data reader exception (`EURAUD.EuraudM5Bar ... PythonException`); Total Orders 0, End Equity 10000, Net Profit 0% |
| 4 | `run4.log` | Total Orders 732 but `The conversion rate for USD is not available` (buying-power check); End Equity 10000, Net Profit 0%, Total Fees $0.00 |
| 5 | `run5.log` | Same as run 4: Total Orders 732, End Equity 10000, Net Profit 0%, Total Fees $0.00 |
| 6 | `run6.log` | Same as run 4: Total Orders 732, End Equity 10000, Net Profit 0%, Total Fees $0.00 |
| 7 | `run7.log` | Total Orders 732, Net Profit -34.800%, Sharpe -9.421, Drawdown 34.800%, Win Rate 11%, Total Fees $2562.00, End Equity 6520.02 |
| 8 | `run8.log` | Total Orders 731, Net Profit -20.543%, Sharpe -5.199, Drawdown 20.500%, Win Rate 19%, Total Fees $2558.50, End Equity 7945.73 |
| 9 | `run9.log` | Identical statistics to run 8 (-20.543%, Sharpe -5.199, DD 20.500%, Win 19%) |
| 10 | `run10.log`, `results/EuraudSessionFade-summary.json` | Total Orders 731, Net Profit 94.459%, Sharpe 1.073, PSR 44.924%, Drawdown 39.700%, Win Rate 74%, Total Fees $2558.50, End Equity 19445.85. This is the "First result" in README.md |

`results/EuraudSessionFade*` (07:30) belong to run 10. One `data-monitor-report-*.json` and
`failed-data-requests-*.txt` per run 3-10 (timestamps 07:23-07:30). `results/log.txt` (3.0 MB) is gitignored.

Multiplicity note: runs 7-10 are successive versions of one strategy on the same 22-month sample;
the run-10 figures are the best of these iterations, not an out-of-sample result.

## Data validation

- Input: `data/custom/euraud/m5.csv` (7.7 MB, gitignored). First row `20250101 02:00`, last row `20261030 22:55`, 161877 lines (read at import).
- First rows are flat bars (`20250101 02:00,1.67172,1.67172,1.67172,1.67172`).
- LEAN data monitor, every run 3-10: `failed-data-requests-percentage: 100.0` (e.g. run 10: 1 succeeded, 679 failed of 680). Failures are LEAN default requests not present locally: 676 `/forex/oanda/minute/audusd/*_quote.zip`, plus `/forex/oanda/daily`, `/equity/usa/hour`, `/alternative/interest-rate/usa` (`results/failed-data-requests-20261102073008548.txt`). The custom EURAUD feed is not counted there.
- `data/market-hours/` and `data/symbol-properties/` are copies from the LEAN image (README.md); no checksum recorded.

## Inconsistencies

- README.md says data runs "2025-01-01 to 2026-11-01"; the file ends `20261030 22:55` and the algorithm sets end date 2026-10-30 (`EuraudM5.py`).
- README.md reports fees as "2,558.50 AUD"; logs print `$2558.50` (LEAN symbol, account is AUD).
- README.md "0.6 pip constant slippage" vs `ConstantSlippageModel(0.00006)` in `EuraudM5.py` (0.6 pip on EURAUD: consistent).
