# mega_combo: run log (failed-edges fork A)

All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from `~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` (shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).

| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |
|---|---|---|---|---|---|
| 2026-11-12 | `mega_sweep/mega_combo.py` | `7e4e63d80bfa4684...` | `python3 mega_combo.py (in reruns/mega_combo)` | 16s (slots 1, rc 0); 20s (slots 1, rc 0) | `reruns/mega_combo/heavy.log` |
| 2026-11-12 | `mega_sweep/exits_regime.py` | `f0ed485541446ec5...` | `python3 exits_regime.py (in reruns/mega_combo)` | 16s (slots 1, rc 0); 20s (slots 1, rc 0) | `reruns/mega_combo/heavy.log` |
| 2026-11-12 | `(new) misc_analysis.py` | `n/a (new script)...` | `.venv/bin/python misc_analysis.py combo / exits` | 17s (slots 1, rc 0) | `reruns/mega_common/misc_combo.log` |


