# timemap: RUN log (fork B)
timemap.py is NOT re-run: its cost table reads data/h1f_*.npz (sealed). sha256 of original: 25f2b14f9d710197abf9d9b53379baa1534e7d253674e564e6361dc154d97934
| Time (UTC) | Script | Command | Wall |
|---|---|---|---|
| 2026-11-12 ~13:2x | run_grids.py timemap (part A rebuilt from 2007-2025 H1 bars; per pair-hour cost read from stored timemap_cells.csv) | tools/heavy.py -- .venv/bin/python run_grids.py timemap | 36 s |
Reproduction: all 2,280 part A cells match the stored timemap_cells.csv (n, gross, net, t, dir; max |diff| 3e-14).
Parts B, C, D not rebuilt (C/D need the h1f cost table for minute data) -> grid-level only from the stored CSV.
