# Disclosed incident (2026-11-12, fork A)

The copied `portfolio.py` and `pockets.py` dumped `portfolio_series.pkl` (13:01 UTC) and `pockets_series.pkl` (13:02 UTC)
with a RELATIVE path. Because the copied `sweep.py` calls `os.chdir(~/Development/algo-scan/holdout_mp)` on import
(unchanged from the source), both files landed in the read-only source folder `~/Development/algo-scan/holdout_mp/`.

Action: both files were moved (not copied) into this folder right after each run; `holdout_mp/` holds no `*series*` file
afterwards (checked with ls), and `find ~/Development/algo-scan ~/duka -newermt "2026-11-12 12:20" -type f` (excluding .git)
lists nothing. No existing source file was overwritten (new filenames only).
Fix: both dump lines now use absolute paths under ~/failed-edges. All copies were audited for writes: every remaining write
is to an absolute ~/failed-edges path; the two copied writers that could target a source dir (`mp_eval.py` data build,
`scan.py` main CSV) now raise instead of writing.
