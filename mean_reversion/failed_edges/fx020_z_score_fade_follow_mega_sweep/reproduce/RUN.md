# mega_zscore_sweep2: run log (failed-edges fork A)

All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from `~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` (shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).

| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |
|---|---|---|---|---|---|
| 2026-11-12 | `protocol_2026-11-08/sweep2.py` | `efa34d4fb70876be...` | `SURR=1 COSTMODE=prior python3 sweep2.py` | 1559s (slots 2, rc 0) | `reruns/mega_common/out_sweep2_prior.log` |
| 2026-11-12 | `protocol_2026-11-08/score_any.py` | `737a1ca2f2e4fc3d...` | `SURR=1 COSTMODE=prior python3 score.py / score_any.py (on our rerun)` | 16s (slots 1, rc 0); 20s (slots 1, rc 0) | `reruns/mega_common/heavy_score.log` |
| 2026-11-12 | `(new) extend_variants.py` | `n/a (new script)...` | `.venv/bin/python extend_variants.py mega_zscore_sweep2 10000` | 381s (slots 1, rc 0) | `reruns/mega_zscore_sweep2/extend.log` |
| 2026-11-12 | `(new) grid_analysis.py` | `n/a (new script)...` | `.venv/bin/python grid_analysis.py mega_zscore_sweep2` | 90s (slots 1, rc 0) | `reruns/mega_zscore_sweep2/analysis.log` |

Reproduction: `reruns/mega_common/repro_compare.json` (full grid vs stored), `analysis_summary.json` (selected config monthly vector vs stored, booked by ENTRY month as the source does).
