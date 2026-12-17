# htf_zones: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/htf.py`  sha256 `78e0566948e278b140e2cdc74d35d92427c7c7aad38a0072db370296aad83ebc`
- `~/Development/algo-scan/protocol_2026-11-08/htf_stack.py`  sha256 `7c44b4649758c00af7db2831253d74c33bb5ed4fde5e74019b825f6e629a239c`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `htf_grid.py` | `None` | copies the 23-cell table from htf.out; no rerun | n/a |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).
