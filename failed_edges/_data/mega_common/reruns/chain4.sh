#!/bin/bash
cd ~/failed-edges/reruns/mega_common
while ! grep -q REPRO_DONE run_repro.out; do sleep 60; done
export SURR=1 COSTMODE=prior PYTHONDONTWRITEBYTECODE=1
H=~/failed-edges/tools/heavy.py
python3 compare_raw.py > repro_compare.out 2>&1
cp ~/Development/algo-scan/mega_sweep/fade_raw.npz out/prior/fade_raw.npz   # fade NOT rerun here (other family); needed by score_any.py
$H -n 1 --log heavy_score.log -- bash -c "python3 score.py > out/prior/score_rerun.out 2>&1"
$H -n 1 --log heavy_score.log -- bash -c "python3 score_any.py > out/prior/score_any_rerun.out 2>&1"
echo CHAIN4_DONE $(date -u)
