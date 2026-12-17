#!/bin/bash
# 11-05 scan families re-run: data cut 2025-12-31 (h1f sealed -> fwd split empty), swap fix in place
cd ~/failed-edges/reruns/scan_1105
t0=$(date +%s); echo "== $(date -u +%FT%TZ) /usr/bin/python3 scan.py fade,brk,brkall,mr,season 2006 2025" >> out/run_times.log
/usr/bin/python3 scan.py fade,brk,brkall,mr,season 2006 2025 > out/scan.out 2> out/scan.err
echo "rc=$? wall=$(( $(date +%s)-t0 ))s" >> out/run_times.log
