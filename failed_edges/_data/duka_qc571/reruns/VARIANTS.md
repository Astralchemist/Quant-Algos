# Variants: QC #571

| id | what changed | source |
|---|---|---|
| qc571_{AUDCAD,EURAUD,GBPCAD,USDCAD,XAUUSD_h1,XAUUSD_ic} | stored per-instrument trade lists | existing (sim_571.py) |
| adapter (11 rows) | kit_explore_571.py adapters (same-day close, no add, long only, trend strength, burst confirm, pause, no Friday, vendor trail, ...) | existing (rerun) |
| grid follow/fade x SL {1.5,2,2.5,3,4} ATR x TP {3,5,7,9.5,12,15} ATR | stop x target, both directions | new |
| cost x {0,0.5,1,1.5,2,3} x TP | all costs scaled | new |
| session {7-13, 3-6, 8-11, 12-16} NY | entry window | new |

117 variant rows = n_trials for DSR. PBO over the same set (monthly, S=10).
