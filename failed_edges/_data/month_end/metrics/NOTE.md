# month_end (month-end USD hedge flow, algo-scan run #58): no grid, no 3D model

No grid. The pre-registered test was shelved at its power gate (GATE FAIL, `~/Development/algo-scan/month_end_2026-11-09/RESULT.md`):
the real signal-vs-return pairing was never computed, so no trade- or period-level returns of the rule exist.
Computing them now would be the real test run outside its pre-registration, so it is NOT done here.
A cost x holding x mean-R surface would need those returns, so none is drawn. Source numbers (copied from `power.out`
via RESULT.md): USD basket 10:00-16:00 London sd 36.01 bp/event, median round-trip cost 0.944 bp, MDE 7.08 bp = 7.5x cost,
pass rate at a planted 1x-cost edge 0.141 (gate 0.50).
