# index_trend: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/fxcarry_indextrend.py`  sha256 `1b94e48dbf4ff63a42c162f12278ddfd6012ba7f4ba5f51ccd72a5e1d6c36bb6`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `(shared with fx_carry)` | `../fx_carry/fxc_variants.log` | see reruns/fx_carry | 224 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).
Script and logs live in reruns/fx_carry (H1 and H2 share fxcarry_indextrend.py).
