#!/bin/bash
cd ~/failed-edges/reruns/scan_1105
until grep -q "rc=" out/run_times.log; do sleep 15; done
t0=$(date +%s); echo "== $(date -u +%FT%TZ) .venv/bin/python run_scan1105.py" >> out/run_times.log
~/failed-edges/.venv/bin/python run_scan1105.py > out/run_scan1105.stdout 2>&1
echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> out/run_times.log
