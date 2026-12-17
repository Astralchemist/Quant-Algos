# trend_xasset: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/trend.py`  sha256 `74e750bead6a3684484624498bca8b44cbb175695c3326259b37a5fe0da118e3`
- `~/Development/algo-scan/protocol_2026-11-08/crypto_daily.py (not rerun; its pickle crypto_daily.pkl is read)`  sha256 `671b291172e1693f34aaf8d13b9eea2c0161422dfd4232a81c869ef0a1fb69ed`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `trend.py` | `trend_repro.out` | reproduction of the frozen run (paths patched: crypto_daily.pkl absolute) | 24 s |
| `trend_variants.py` | `trend_variants.log` | battery + variants + 3D | 255 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

trend_repro.out reproduces trend.out exactly (+1.52 %/yr, NW t +1.41, timing null 95th +1.79). The battery uses gold cut < 2026
(task rule), which moves the weekly figure to +1.43 %/yr, t +1.32 (metrics.json weekly_*_original_def).
