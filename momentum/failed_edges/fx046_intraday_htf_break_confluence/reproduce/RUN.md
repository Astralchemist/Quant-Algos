# intraday_confluence: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/intraday.py`  sha256 `f4c75592055608efed9c2f34d18284f308fa2f84ec5740b94e72f0897e985606`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `intraday_variants.py` | `intraday_variants.log` | reproduction table + battery + variants + 3D | 100 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

FX commission read from data/h1_*.npz instead of h1f_*.npz. JUDGED and FX R/trade reproduce intraday.out exactly (REPRODUCTION.md).
