#!/bin/bash
# serialized after chain2 so fork A holds at most 1 slot (coordinator request)
cd ~/failed-edges/reruns/mega_common
while ! grep -q CHAIN2_DONE chain2.out; do sleep 60; done
export SURR=1 PYTHONDONTWRITEBYTECODE=1
~/failed-edges/tools/heavy.py -n 1 --log misc_pockets.log -- ~/failed-edges/.venv/bin/python misc_analysis.py pockets
~/failed-edges/.venv/bin/python make_docs.py
printf "\n## Disclosed incident\nSee INCIDENT.md: the two series dumps of the portfolio/pockets copies first landed in ~/Development/algo-scan/holdout_mp/ (relative path after os.chdir); moved out, paths fixed.\n" >> ../protocol_pockets_portfolio/RUN.md
echo CHAIN5_DONE $(date -u)
