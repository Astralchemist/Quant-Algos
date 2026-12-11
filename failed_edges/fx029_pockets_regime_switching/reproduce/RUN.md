# protocol_pockets_portfolio: run log (failed-edges fork A)

All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from `~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` (shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).

| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |
|---|---|---|---|---|---|
| 2026-11-12 | `protocol_2026-11-08/portfolio.py` | `e045b45b3a0bf72b...` | `python3 portfolio.py (copy; audit.py copy reads stored protocol raws)` | 89s (slots 1, rc 0); 241s (slots 1, rc 0) | `reruns/protocol_pockets_portfolio/heavy.log` |
| 2026-11-12 | `protocol_2026-11-08/pockets.py` | `f46b90e2e165c47b...` | `python3 pockets.py (copy)` | 89s (slots 1, rc 0); 241s (slots 1, rc 0) | `reruns/protocol_pockets_portfolio/heavy.log` |
| 2026-11-12 | `(new) misc_analysis.py` | `n/a (new script)...` | `.venv/bin/python misc_analysis.py portfolio / pockets` | 2s (slots 1, rc 1); 2s (slots 1, rc 1) | `reruns/mega_common/misc_pockets.log` |



## Disclosed incident
See INCIDENT.md: the two series dumps of the portfolio/pockets copies first landed in ~/Development/algo-scan/holdout_mp/ (relative path after os.chdir); moved out, paths fixed.
