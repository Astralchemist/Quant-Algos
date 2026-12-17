# scan_1105: RUN log (fork B, 2026-11-12, UTC)
| Time | Original | sha256 | Command | Wall |
|---|---|---|---|---|
| 12:43 | code/scan.py (patched copy: no h1f append, OUT -> out/, Pool size) | e5d70e57b55ed227428d9bec5ccf7376b172f68f51c3cec4c569216548a3627a | tools/heavy.py -- ./run.sh (python3 scan.py fade,brk,brkall,mr,season 2006 2025) | 685 s |
| 13:28 | (new) run_scan1105.py | - | tools/heavy.py -- ./run2.sh | 99 s |
Reproduction (out/run_scan1105.log): fade 54,432 rows (= results/fade.log count; the original grid CSV was not kept);
brk 4,050 rows, fit_n identical 100%, fit_mean corr 0.993; season 120 rows, fit_n identical, corr 0.999;
**mr 240 rows: fit_n differs (e.g. 37,612 vs 38,601; ~2.5% fewer) and corr 0.931 -> NOT reproduced; cause not found**
(swap fix explains mean shifts, not trade counts). fwd split is empty by design (2026 sealed). Means are in ATR units and now include swap (bug 3 fix).
Per-family variants: metrics/scan_1105_{fade,brk,brkall,mr,season}/variants.csv (stored split stats; no monthly series -> no PBO/DSR there).
02:00 fade survivor battery + 3D: metrics/scan_1105_fade0200, models3d/scan_1105_fade0200.
