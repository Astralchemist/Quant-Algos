# ict: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/ict.py`  sha256 `7d23c3fde0fe7e9e62a0659f967284322d427a93d952bf65bafa8e994d4d8608`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `ict_variants.py` | `ict_variants.log` | reproduction table (REPRODUCTION.md) + battery per cell + variants + 3D | 223 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

Attempt 1 (log `ict_variants_attempt1_killed.log`) was killed (rc -9, memory) inside the battery: metrics/battery.py block_bootstrap_ci
built a 5000 x n index array (2.9 GB for 72k trades). Fixed in battery.py (chunked, identical draws; tests pass) and rerun = `ict_variants.log`.
Sealed-data change: the source read the broker spread from data/h1f_*.npz; here all pairs use the source fallback (Dukascopy hourly
median spread 2021+ plus commission). Trade counts match ict.out exactly; net R/trade is 0.02-0.07 R lower (see REPRODUCTION.md).
