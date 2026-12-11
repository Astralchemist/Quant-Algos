# continuation: variant catalogue

Dimensions (* = pre-registered / source value): class {FX*, GOLD, CRYPTO} x period {D*, W*} x target {time*, 1, 1.5, 2*, 3 R} x hold multiplier {0.5, 1*, 2} x stop beyond level {0.25, 0.5*, 1.0 ATR} x break-even {off*, +1R} x direction {orig*, reverse}; base cells x cost multiplier {0..3}; FX base cells x pair.

- `metrics/continuation/variants.csv`: 1228 variants (24 existing, 1204 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| FX_D_time_stop0.5_be0_tr0_orig | existing |
| FX_D_time_stop0.5_be0_tr0_twin | existing |
| GOLD_D_time_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| GOLD_D_time_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| CRYPTO_D_time_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| CRYPTO_D_time_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| FX_D_2R_stop0.5_be0_tr0_orig | existing |
| FX_D_2R_stop0.5_be0_tr0_twin | existing |
| GOLD_D_2R_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| GOLD_D_2R_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| CRYPTO_D_2R_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| CRYPTO_D_2R_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| FX_W_time_stop0.5_be0_tr0_orig | existing |
| FX_W_time_stop0.5_be0_tr0_twin | existing |
| GOLD_W_time_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| GOLD_W_time_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| CRYPTO_W_time_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| CRYPTO_W_time_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| FX_W_2R_stop0.5_be0_tr0_orig | existing |
| FX_W_2R_stop0.5_be0_tr0_twin | existing |
| GOLD_W_2R_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| GOLD_W_2R_stop0.5_be0_tr0_twin | existing (reported, not judged) |
| CRYPTO_W_2R_stop0.5_be0_tr0_orig | existing (reported, not judged) |
| CRYPTO_W_2R_stop0.5_be0_tr0_twin | existing (reported, not judged) |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 1228.
