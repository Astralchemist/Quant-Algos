# weekly_mr_base: RUN log (fork B, 2026-11-12, UTC)

All copies patched only for: sealed data (scan.load never appends data/h1f_*; window ends 2025-12-31), output paths
(-> out/), Pool size (HEAVY_WORKERS). Original sha256 in ORIGINAL_SHA256.txt. Interpreter for copies: /usr/bin/python3 (same as source runs).

| Time | Original | sha256 (original) | Command | Wall |
|---|---|---|---|---|
| 12:32 | code/true_r_report.py | 65a64e27693e5d5c7b16ad2ae7e46bd5fefbc3c9b8c019da20d94a6246c2aec4 | tools/heavy.py -- ./run_repro.sh (runs the 5 lines below) | 23 s |
| 12:32 | code/final_eval.py | 8846d663266010d7caf789c6059c9ba9671c578899c8eac1946ef0bf88afbe1a | python3 final_eval.py 3 | 2 s |
| 12:32 | code/gate_compare.py | 8086f0a9ec887ffe0230f089163e46a45d752a8c036d7fe48443db5eaed08dc1 | python3 gate_compare.py | 3 s |
| 12:33 | code/exit_study.py | 04507383f8859d17ef660b928706dff1c09ab04b666f3a3532ca5c17bf50f111 | python3 exit_study.py | 15 s |
| 12:36 | code/env_scan.py (+ snr.py, scan_daily.py deps) | dc8a9623f470e3ec564e5b517fd47b5ada27fbabe1c976d5ff4394806ed2dbee | nice python3 env_scan.py (first try failed: scan_daily.py missing; copied, re-run) | 3 s |
| 13:10 | (new) run_wmr.py + wmr_lib.py (generic simulator, validated vs scan.simulate_z) | - | tools/heavy.py -- .venv/bin/python run_wmr.py | 146 s |
| 14:08 | (new) ../fix_pbo_dsr.py | - | tools/heavy.py -- .venv/bin/python fix_pbo_dsr.py weekly_mr_base weekly_mr_base/out/variant_monthly.npz 0.002 | 14 s |

Results (out/):
- true_r_report.out: 3 pairs 2011-2025 **2297 trades, mean R +0.062**, t 2.99 = ledger subset of results/true_r_trades.csv with entry < 2026 (2297, +0.0620) -> REPRODUCED exactly.
  Ledger headline +0.067 R (2419 trades) includes 2026-01..10 (sealed h1f) -> not reproducible by rule; mismatch +0.005 R explained by the cut.
- final_eval.out: base +0.068 / x2 +0.032 / x3 -0.003 R vs ledger +0.072 / +0.035 / -0.000 (final_eval_fixed.txt, 2006-2026); diff <= 0.004 R, all from dropping 2026.
- gate_compare.out: ATR/price gate base +0.102 R, stress +0.061 (no ledger file; AGENT_NOTES_CLAUDE.md s.7 table only).
- exit_study.out/csv: re-run of the original (note: the original subtracts swap with the pre-fix sign, kept as is). run_wmr.py re-implements the 450 exits with the fixed sign.
- env_scan.csv: 60 buckets (ledger says "~170 conditions"; this script yields 60 rows; ATR units, not R).
- run_wmr_base.log: gsim == scan.simulate_z on all 3 pairs (same entries, max |dR| 2.6e-14); variants 3,489; timing null; PBO; battery.
