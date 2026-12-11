# fx_carry: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/protocol_2026-11-08/fxcarry_indextrend.py`  sha256 `1b94e48dbf4ff63a42c162f12278ddfd6012ba7f4ba5f51ccd72a5e1d6c36bb6`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `fxcarry_indextrend.py` | `fxc_repro.out` | reproduction (H1 and H2 together) | 28 s |
| `fxc_variants.py` | `fxc_variants.log` | battery + variants + 3D for H1 FX carry and H2 index trend | 224 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

Attempt 1 (log `fxc_variants_attempt1_KeyError.log`) wrote the H1 FX-carry outputs, then failed at H2 (IDX dict lives after the definitions
block); IDX/CST were copied into fxc_variants.py and the whole script rerun (`fxc_variants.log`). fxc_repro.out matches
fxcarry_indextrend.out on every line the stored file has; the stored file lacks the 9 per-class/per-instrument H2 lines the script prints.
