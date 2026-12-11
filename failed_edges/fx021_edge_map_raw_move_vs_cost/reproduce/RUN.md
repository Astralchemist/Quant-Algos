# mega_edge_map: run log (failed-edges fork A)

All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from `~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` (shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).

| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |
|---|---|---|---|---|---|
| 2026-11-12 | `mega_sweep/edge_map.py` | `d03686d1646dc331...` | `.venv/bin/python edge_dump.py (imports the copied edge_map.py; adds event dump + NEW cells)` | 49s (slots 1, rc 1); 47s (slots 1, rc 0) | `reruns/mega_edge_map/edge_dump.log` |


