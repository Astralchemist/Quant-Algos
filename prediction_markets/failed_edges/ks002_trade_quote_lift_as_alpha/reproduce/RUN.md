# reruns/kalshi_orderflow_24h: Kalshi study 1 rerun, 24 h capture (SEEN data in ~/kalshi/data; data2 never read)

| Date (UTC) | Command | Original sha256 | Wall |
|---|---|---|---|
| 2026-11-12 13:30 | `tools/heavy.py -n 1 -- sh -c "python3 leaks2.py > leaks2_repro.out"` | ~/kalshi/02-analysis/leaks2.py 6b1895135969e90e2ac6ba9fa3362b0bb99a5e7b47e8bd19c09f09bdf37f08a4 (copy changes: absolute input paths; first 787,897 book rows and 27,996 trade rows = the run-5 state, because ~20 min of rows were appended later, RUNS.md #6; local history file; recs.csv dump) | 12.4 s |
| 2026-11-12 ~14:10 | `nice -n 10 .venv/bin/python kof_post.py` | new script | ~10+ min |

Reproduction: the MARKOUT table in leaks2_repro.out is identical to ~/kalshi/data/final/leaks2.txt (30/60/120/300 s: n 22768/22765/22736/22605; means 0.349/0.343/0.560/0.494 c).
