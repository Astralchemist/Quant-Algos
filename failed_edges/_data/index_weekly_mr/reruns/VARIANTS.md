# index_weekly_mr: variation catalogue

Source: `metrics/index_weekly_mr/variants.csv` (307 rows; one row per variant with the battery key columns).
existing = reproduces a variant that exists in the source runs; new = added here, EXPLORATORY (seen data).

| Group (what changed) | source | n variants | example variant ids |
|---|---|---:|---|
| index_mr.py grid | existing | 180 | src_10_1.5_2.0_10, src_10_1.5_2.0_20, src_10_1.5_2.0_30 ... |
| wider lookback x entry-z grid at selected stop/hold | new | 42 | gridLZ_5_1.0, gridLZ_5_1.5, gridLZ_5_2.0 ... |
| cost multiplier x entry-z | new | 36 | gridCZ_0_1.0, gridCZ_0_1.5, gridCZ_0_2.0 ... |
| follow (trend) direction | new | 42 | follow_5_1.0, follow_5_1.5, follow_5_2.0 ... |
| exit z -0.5 | new | 1 | exitz_-0.5 |
| exit z 0.0 | new | 1 | exitz_0.0 |
| exit z 0.5 | new | 1 | exitz_0.5 |
| exit z 1.0 | new | 1 | exitz_1.0 |
| single index NAS100 | new | 1 | index_NAS100 |
| single index US30 | new | 1 | index_US30 |
| single index SPX | new | 1 | index_SPX |

Totals: existing 180, new 127, all 307.
Parameter columns in variants.csv: p_L, p_zth, p_stop, p_hold, p_cost, p_direction, p_exit_z, p_index.

## Full list

| variant_id | what changed | source |
|---|---|---|
| src_10_1.5_2.0_10 | index_mr.py grid | existing |
| src_10_1.5_2.0_20 | index_mr.py grid | existing |
| src_10_1.5_2.0_30 | index_mr.py grid | existing |
| src_10_1.5_2.5_10 | index_mr.py grid | existing |
| src_10_1.5_2.5_20 | index_mr.py grid | existing |
| src_10_1.5_2.5_30 | index_mr.py grid | existing |
| src_10_1.5_3.5_10 | index_mr.py grid | existing |
| src_10_1.5_3.5_20 | index_mr.py grid | existing |
| src_10_1.5_3.5_30 | index_mr.py grid | existing |
| src_10_2.0_2.0_10 | index_mr.py grid | existing |
| src_10_2.0_2.0_20 | index_mr.py grid | existing |
| src_10_2.0_2.0_30 | index_mr.py grid | existing |
| src_10_2.0_2.5_10 | index_mr.py grid | existing |
| src_10_2.0_2.5_20 | index_mr.py grid | existing |
| src_10_2.0_2.5_30 | index_mr.py grid | existing |
| src_10_2.0_3.5_10 | index_mr.py grid | existing |
| src_10_2.0_3.5_20 | index_mr.py grid | existing |
| src_10_2.0_3.5_30 | index_mr.py grid | existing |
| src_10_2.5_2.0_10 | index_mr.py grid | existing |
| src_10_2.5_2.0_20 | index_mr.py grid | existing |
| src_10_2.5_2.0_30 | index_mr.py grid | existing |
| src_10_2.5_2.5_10 | index_mr.py grid | existing |
| src_10_2.5_2.5_20 | index_mr.py grid | existing |
| src_10_2.5_2.5_30 | index_mr.py grid | existing |
| src_10_2.5_3.5_10 | index_mr.py grid | existing |
| src_10_2.5_3.5_20 | index_mr.py grid | existing |
| src_10_2.5_3.5_30 | index_mr.py grid | existing |
| src_10_3.0_2.0_10 | index_mr.py grid | existing |
| src_10_3.0_2.0_20 | index_mr.py grid | existing |
| src_10_3.0_2.0_30 | index_mr.py grid | existing |
| src_10_3.0_2.5_10 | index_mr.py grid | existing |
| src_10_3.0_2.5_20 | index_mr.py grid | existing |
| src_10_3.0_2.5_30 | index_mr.py grid | existing |
| src_10_3.0_3.5_10 | index_mr.py grid | existing |
| src_10_3.0_3.5_20 | index_mr.py grid | existing |
| src_10_3.0_3.5_30 | index_mr.py grid | existing |
| src_15_1.5_2.0_10 | index_mr.py grid | existing |
| src_15_1.5_2.0_20 | index_mr.py grid | existing |
| src_15_1.5_2.0_30 | index_mr.py grid | existing |
| src_15_1.5_2.5_10 | index_mr.py grid | existing |
| src_15_1.5_2.5_20 | index_mr.py grid | existing |
| src_15_1.5_2.5_30 | index_mr.py grid | existing |
| src_15_1.5_3.5_10 | index_mr.py grid | existing |
| src_15_1.5_3.5_20 | index_mr.py grid | existing |
| src_15_1.5_3.5_30 | index_mr.py grid | existing |
| src_15_2.0_2.0_10 | index_mr.py grid | existing |
| src_15_2.0_2.0_20 | index_mr.py grid | existing |
| src_15_2.0_2.0_30 | index_mr.py grid | existing |
| src_15_2.0_2.5_10 | index_mr.py grid | existing |
| src_15_2.0_2.5_20 | index_mr.py grid | existing |
| src_15_2.0_2.5_30 | index_mr.py grid | existing |
| src_15_2.0_3.5_10 | index_mr.py grid | existing |
| src_15_2.0_3.5_20 | index_mr.py grid | existing |
| src_15_2.0_3.5_30 | index_mr.py grid | existing |
| src_15_2.5_2.0_10 | index_mr.py grid | existing |
| src_15_2.5_2.0_20 | index_mr.py grid | existing |
| src_15_2.5_2.0_30 | index_mr.py grid | existing |
| src_15_2.5_2.5_10 | index_mr.py grid | existing |
| src_15_2.5_2.5_20 | index_mr.py grid | existing |
| src_15_2.5_2.5_30 | index_mr.py grid | existing |
| src_15_2.5_3.5_10 | index_mr.py grid | existing |
| src_15_2.5_3.5_20 | index_mr.py grid | existing |
| src_15_2.5_3.5_30 | index_mr.py grid | existing |
| src_15_3.0_2.0_10 | index_mr.py grid | existing |
| src_15_3.0_2.0_20 | index_mr.py grid | existing |
| src_15_3.0_2.0_30 | index_mr.py grid | existing |
| src_15_3.0_2.5_10 | index_mr.py grid | existing |
| src_15_3.0_2.5_20 | index_mr.py grid | existing |
| src_15_3.0_2.5_30 | index_mr.py grid | existing |
| src_15_3.0_3.5_10 | index_mr.py grid | existing |
| src_15_3.0_3.5_20 | index_mr.py grid | existing |
| src_15_3.0_3.5_30 | index_mr.py grid | existing |
| src_20_1.5_2.0_10 | index_mr.py grid | existing |
| src_20_1.5_2.0_20 | index_mr.py grid | existing |
| src_20_1.5_2.0_30 | index_mr.py grid | existing |
| src_20_1.5_2.5_10 | index_mr.py grid | existing |
| src_20_1.5_2.5_20 | index_mr.py grid | existing |
| src_20_1.5_2.5_30 | index_mr.py grid | existing |
| src_20_1.5_3.5_10 | index_mr.py grid | existing |
| src_20_1.5_3.5_20 | index_mr.py grid | existing |
| src_20_1.5_3.5_30 | index_mr.py grid | existing |
| src_20_2.0_2.0_10 | index_mr.py grid | existing |
| src_20_2.0_2.0_20 | index_mr.py grid | existing |
| src_20_2.0_2.0_30 | index_mr.py grid | existing |
| src_20_2.0_2.5_10 | index_mr.py grid | existing |
| src_20_2.0_2.5_20 | index_mr.py grid | existing |
| src_20_2.0_2.5_30 | index_mr.py grid | existing |
| src_20_2.0_3.5_10 | index_mr.py grid | existing |
| src_20_2.0_3.5_20 | index_mr.py grid | existing |
| src_20_2.0_3.5_30 | index_mr.py grid | existing |
| src_20_2.5_2.0_10 | index_mr.py grid | existing |
| src_20_2.5_2.0_20 | index_mr.py grid | existing |
| src_20_2.5_2.0_30 | index_mr.py grid | existing |
| src_20_2.5_2.5_10 | index_mr.py grid | existing |
| src_20_2.5_2.5_20 | index_mr.py grid | existing |
| src_20_2.5_2.5_30 | index_mr.py grid | existing |
| src_20_2.5_3.5_10 | index_mr.py grid | existing |
| src_20_2.5_3.5_20 | index_mr.py grid | existing |
| src_20_2.5_3.5_30 | index_mr.py grid | existing |
| src_20_3.0_2.0_10 | index_mr.py grid | existing |
| src_20_3.0_2.0_20 | index_mr.py grid | existing |
| src_20_3.0_2.0_30 | index_mr.py grid | existing |
| src_20_3.0_2.5_10 | index_mr.py grid | existing |
| src_20_3.0_2.5_20 | index_mr.py grid | existing |
| src_20_3.0_2.5_30 | index_mr.py grid | existing |
| src_20_3.0_3.5_10 | index_mr.py grid | existing |
| src_20_3.0_3.5_20 | index_mr.py grid | existing |
| src_20_3.0_3.5_30 | index_mr.py grid | existing |
| src_30_1.5_2.0_10 | index_mr.py grid | existing |
| src_30_1.5_2.0_20 | index_mr.py grid | existing |
| src_30_1.5_2.0_30 | index_mr.py grid | existing |
| src_30_1.5_2.5_10 | index_mr.py grid | existing |
| src_30_1.5_2.5_20 | index_mr.py grid | existing |
| src_30_1.5_2.5_30 | index_mr.py grid | existing |
| src_30_1.5_3.5_10 | index_mr.py grid | existing |
| src_30_1.5_3.5_20 | index_mr.py grid | existing |
| src_30_1.5_3.5_30 | index_mr.py grid | existing |
| src_30_2.0_2.0_10 | index_mr.py grid | existing |
| src_30_2.0_2.0_20 | index_mr.py grid | existing |
| src_30_2.0_2.0_30 | index_mr.py grid | existing |
| src_30_2.0_2.5_10 | index_mr.py grid | existing |
| src_30_2.0_2.5_20 | index_mr.py grid | existing |
| src_30_2.0_2.5_30 | index_mr.py grid | existing |
| src_30_2.0_3.5_10 | index_mr.py grid | existing |
| src_30_2.0_3.5_20 | index_mr.py grid | existing |
| src_30_2.0_3.5_30 | index_mr.py grid | existing |
| src_30_2.5_2.0_10 | index_mr.py grid | existing |
| src_30_2.5_2.0_20 | index_mr.py grid | existing |
| src_30_2.5_2.0_30 | index_mr.py grid | existing |
| src_30_2.5_2.5_10 | index_mr.py grid | existing |
| src_30_2.5_2.5_20 | index_mr.py grid | existing |
| src_30_2.5_2.5_30 | index_mr.py grid | existing |
| src_30_2.5_3.5_10 | index_mr.py grid | existing |
| src_30_2.5_3.5_20 | index_mr.py grid | existing |
| src_30_2.5_3.5_30 | index_mr.py grid | existing |
| src_30_3.0_2.0_10 | index_mr.py grid | existing |
| src_30_3.0_2.0_20 | index_mr.py grid | existing |
| src_30_3.0_2.0_30 | index_mr.py grid | existing |
| src_30_3.0_2.5_10 | index_mr.py grid | existing |
| src_30_3.0_2.5_20 | index_mr.py grid | existing |
| src_30_3.0_2.5_30 | index_mr.py grid | existing |
| src_30_3.0_3.5_10 | index_mr.py grid | existing |
| src_30_3.0_3.5_20 | index_mr.py grid | existing |
| src_30_3.0_3.5_30 | index_mr.py grid | existing |
| src_40_1.5_2.0_10 | index_mr.py grid | existing |
| src_40_1.5_2.0_20 | index_mr.py grid | existing |
| src_40_1.5_2.0_30 | index_mr.py grid | existing |
| src_40_1.5_2.5_10 | index_mr.py grid | existing |
| src_40_1.5_2.5_20 | index_mr.py grid | existing |
| src_40_1.5_2.5_30 | index_mr.py grid | existing |
| src_40_1.5_3.5_10 | index_mr.py grid | existing |
| src_40_1.5_3.5_20 | index_mr.py grid | existing |
| src_40_1.5_3.5_30 | index_mr.py grid | existing |
| src_40_2.0_2.0_10 | index_mr.py grid | existing |
| src_40_2.0_2.0_20 | index_mr.py grid | existing |
| src_40_2.0_2.0_30 | index_mr.py grid | existing |
| src_40_2.0_2.5_10 | index_mr.py grid | existing |
| src_40_2.0_2.5_20 | index_mr.py grid | existing |
| src_40_2.0_2.5_30 | index_mr.py grid | existing |
| src_40_2.0_3.5_10 | index_mr.py grid | existing |
| src_40_2.0_3.5_20 | index_mr.py grid | existing |
| src_40_2.0_3.5_30 | index_mr.py grid | existing |
| src_40_2.5_2.0_10 | index_mr.py grid | existing |
| src_40_2.5_2.0_20 | index_mr.py grid | existing |
| src_40_2.5_2.0_30 | index_mr.py grid | existing |
| src_40_2.5_2.5_10 | index_mr.py grid | existing |
| src_40_2.5_2.5_20 | index_mr.py grid | existing |
| src_40_2.5_2.5_30 | index_mr.py grid | existing |
| src_40_2.5_3.5_10 | index_mr.py grid | existing |
| src_40_2.5_3.5_20 | index_mr.py grid | existing |
| src_40_2.5_3.5_30 | index_mr.py grid | existing |
| src_40_3.0_2.0_10 | index_mr.py grid | existing |
| src_40_3.0_2.0_20 | index_mr.py grid | existing |
| src_40_3.0_2.0_30 | index_mr.py grid | existing |
| src_40_3.0_2.5_10 | index_mr.py grid | existing |
| src_40_3.0_2.5_20 | index_mr.py grid | existing |
| src_40_3.0_2.5_30 | index_mr.py grid | existing |
| src_40_3.0_3.5_10 | index_mr.py grid | existing |
| src_40_3.0_3.5_20 | index_mr.py grid | existing |
| src_40_3.0_3.5_30 | index_mr.py grid | existing |
| gridLZ_5_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_5_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_5_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_5_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_5_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_5_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_10_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_15_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_20_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_30_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_40_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_1.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_1.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_2.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_2.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_3.0 | wider lookback x entry-z grid at selected stop/hold | new |
| gridLZ_60_3.5 | wider lookback x entry-z grid at selected stop/hold | new |
| gridCZ_0_1.0 | cost multiplier x entry-z | new |
| gridCZ_0_1.5 | cost multiplier x entry-z | new |
| gridCZ_0_2.0 | cost multiplier x entry-z | new |
| gridCZ_0_2.5 | cost multiplier x entry-z | new |
| gridCZ_0_3.0 | cost multiplier x entry-z | new |
| gridCZ_0_3.5 | cost multiplier x entry-z | new |
| gridCZ_0.5_1.0 | cost multiplier x entry-z | new |
| gridCZ_0.5_1.5 | cost multiplier x entry-z | new |
| gridCZ_0.5_2.0 | cost multiplier x entry-z | new |
| gridCZ_0.5_2.5 | cost multiplier x entry-z | new |
| gridCZ_0.5_3.0 | cost multiplier x entry-z | new |
| gridCZ_0.5_3.5 | cost multiplier x entry-z | new |
| gridCZ_1_1.0 | cost multiplier x entry-z | new |
| gridCZ_1_1.5 | cost multiplier x entry-z | new |
| gridCZ_1_2.0 | cost multiplier x entry-z | new |
| gridCZ_1_2.5 | cost multiplier x entry-z | new |
| gridCZ_1_3.0 | cost multiplier x entry-z | new |
| gridCZ_1_3.5 | cost multiplier x entry-z | new |
| gridCZ_1.5_1.0 | cost multiplier x entry-z | new |
| gridCZ_1.5_1.5 | cost multiplier x entry-z | new |
| gridCZ_1.5_2.0 | cost multiplier x entry-z | new |
| gridCZ_1.5_2.5 | cost multiplier x entry-z | new |
| gridCZ_1.5_3.0 | cost multiplier x entry-z | new |
| gridCZ_1.5_3.5 | cost multiplier x entry-z | new |
| gridCZ_2_1.0 | cost multiplier x entry-z | new |
| gridCZ_2_1.5 | cost multiplier x entry-z | new |
| gridCZ_2_2.0 | cost multiplier x entry-z | new |
| gridCZ_2_2.5 | cost multiplier x entry-z | new |
| gridCZ_2_3.0 | cost multiplier x entry-z | new |
| gridCZ_2_3.5 | cost multiplier x entry-z | new |
| gridCZ_3_1.0 | cost multiplier x entry-z | new |
| gridCZ_3_1.5 | cost multiplier x entry-z | new |
| gridCZ_3_2.0 | cost multiplier x entry-z | new |
| gridCZ_3_2.5 | cost multiplier x entry-z | new |
| gridCZ_3_3.0 | cost multiplier x entry-z | new |
| gridCZ_3_3.5 | cost multiplier x entry-z | new |
| follow_5_1.0 | follow (trend) direction | new |
| follow_5_1.5 | follow (trend) direction | new |
| follow_5_2.0 | follow (trend) direction | new |
| follow_5_2.5 | follow (trend) direction | new |
| follow_5_3.0 | follow (trend) direction | new |
| follow_5_3.5 | follow (trend) direction | new |
| follow_10_1.0 | follow (trend) direction | new |
| follow_10_1.5 | follow (trend) direction | new |
| follow_10_2.0 | follow (trend) direction | new |
| follow_10_2.5 | follow (trend) direction | new |
| follow_10_3.0 | follow (trend) direction | new |
| follow_10_3.5 | follow (trend) direction | new |
| follow_15_1.0 | follow (trend) direction | new |
| follow_15_1.5 | follow (trend) direction | new |
| follow_15_2.0 | follow (trend) direction | new |
| follow_15_2.5 | follow (trend) direction | new |
| follow_15_3.0 | follow (trend) direction | new |
| follow_15_3.5 | follow (trend) direction | new |
| follow_20_1.0 | follow (trend) direction | new |
| follow_20_1.5 | follow (trend) direction | new |
| follow_20_2.0 | follow (trend) direction | new |
| follow_20_2.5 | follow (trend) direction | new |
| follow_20_3.0 | follow (trend) direction | new |
| follow_20_3.5 | follow (trend) direction | new |
| follow_30_1.0 | follow (trend) direction | new |
| follow_30_1.5 | follow (trend) direction | new |
| follow_30_2.0 | follow (trend) direction | new |
| follow_30_2.5 | follow (trend) direction | new |
| follow_30_3.0 | follow (trend) direction | new |
| follow_30_3.5 | follow (trend) direction | new |
| follow_40_1.0 | follow (trend) direction | new |
| follow_40_1.5 | follow (trend) direction | new |
| follow_40_2.0 | follow (trend) direction | new |
| follow_40_2.5 | follow (trend) direction | new |
| follow_40_3.0 | follow (trend) direction | new |
| follow_40_3.5 | follow (trend) direction | new |
| follow_60_1.0 | follow (trend) direction | new |
| follow_60_1.5 | follow (trend) direction | new |
| follow_60_2.0 | follow (trend) direction | new |
| follow_60_2.5 | follow (trend) direction | new |
| follow_60_3.0 | follow (trend) direction | new |
| follow_60_3.5 | follow (trend) direction | new |
| exitz_-0.5 | exit z -0.5 | new |
| exitz_0.0 | exit z 0.0 | new |
| exitz_0.5 | exit z 0.5 | new |
| exitz_1.0 | exit z 1.0 | new |
| index_NAS100 | single index NAS100 | new |
| index_US30 | single index US30 | new |
| index_SPX | single index SPX | new |
