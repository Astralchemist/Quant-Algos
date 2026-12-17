# ict: variant catalogue

Dimensions (* = pre-registered / source value): cell {FVG, FVG_KZ, IFVG, IFVG_KZ, SWEEP, SWEEP_FVG}* x target {1, 1.5, 2*, 3 R, none} x max hold {12, 24, 48*, 96 H1 bars} x break-even at +1R {off*, on} x trailing 1R {off*, on} x direction {orig*, reverse}; base config x cost multiplier {0..3}, x session (4 server-hour blocks), x ATR/price tercile, x pair; M5 track-2 cells (existing, exploratory in the source).

- `metrics/ict/variants.csv`: 1164 variants (24 existing, 1140 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| H1_FVG_t2_h48_be0_tr0_orig | existing |
| H1_FVG_t2_h48_be0_tr0_twin | existing |
| H1_FVG_KZ_t2_h48_be0_tr0_orig | existing |
| H1_FVG_KZ_t2_h48_be0_tr0_twin | existing |
| H1_IFVG_t2_h48_be0_tr0_orig | existing |
| H1_IFVG_t2_h48_be0_tr0_twin | existing |
| H1_IFVG_KZ_t2_h48_be0_tr0_orig | existing |
| H1_IFVG_KZ_t2_h48_be0_tr0_twin | existing |
| H1_SWEEP_t2_h48_be0_tr0_orig | existing |
| H1_SWEEP_t2_h48_be0_tr0_twin | existing |
| H1_SWEEP_FVG_t2_h48_be0_tr0_orig | existing |
| H1_SWEEP_FVG_t2_h48_be0_tr0_twin | existing |
| M5_FVG_orig | existing (track 2, exploratory in source) |
| M5_FVG_twin | existing (track 2, exploratory in source) |
| M5_FVG_KZ_orig | existing (track 2, exploratory in source) |
| M5_FVG_KZ_twin | existing (track 2, exploratory in source) |
| M5_IFVG_orig | existing (track 2, exploratory in source) |
| M5_IFVG_twin | existing (track 2, exploratory in source) |
| M5_IFVG_KZ_orig | existing (track 2, exploratory in source) |
| M5_IFVG_KZ_twin | existing (track 2, exploratory in source) |
| M5_SWEEP_orig | existing (track 2, exploratory in source) |
| M5_SWEEP_twin | existing (track 2, exploratory in source) |
| M5_SWEEP_FVG_orig | existing (track 2, exploratory in source) |
| M5_SWEEP_FVG_twin | existing (track 2, exploratory in source) |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 1164.
