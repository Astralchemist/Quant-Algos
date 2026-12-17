# weekly_mr_holdout16: variation catalogue

Source: `metrics/weekly_mr_holdout16/variants.csv` (629 rows; one row per variant with the battery key columns).
existing = reproduces a variant that exists in the source runs; new = added here, EXPLORATORY (seen data).

| Group (what changed) | source | n variants | example variant ids |
|---|---|---:|---|
| pre-registered V1 base costs | existing | 1 | V1 |
| V1 stress (spread/comm x2, slip 0.5, swap costs x2) | existing | 1 | V1_stress |
| V1 with Dukascopy raw spread (descriptive in mp_eval.py) | existing | 1 | V1_dukaspread |
| V1, all costs x0 | new | 1 | V1_cost_x0 |
| V1, all costs x0.5 | new | 1 | V1_cost_x0.5 |
| V1, all costs x1 | new | 1 | V1_cost_x1 |
| V1, all costs x1.5 | new | 1 | V1_cost_x1.5 |
| V1, all costs x2 | new | 1 | V1_cost_x2 |
| V1, all costs x3 | new | 1 | V1_cost_x3 |
| V1 per pair (mp_eval per-pair table) | existing | 16 | V1_pair_EURUSD, V1_pair_GBPUSD, V1_pair_USDJPY ... |
| pre-registered V2 base costs | existing | 1 | V2 |
| V2 stress (spread/comm x2, slip 0.5, swap costs x2) | existing | 1 | V2_stress |
| V2 with Dukascopy raw spread (descriptive in mp_eval.py) | existing | 1 | V2_dukaspread |
| V2, all costs x0 | new | 1 | V2_cost_x0 |
| V2, all costs x0.5 | new | 1 | V2_cost_x0.5 |
| V2, all costs x1 | new | 1 | V2_cost_x1 |
| V2, all costs x1.5 | new | 1 | V2_cost_x1.5 |
| V2, all costs x2 | new | 1 | V2_cost_x2 |
| V2, all costs x3 | new | 1 | V2_cost_x3 |
| V2 per pair (mp_eval per-pair table) | existing | 16 | V2_pair_EURUSD, V2_pair_GBPUSD, V2_pair_USDJPY ... |
| 19 pairs pooled 2011-2025 (EXPLORATORY book in mp_eval.py) | existing | 1 | V1_19pairs_2011 |
| lookback x entry-z (V1) | new | 108 | gridLZ_24_1.5, gridLZ_24_1.75, gridLZ_24_2.0 ... |
| cost x entry-z (V1) | new | 54 | gridCZ_0_1.5, gridCZ_0.5_1.5, gridCZ_1_1.5 ... |
| follow direction (V1) | new | 1 | follow |
| ATR/price bucket | new | 4 | atrp_0_0.0008, atrp_0.0008_0.0012, atrp_0.0012_0.0016 ... |
| session filter | new | 3 | session_asia_0_8, session_london_8_16, session_ny_14_22 |
| limit/stop entry 0.5 ATR, 6 bars | new | 2 | entry_1_0.5, entry_2_0.5 |
| exit variant | new | 5 | exit_tp1R, exit_trail1.5, exit_be1 ... |
| vol-targeted size (V1) | new | 1 | voltarget |
| LHS sample of extended space | new | 400 | lhs_0, lhs_1, lhs_2 ... |

Totals: existing 39, new 590, all 629.
Parameter columns in variants.csv: p_gate, p_cost, p_pair, p_pairs, p_L, p_zth, p_direction, p_atrp_lo, p_atrp_hi, p_session, p_entry_mode, p_exit, p_sizing, p_exit_z, p_sl, p_hold, p_tp_r, p_trail_r, p_atr.

