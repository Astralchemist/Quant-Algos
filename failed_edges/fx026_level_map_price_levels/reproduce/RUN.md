# level_map: run record (fork C, written 2026-11-12)

Originals (read-only) and sha256:

- `~/Development/algo-scan/levels/level_map.py`  sha256 `048696e4fd1f9015178176321878c2c04d8b20e21fadb1a96218ffbe664b3ba7`

Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),
launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).

| Script | Log/output | What | Wall time |
|---|---|---|---|
| `level_variants.py` | `level_variants.log` | reproduction of 570 cells + 4 new horizons + battery + 3D | 36 s |

All variants other than the pre-registered rule(s) are EXPLORATORY (seen data).

Reproduction: all 570 cells identical to levels/level_map_real.csv (max |diff| 0). The source main() (which writes into levels/) is not executed.
