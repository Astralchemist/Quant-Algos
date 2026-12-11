#!/bin/bash
# reproduction of existing weekly MR runs, data cut at 2025-12-31 (h1f sealed)
cd ~/failed-edges/reruns/weekly_mr_base
PY=/usr/bin/python3
for s in "true_r_report.py" "final_eval.py 3" "gate_compare.py" "env_scan.py" "exit_study.py"; do
  n=$(echo $s | cut -d" " -f1 | sed "s/.py//")
  t0=$(date +%s); echo "== $(date -u +%FT%TZ) $PY $s" >> out/run_times.log
  $PY $s > out/$n.out 2> out/$n.err
  echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> out/run_times.log
done
