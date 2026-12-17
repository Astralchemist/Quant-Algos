# leadlag: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/leadlag.py`  sha256 `7b5f88d2e875c616a72981f7ff688842d6d13c39ceb0955413ea2c57f3f2fe9a`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `leadlag_variants.py` | `leadlag_variants.log` | battery H1/H2 + variants + 3D (defs from the copied leadlag.py) | 54 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).
