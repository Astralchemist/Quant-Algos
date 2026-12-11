# crypto_carry: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/carry.py`  sha256 `774309d9c5a56b9d4dd18ec11d85b4a3febcb11ec4f2f3a39fcc0ded7c2dcc37`
- `~/Development/algo-scan/protocol_2026-11-08/carry_daily.py (not rerun; carry_daily.pkl is read)`  sha256 `14cb1373d726f273728591ea84b28ceecc0e4114aeafc834e5b8c574b60da6f8`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `carry.py` | `carry_repro.out` | reproduction (pickle path patched) | 18 s |
| `carry_variants.py` | `carry_variants.log` | battery A/B + variants + 3D | 206 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

An earlier run (log `variants.log`, 12:39) used the variance of ALL trial Sharpes (incl. mirror-image reverse trades) for DSR; it was
superseded by `carry_variants.log` (same-direction trial variance). The same applies to trend_xasset/variants.log.
Reproduction: carry_repro.out = carry_clean.out on every headline line.
