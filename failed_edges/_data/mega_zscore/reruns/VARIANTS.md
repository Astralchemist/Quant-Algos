# mega_zscore: variant catalogue

## Existing (source grid)

sweep.py grid: L {24,48,96,168,336,504,720} x ez {1,1.5,2,2.5,3,3.5} x xz {0,0.5,1} x sl {2,3.5,5} x hold {24,72,168} x BE {0,0.5,1} x TP {0,1,2} x gate {none, ER<median, ATR<p80} x dir {fade, follow} = 61,236 configs, each with a random-direction twin; 3 cost modes (prior worst-case = mega_sweep/sweep_raw.npz, data = observed spread, gross = 0) from protocol_2026-11-08/{data,gross}

Rows: `metrics/mega_zscore/variants.csv` (one row per REAL config, source=existing, with twin delta and gross/data-cost mean R). Null twins are not trials.

## New (EXPLORATORY, seen data)

Total new variants run: **10161** (each LHS/OFAT/per-pair row also ran its random-direction twin). File: `reruns/mega_zscore/new_variants.csv` (monthly series in `new_variants_MO.npz`, gitignored).

| Group | Count | What changed |
|---|---|---|
| C* | 42 | cost multiplier {0,0.5,1,1.5,2,3} x main parameter, others at the selected config |
| L* | 10000 | Latin-hypercube sample of the extended space (with random-direction twin each) |
| O* | 99 | one-factor-at-a-time around the selected config (finer/wider grids, direction flip, entry limit/stop, z-exit off, session, ATR regime) |
| P* | 19 | per-pair split of the selected config |
| W* | 1 | vol-targeted sizing of the selected config |

LHS space (mega_zscore*): L in {12,...,1000} (13 values), ez U[0.75,4], xz U[0,1.5], sl U[1,8] ATR, hold U{6..500} h, BE off/U[0.3,1.5]R, TP off/U[0.5,4]R, gate {0,1,2}, dir {fade,follow}, entry {next open, limit 0-0.5 ATR, stop 0-0.5 ATR}, session {all, 4 x 6h}, ATR/price quintile {all, 1..5}; sweep2 adds partial TP off/U[0.25,2.05]R and trail off/U[0.25,2.05]R. Grid LHS: RSI lo U[10,40], step U[0.2,3], legs 1-12, TPB U[0.05,2], stop U[1.5,20], gate, hold 12-600 h, fade/follow alternating. Full space is continuous (infinite); the LHS is the stated sample.

| variant_id | what |
|---|---|
| C000 | cost x0.0, L=24 |
| C001 | cost x0.0, L=48 |
| C002 | cost x0.0, L=96 |
| C003 | cost x0.0, L=168 |
| C004 | cost x0.0, L=336 |
| C005 | cost x0.0, L=504 |
| C006 | cost x0.0, L=720 |
| C100 | cost x0.5, L=24 |
| C101 | cost x0.5, L=48 |
| C102 | cost x0.5, L=96 |
| C103 | cost x0.5, L=168 |
| C104 | cost x0.5, L=336 |
| C105 | cost x0.5, L=504 |
| C106 | cost x0.5, L=720 |
| C200 | cost x1.0, L=24 |
| C201 | cost x1.0, L=48 |
| C202 | cost x1.0, L=96 |
| C203 | cost x1.0, L=168 |
| C204 | cost x1.0, L=336 |
| C205 | cost x1.0, L=504 |
| C206 | cost x1.0, L=720 |
| C300 | cost x1.5, L=24 |
| C301 | cost x1.5, L=48 |
| C302 | cost x1.5, L=96 |
| C303 | cost x1.5, L=168 |
| C304 | cost x1.5, L=336 |
| C305 | cost x1.5, L=504 |
| C306 | cost x1.5, L=720 |
| C400 | cost x2.0, L=24 |
| C401 | cost x2.0, L=48 |
| C402 | cost x2.0, L=96 |
| C403 | cost x2.0, L=168 |
| C404 | cost x2.0, L=336 |
| C405 | cost x2.0, L=504 |
| C406 | cost x2.0, L=720 |
| C500 | cost x3.0, L=24 |
| C501 | cost x3.0, L=48 |
| C502 | cost x3.0, L=96 |
| C503 | cost x3.0, L=168 |
| C504 | cost x3.0, L=336 |
| C505 | cost x3.0, L=504 |
| C506 | cost x3.0, L=720 |
| O000 | L=12 |
| O001 | L=24 |
| O002 | L=36 |
| O003 | L=48 |
| O004 | L=72 |
| O005 | L=96 |
| O006 | L=120 |
| O007 | L=168 |
| O008 | L=240 |
| O009 | L=336 |
| O010 | L=504 |
| O011 | L=720 |
| O012 | L=1000 |
| O013 | ez=0.75 |
| O014 | ez=1.00 |
| O015 | ez=1.25 |
| O016 | ez=1.50 |
| O017 | ez=1.75 |
| O018 | ez=2.00 |
| O019 | ez=2.25 |
| O020 | ez=2.50 |
| O021 | ez=2.75 |
| O022 | ez=3.00 |
| O023 | ez=3.25 |
| O024 | ez=3.50 |
| O025 | ez=3.75 |
| O026 | ez=4.00 |
| O027 | xz=0.0 |
| O028 | xz=0.25 |
| O029 | xz=0.5 |
| O030 | xz=0.75 |
| O031 | xz=1.0 |
| O032 | xz=1.5 |
| O033 | sl=1.0 |
| O034 | sl=1.5 |
| O035 | sl=2.0 |
| O036 | sl=2.5 |
| O037 | sl=3.5 |
| O038 | sl=5.0 |
| O039 | sl=6.5 |
| O040 | sl=8.0 |
| O041 | hold=6 |
| O042 | hold=12 |
| O043 | hold=24 |
| O044 | hold=36 |
| O045 | hold=48 |
| O046 | hold=72 |
| O047 | hold=120 |
| O048 | hold=168 |
| O049 | hold=240 |
| O050 | hold=336 |
| O051 | hold=500 |
| O052 | be=0.0 |
| O053 | be=0.25 |
| O054 | be=0.5 |
| O055 | be=0.75 |
| O056 | be=1.0 |
| O057 | be=1.5 |
| O058 | tp=0.0 |
| O059 | tp=0.5 |
| O060 | tp=1.0 |
| O061 | tp=1.5 |
| O062 | tp=2.0 |
| O063 | tp=3.0 |
| O064 | tp=4.0 |
| O065 | partial TP at 0.0R |
| O066 | partial TP at 0.25R |
| O067 | partial TP at 0.5R |
| O068 | partial TP at 0.75R |
| O069 | partial TP at 1.0R |
| O070 | partial TP at 1.5R |
| O071 | partial TP at 2.0R |
| O072 | trail 0.0R |
| O073 | trail 0.25R |
| O074 | trail 0.5R |
| O075 | trail 0.75R |
| O076 | trail 1.0R |
| O077 | trail 1.5R |
| O078 | trail 2.0R |
| O079 | gate=0 |
| O080 | gate=1 |
| O081 | gate=2 |
| O082 | direction flipped |
| O083 | entry limit 0.1 ATR |
| O084 | entry limit 0.25 ATR |
| O085 | entry limit 0.5 ATR |
| O086 | entry stop 0.1 ATR |
| O087 | entry stop 0.25 ATR |
| O088 | entry stop 0.5 ATR |
| O089 | z-exit off (SL/TP/time only) |
| O090 | session bucket 0 (server hours 00-05) |
| O091 | session bucket 1 (server hours 06-11) |
| O092 | session bucket 2 (server hours 12-17) |
| O093 | session bucket 3 (server hours 18-23) |
| O094 | ATR/price regime quintile 0 |
| O095 | ATR/price regime quintile 1 |
| O096 | ATR/price regime quintile 2 |
| O097 | ATR/price regime quintile 3 |
| O098 | ATR/price regime quintile 4 |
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
