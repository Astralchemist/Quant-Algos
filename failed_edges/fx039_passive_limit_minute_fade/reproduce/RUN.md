# passive_fade: RUN log (fork B)

No re-run. passive_fade.py charges commission from data/h1f_*.npz (sealed 2026 files), so it is not executed.
| Date (UTC) | Script | Command | Wall |
|---|---|---|---|
| 2026-11-12 ~12:52 | reruns/passive_fade/run_grids.py (reads protocol_2026-11-08/passive_fade_cells.csv only; original passive_fade.py sha256 f548c200d7ef2c65fe2fe68a405afe05ece0bd0cdd193e3e9e8a646e0d55b1ab) | `nice -n 10 ../../.venv/bin/python run_grids.py passive` | ~3 s |
