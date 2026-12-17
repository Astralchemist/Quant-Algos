# mega_grid: variant catalogue

## Existing (source grid)

families.py grid: RSI {30/70,25/75,20/80} x step {0.5,1,1.5} x legs {3,5,8} x TPB {0.3,0.5,1} x stop {3,5,8} x gate x hold {72,240} = 1,458 configs + twins; 3 cost modes; grid_costs.py adds a 'realistic' cost level (zero/real/worst)

Rows: `metrics/mega_grid/variants.csv` (one row per REAL config, source=existing, with twin delta and gross/data-cost mean R). Null twins are not trials.

## New (EXPLORATORY, seen data)

Total new variants run: **10121** (each LHS/OFAT/per-pair row also ran its random-direction twin). File: `reruns/mega_grid/new_variants.csv` (monthly series in `new_variants_MO.npz`, gitignored).

| Group | Count | What changed |
|---|---|---|
| C* | 42 | cost multiplier {0,0.5,1,1.5,2,3} x main parameter, others at the selected config |
| L* | 10000 | Latin-hypercube sample of the extended space (with random-direction twin each) |
| O* | 59 | one-factor-at-a-time around the selected config (finer/wider grids, direction flip, entry limit/stop, z-exit off, session, ATR regime) |
| P* | 19 | per-pair split of the selected config |
| W* | 1 | vol-targeted sizing of the selected config |

LHS space (mega_zscore*): L in {12,...,1000} (13 values), ez U[0.75,4], xz U[0,1.5], sl U[1,8] ATR, hold U{6..500} h, BE off/U[0.3,1.5]R, TP off/U[0.5,4]R, gate {0,1,2}, dir {fade,follow}, entry {next open, limit 0-0.5 ATR, stop 0-0.5 ATR}, session {all, 4 x 6h}, ATR/price quintile {all, 1..5}; sweep2 adds partial TP off/U[0.25,2.05]R and trail off/U[0.25,2.05]R. Grid LHS: RSI lo U[10,40], step U[0.2,3], legs 1-12, TPB U[0.05,2], stop U[1.5,20], gate, hold 12-600 h, fade/follow alternating. Full space is continuous (infinite); the LHS is the stated sample.

| variant_id | what |
|---|---|
| C000 | cost x0.0, step=0.25 |
| C001 | cost x0.0, step=0.5 |
| C002 | cost x0.0, step=0.75 |
| C003 | cost x0.0, step=1.0 |
| C004 | cost x0.0, step=1.5 |
| C005 | cost x0.0, step=2.0 |
| C006 | cost x0.0, step=3.0 |
| C100 | cost x0.5, step=0.25 |
| C101 | cost x0.5, step=0.5 |
| C102 | cost x0.5, step=0.75 |
| C103 | cost x0.5, step=1.0 |
| C104 | cost x0.5, step=1.5 |
| C105 | cost x0.5, step=2.0 |
| C106 | cost x0.5, step=3.0 |
| C200 | cost x1.0, step=0.25 |
| C201 | cost x1.0, step=0.5 |
| C202 | cost x1.0, step=0.75 |
| C203 | cost x1.0, step=1.0 |
| C204 | cost x1.0, step=1.5 |
| C205 | cost x1.0, step=2.0 |
| C206 | cost x1.0, step=3.0 |
| C300 | cost x1.5, step=0.25 |
| C301 | cost x1.5, step=0.5 |
| C302 | cost x1.5, step=0.75 |
| C303 | cost x1.5, step=1.0 |
| C304 | cost x1.5, step=1.5 |
| C305 | cost x1.5, step=2.0 |
| C306 | cost x1.5, step=3.0 |
| C400 | cost x2.0, step=0.25 |
| C401 | cost x2.0, step=0.5 |
| C402 | cost x2.0, step=0.75 |
| C403 | cost x2.0, step=1.0 |
| C404 | cost x2.0, step=1.5 |
| C405 | cost x2.0, step=2.0 |
| C406 | cost x2.0, step=3.0 |
| C500 | cost x3.0, step=0.25 |
| C501 | cost x3.0, step=0.5 |
| C502 | cost x3.0, step=0.75 |
| C503 | cost x3.0, step=1.0 |
| C504 | cost x3.0, step=1.5 |
| C505 | cost x3.0, step=2.0 |
| C506 | cost x3.0, step=3.0 |
| O000 | rsi lo=10 |
| O001 | rsi lo=15 |
| O002 | rsi lo=20 |
| O003 | rsi lo=25 |
| O004 | rsi lo=30 |
| O005 | rsi lo=35 |
| O006 | rsi lo=40 |
| O007 | step=0.2 |
| O008 | step=0.35 |
| O009 | step=0.5 |
| O010 | step=0.75 |
| O011 | step=1.0 |
| O012 | step=1.25 |
| O013 | step=1.5 |
| O014 | step=2.0 |
| O015 | step=2.5 |
| O016 | step=3.0 |
| O017 | legs=1 |
| O018 | legs=2 |
| O019 | legs=3 |
| O020 | legs=4 |
| O021 | legs=5 |
| O022 | legs=6 |
| O023 | legs=8 |
| O024 | legs=10 |
| O025 | legs=12 |
| O026 | tpb=0.05 |
| O027 | tpb=0.1 |
| O028 | tpb=0.2 |
| O029 | tpb=0.3 |
| O030 | tpb=0.5 |
| O031 | tpb=0.75 |
| O032 | tpb=1.0 |
| O033 | tpb=1.5 |
| O034 | tpb=2.0 |
| O035 | stop=2.0 |
| O036 | stop=3.0 |
| O037 | stop=4.0 |
| O038 | stop=5.0 |
| O039 | stop=6.0 |
| O040 | stop=8.0 |
| O041 | stop=10.0 |
| O042 | stop=12.0 |
| O043 | stop=16.0 |
| O044 | stop=20.0 |
| O045 | hold=12 |
| O046 | hold=24 |
| O047 | hold=48 |
| O048 | hold=72 |
| O049 | hold=120 |
| O050 | hold=168 |
| O051 | hold=240 |
| O052 | hold=360 |
| O053 | hold=480 |
| O054 | hold=600 |
| O055 | gate=0 |
| O056 | gate=1 |
| O057 | gate=2 |
| O058 | direction flipped (follow the RSI extreme) |
| P00 | selected config on AUDCAD only |
| P01 | selected config on AUDJPY only |
| P02 | selected config on AUDNZD only |
| P03 | selected config on AUDUSD only |
| P04 | selected config on EURCAD only |
| P05 | selected config on EURCHF only |
| P06 | selected config on EURGBP only |
| P07 | selected config on EURJPY only |
| P08 | selected config on EURNZD only |
| P09 | selected config on EURUSD only |
| P10 | selected config on GBPAUD only |
| P11 | selected config on GBPCAD only |
| P12 | selected config on GBPCHF only |
| P13 | selected config on GBPJPY only |
| P14 | selected config on GBPUSD only |
| P15 | selected config on NZDCAD only |
| P16 | selected config on NZDUSD only |
| P17 | selected config on USDCHF only |
| P18 | selected config on USDJPY only |
| W00 | selected config, vol-targeted sizing (weight = trailing median ATR% / ATR% at entry, clip 0.25-2) |
