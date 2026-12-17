#!/bin/bash
cd ~/failed-edges/reruns/mega_common
export SURR=1 PYTHONDONTWRITEBYTECODE=1
H=~/failed-edges/tools/heavy.py; PY=~/failed-edges/.venv/bin/python
for f in mega_grid mega_zscore mega_zscore_sweep2; do
  mkdir -p ../$f
  $H -n 1 --log ../$f/extend.log -- $PY extend_variants.py $f 10000
  $H -n 1 --log ../$f/analysis.log -- $PY grid_analysis.py $f
done
echo CHAIN2_DONE $(date -u)
