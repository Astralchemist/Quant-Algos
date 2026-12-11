# Run ledger: vendor-F1-research

Every run found in this directory, oldest first. Built 2026-11-08 by reading the files only; nothing was re-run.

- Every number is copied from the file in the **Source** column. "outcome not recorded" = no file states a verdict.
- No run in this directory wrote a verdict or summary. The result CSVs hold per-config numbers only; nobody has yet
  written down which config (if any) passed. Picking a "best row" now would be a new analysis, so it is not done here.
- **Date** is the output file's modification time (*mtime*, 2026-11-02 unless noted), not a logged start time.

| # | Date (*mtime*) | Script | Inputs | Output file(s) | Verdict / outcome as stated | Source |
|---|----------------|--------|--------|----------------|-----------------------------|--------|
| 1 | 2026-11-02 08:48 | `python3 research.py` | `bars_{EURAUD,AUDCAD,NZDCAD,GBPCAD,EURSGD,EURCAD,XAUUSD,EURUSD,USDCAD,EURGBP}.csv`, `vendor_trades.csv` | `grid_results.csv`; stdout `run.out`, stderr `run.err` | "saved grid_results.csv 2160" (rows). Verdict: outcome not recorded. `run.err` = bar-load counts + pandas deprecation warnings | run.out; run.err; research.py docstring |
| 2 | 2026-11-02 08:59 | `python3 research_momo.py` | same bars, `vendor_trades.csv` | `momo_results.csv` (240 rows) | outcome not recorded (no log kept). Motivation stated in the docstring: vendor's 2026 side is opposite the prior-60-min return in 88 % of trades vs 59 % for the prior-range rule | research_momo.py docstring |
| 3 | 2026-11-02 09:09-09:12 | `python3 sim_ticks.py` | `ticks_{EURGBP,EURCAD,USDCAD,GBPCAD,AUDCAD,EURAUD,EURUSD,NZDCAD}.csv`, `tick_specs.csv` | `tick_grid.csv` (not committed, 6.2 MB); `sim.out`, `sim.err` | "saved tick_grid.csv 25920" (rows). Fit/test nights per pair in `sim.err`. Verdict: outcome not recorded | sim.out; sim.err |
| 4 | 2026-11-02 09:33 | `python3 icm_research.py` | ticks for GBPCAD, EURCAD, EURAUD, EURUSD; `tick_specs.csv` | `icm_grid.csv` (288 rows) | outcome not recorded (no log kept) | icm_research.py docstring |
| 5 | 2026-11-02 09:41-10:30 | `~/myfxbook-algos/sim_gold.py <this dir> <systems dir>` | XAUUSD tick CSV (via `dayticks_XAUUSD.csv`, now a dangling symlink) cached to `gold_{t,b,a,day}.npy` (09:42) | `gold_grid.csv` (180 rows: Vendor-G1 and Vendor-G2 configs); `gold.out`, `gold.err` | `gold.out` is **empty** (0 bytes) although the script prints a fit->test survival count per system; `gold.err` holds only a "6 leaked semaphore objects" warning. **outcome not recorded** | gold.out; gold.err; ~/myfxbook-algos/sim_gold.py lines 186-200 |
| 6 | 2026-11-03 06:57-07:04 | unknown (no script here writes these) | MT5 export | `d1_XAUUSD.csv`, `h1_XAUUSD.csv` (h1 not committed) | outcome not recorded | file mtimes |

## Inconsistencies

- **I-1** `gold.out` empty: the printed summary of the gold test was lost (stdout probably buffered or redirected
  elsewhere). Only `gold_grid.csv` remains.
- **I-2** `tick_specs_gold.csv` and `dayticks_XAUUSD.csv` are dangling symlinks: their target directory
  `.../MetaTrader 5 IC Research/MQL5/Files/` no longer exists, so run 5 cannot be reproduced from the raw ticks
  (the `.npy` cache is still on disk).
- **I-3** `bars_{AUDNZD,AUDUSD,EURCHF,GBPAUD,GBPUSD}.csv` (09:31) are not in any script's symbol list here; no run using them is recorded.
- **I-4** No `*.sha256` files, and no script producing `d1_/h1_XAUUSD.csv`.
