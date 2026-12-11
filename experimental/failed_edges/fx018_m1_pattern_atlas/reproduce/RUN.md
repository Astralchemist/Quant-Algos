# atlas_m1: RUN log (fork B, 2026-11-12, UTC)
| Time | Original | sha256 | Command | Wall |
|---|---|---|---|---|
| 12:52 | (stored CSV) run_grids.py atlas | - | nice .venv/bin/python run_grids.py atlas | ~3 s |
| 13:13 | atlas/atlas.py (copy; patch: also saves per-day pooled net pips per key to out/atlas_day.npz; run with cwd out/) | 80bf017c0b0b08b90725fd52d8af15c96b511e0957e594fa5d44ec4f8450fcf2 | tools/heavy.py -- ./run.sh (python3 ../atlas.py) | 195 s |
| 13:16 | run_grids.py atlas_day | - | (same run.sh) .venv/bin/python run_grids.py atlas_day | 31 s |
| 14:3x | run_grids.py title fix for 2 surfaces (data unchanged, re-rendered from the stored JSON) | - | nice python (inline) | 5 s |
Reproduction: out/atlas_keys.csv equals algo-scan/atlas/atlas_keys.csv (max |diff| 0 on n/net/t columns); "discovery pass 4 validation pass 0 test pass 0" as RUNS.md #21.
Inputs read: duka/npz M1 (2011-2025), data/fx_spread_by_minute.pkl, MT5 tick_specs.csv (as the original).
