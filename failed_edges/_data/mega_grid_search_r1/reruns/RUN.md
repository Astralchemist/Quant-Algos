# mega_grid_search_r1: run log (failed-edges fork A)

All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from `~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` (shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).

| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |
|---|---|---|---|---|---|
| 2026-11-12 | `protocol_2026-11-08/search.py` | `a6563bd2c49aa4d1...` | `.venv/bin/python search_r1.py (candidate re-sim, 2007-2025; holdout never loaded)` | 17s (slots 1, rc 0) | `reruns/mega_grid_search_r1/search_r1.log` |


