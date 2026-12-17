# Variants: vendor-F1-research grids

| family | grid | rows | source |
|---|---|---|---|
| vendor-F1-research (research.py) | entry {22:00, 22:55, 23:00} x range {today, prev, roll24} x zone {0.2,0.3,0.4} x dir {fade, follow} x max_spread {none, 1.5} x min_range {none, 40} x 10 symbols | 2,160 | existing (rerun copy, trade dump) |
| vf1_momo (research_momo.py) | entry {22:00, 23:00} x lookback {15,60,120} x min_move {0,3,6,10} x 10 symbols | 240 | existing (rerun copy, trade dump) |
| vf1_tick_grid (sim_ticks.py) | lookback x min_move x max_move x max_spread x tp x sl x exit_h x 8 symbols | 25,920 | existing (stored CSV, not rerun) |
| vf1_icm_grid (icm_research.py) | entry {23,1} x lookback {15,60} x min_move {0,3} x tp {3,5,7} x sl {30,60,250} x symbols | 288 | existing (stored CSV) |
| vf1_gold_grid_* (sim_gold.py) | Vendor-G1 / Vendor-G2 configs | 180 | existing (stored CSV; tick symlink dangling) |

New EXPLORATORY variants: cost multipliers on the research/momo trade dumps (see metrics/vendor-F1-research*/variants.csv once run).
