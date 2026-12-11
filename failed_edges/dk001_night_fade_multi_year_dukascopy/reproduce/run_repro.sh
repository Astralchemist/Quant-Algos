#!/bin/bash
# reproduction of duka #6 (cost variants, prereg holdout 2006-2010, normal costs) with trade dumps.
# Other source runs (#6 stress/seen, #11 books) are reproduced with nf_engine.py (validate.csv) instead, to save CPU slots.
cd ~/failed-edges/reruns/duka_night_fade
D=~/duka
date -u
SPREAD_MULT=1 python3 cost_eval.py $D/npz_cost ~/vendor-F1-research 2006-01-01 2010-12-31 holdout > cost_holdout_repro.out 2>&1
date -u
