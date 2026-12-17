#!/bin/bash
# failed-edges fork A: full reproduction of the stored prior-cost grids (copies of protocol_2026-11-08 scripts)
cd ~/failed-edges/reruns/mega_common
export SURR=1 COSTMODE=prior PYTHONDONTWRITEBYTECODE=1
H=~/failed-edges/tools/heavy.py
$H -n 2 --log out_sweep_prior.log -- python3 sweep.py
$H -n 2 --log out_sweep2_prior.log -- python3 sweep2.py
$H -n 2 --log out_grid_prior.log -- python3 families.py grid
echo REPRO_DONE $(date -u)
