# reruns/vendor-F1-research: Vendor-F1-EURAUD / Vendor-F2 reconstruction grids (Vendor-F1 RUNS.md #1-#5)

Originals: 025f964eac071cf96a9a79798984b7afb49db7ecdced69782a08a00ad4f6910f  ~/vendor-F1-research/research.py;61399c21d7fc3b08b75a5aa764d4ac36d41103c1b00e6d12a74a85d12659602b  ~/vendor-F1-research/research_momo.py;
Copies add only a trade-list dump (_DUMP to trades_research.csv.gz / trades_momo.csv.gz).

| Date (UTC) | Command | Wall | Result |
|---|---|---|---|
| 2026-11-12 ~14:00 | tools/heavy.py -n 1 -- sh -c "python3 research.py ~/vendor-F1-research; python3 research_momo.py ~/vendor-F1-research" | 244.4 s | grid_results.csv (2160 rows) and momo_results.csv (240 rows) IDENTICAL to the originals (all cells, rounded 1e-6) |
| 2026-11-12 ~13:00 | nice .venv/bin/python vf1_summary.py | < 30 s | tick_grid / icm_grid / gold_grid summaries from the stored CSVs (not rerun) |
| 2026-11-12 ~14:25 | tools/heavy.py -n 1 -- .venv/bin/python vf1_post.py | see heavy_scrpost.log | metrics/vendor-F1-research, metrics/vf1_momo, models3d/vendor-F1-research, models3d/vf1_momo |
