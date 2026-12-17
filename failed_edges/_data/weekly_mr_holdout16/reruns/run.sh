#!/bin/bash
cd ~/failed-edges/reruns/weekly_mr_holdout16
t0=$(date +%s); echo "== $(date -u +%FT%TZ) /usr/bin/python3 mp_eval.py" >> out/run_times.log
/usr/bin/python3 mp_eval.py > out/mp_holdout.out 2> out/mp_eval.err
echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> out/run_times.log
