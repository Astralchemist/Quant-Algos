# index_weekly_mr: RUN log (fork B)

| Date (UTC) | Original script | sha256 of original | Command (run here) | Wall |
|---|---|---|---|---|
| 2026-11-12 ~12:50 | algo-scan/code/index_mr.py (logic copied into run_index.py; unmodified copy kept as index_mr_orig.py) | 4956c94c2443c6d58dba8271c08a6699cd3056d2c4b9e6f8eb0ae3cf12029b37 | `nice -n 10 ~/failed-edges/.venv/bin/python run_index.py` | 18.7 s |

- Data: algo-scan/data/idx_{NAS100,US30,SPX}.csv, rows before 2026-01-01 only.
- Reproduction (out/run_index.log): fit-period t and val-period t of all 180 source configs identical to results/index_scan.csv
  (max |diff| 3.6e-15); test-period t differs by up to 0.147 (source data ran into 2026, so late-2025 trades exited later). Best fit t -1.44 = ledger "best fit -1.44".
- Source quirk kept for reproduction: index_mr.py takes the signal from the entry bars own close and enters at that bars open (look-ahead). Every variant inherits it.
