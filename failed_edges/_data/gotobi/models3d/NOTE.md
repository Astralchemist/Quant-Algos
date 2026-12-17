# gotobi (Tokyo-fix USDJPY, algo-scan runs #59-#61): no grid, no 3D model

No grid. Power-only study (GATE FAIL, `~/Development/algo-scan/gotobi_2026-11-09/RESULT.md`): real gotobi-day returns were
never read into any statistic, and the run #61 overlay used calendar counts only. There are no trade- or period-level returns,
and producing them would mean running the shelved real test, so it is NOT done here. Source numbers (from `power.out` via
RESULT.md): control-day 08:00-10:00 JST sd 17.06 bp, median cost 0.579 bp, MDE80 1.94 bp = 3.36x cost, pass rate at 2x cost 0.310
(gate 0.50); the gotobi set is Friday-heavy (586 of 1,362).
