#!/bin/bash
export SURR=1 PYTHONDONTWRITEBYTECODE=1
H=~/failed-edges/tools/heavy.py; PY=~/failed-edges/.venv/bin/python; R=~/failed-edges/reruns
cd $R/mega_common
$H -n 1 --log $R/mega_edge_map/edge_dump.log -- $PY edge_dump.py
$H -n 1 --log $R/mega_grid_search_r1/search_r1.log -- $PY search_r1.py
cd $R/protocol_pockets_portfolio
$H -n 1 --log heavy.log -- bash -c "python3 portfolio.py > portfolio_rerun.out 2>&1"
$H -n 1 --log heavy.log -- bash -c "python3 pockets.py > pockets_rerun.out 2>&1"
cd $R/mega_combo
$H -n 1 --log heavy.log -- bash -c "python3 mega_combo.py > mega_combo_rerun.out 2>&1"
$H -n 1 --log heavy.log -- bash -c "python3 exits_regime.py > exits_regime_rerun.out 2>&1"
cd $R/mega_grid
$H -n 1 --log heavy.log -- bash -c "python3 grid_costs.py > grid_costs_rerun.out 2>&1"
cd $R/mega_common
for w in portfolio pockets combo exits gridcosts; do
  $H -n 1 --log $R/mega_common/misc_$w.log -- $PY misc_analysis.py $w
done
echo CHAIN3_DONE $(date -u)
