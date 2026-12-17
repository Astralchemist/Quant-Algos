# reruns/duka_qc571: QC #571 gold NY trend breakout port (duka #8; EXPLORATORY, seen data)

| Date (UTC) | Command | Original sha256 | Wall |
|---|---|---|---|
| 2026-11-12 ~13:40 | `tools/heavy.py -n 1 -- .venv/bin/python qc571_run.py` (imports the local, unchanged copy of strategy_kit.py) | strategy_kit.py 7a0a981cc49593bc5b825b1ded3e92ddecdd239c6ec83e92f8c61fdf896d6243; kit_explore_571.py 2f9eb9af4aadbd1ccd793d442b9f7e08498c977586709f543c51bb08ef8f4ca2; kit_null_571.py aea877c5480c5ddfd9fdacad17ef5b7e941eeef146fb094be9c015f3e10c9373 | 163.2 s |

Input: ~/vendor-F1-research/h1_XAUUSD.csv (IC H1 gold 2016-2026, SEEN for 571 per ~/duka/DATA_LEDGER.md). The stored trade lists ~/duka/qc571_*.csv are also scored.
Reproduction: the baseline gives 218 trades, matching the 218 rows of ~/duka/qc571_XAUUSD_h1.csv exactly. Random-entry null (strategy_kit.random_null, 200 sims): p = 0.045. No ledger headline exists (~/duka/RUNS.md #8: outcome not recorded).
