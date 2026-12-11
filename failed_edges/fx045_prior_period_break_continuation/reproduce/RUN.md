# continuation: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/continuation.py`  sha256 `ab9afb50d1b36a20971572a47aa93aadf4e0eb64aca4f9e3bfcb8997d4921d53`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `cont_variants.py` | `cont_variants.log` | reproduction table + battery + variants + 3D | 113 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

Sealed-data change: fx_costs() read data/h1f_*.npz (incl. h1f_XAUUSD); replaced by the source fallback for FX and gold. Crypto reproduces
exactly (n 17958 vs 17962: cut at 2026-11-07), gold within 0.003 R, FX net 0.01-0.02 R/trade lower (REPRODUCTION.md).
