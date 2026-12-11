#!/bin/bash
cd ~/failed-edges/reruns/atlas_m1/out
t0=$(date +%s); echo "== $(date -u +%FT%TZ) /usr/bin/python3 ../atlas.py (cwd out/)" >> run_times.log
/usr/bin/python3 ../atlas.py > atlas.out 2> atlas.err
echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> run_times.log
cd ~/failed-edges/reruns/atlas_m1
t0=$(date +%s); echo "== $(date -u +%FT%TZ) .venv/bin/python run_grids.py atlas_day" >> out/run_times.log
~/failed-edges/.venv/bin/python run_grids.py atlas_day > out/atlas_day.stdout 2>&1
echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> out/run_times.log
