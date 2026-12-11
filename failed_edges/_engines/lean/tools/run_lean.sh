#!/usr/bin/env bash
# usage: run_lean.sh <run-dir> <AlgoClass> <data-mode> <core> [key=value ...]
# Runs one LEAN backtest pinned to one core at nice 10; writes config.json, lean.log, trades.csv, STATISTICS.txt
# and LEAN's result json files into <run-dir>.
set -euo pipefail
dir=$1; algo=$2; mode=$3; core=$4; shift 4
mkdir -p "$dir"; dir=$(cd "$dir" && pwd)
export DOTNET_ROOT=$HOME/.dotnet PATH=$HOME/.dotnet:$PATH DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
export DOTNET_GCHeapHardLimit=0x60000000   # 1.5 GB per run
python3 ~/failed-edges/lean/tools/mkconfig.py "$dir/config.json" "$algo" "$mode" "$dir" "trades-out=$dir/trades.csv" "$@"
cd "$dir"
start=$(date +%s)
taskset -c "$core" nice -n 10 dotnet ~/lean-engine/Lean/Launcher/bin/Release/QuantConnect.Lean.Launcher.dll \
    --config "$dir/config.json" > "$dir/lean.log" 2>&1 || echo "LEAN exit $?" >> "$dir/lean.log"
# full LEAN statistics block: from the summary json (written even when the final result message runs out of heap),
# else from the STATISTICS:: log lines
python3 - "$dir" <<'PY' > "$dir/STATISTICS.txt" || grep "STATISTICS::" "$dir/lean.log" | sed 's/^.*STATISTICS:: //' > "$dir/STATISTICS.txt"
import glob, json, sys
f = glob.glob(sys.argv[1] + "/*-summary.json")[0]
j = json.load(open(f))
for k, v in j["statistics"].items():
    print(k, v)
for k, v in (j.get("runtimeStatistics") or {}).items():
    print("runtime:", k, v.replace(" ", ""))
PY
echo "runtime_s $(( $(date +%s) - start ))" >> "$dir/STATISTICS.txt"
rm -f "$dir/log.txt"
# keep LEAN's summary json; drop the 10 MB chart json; gzip the order-event log
for f in "$dir"/*.json; do
  case "$f" in *-summary.json|*/config.json|*data-monitor-report*) ;; *-order-events.json) gzip -f "$f" ;; *) rm -f "$f" ;; esac
done
rm -rf "$dir/storage"
