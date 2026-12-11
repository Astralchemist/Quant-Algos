# intraday_confluence: variant catalogue

Dimensions (* = pre-registered / source value): cell C1-C4* x target {1, 1.5, 2*, 3 R, end-of-day} x break-even {off*, +1R} x stop buffer {0.1, 0.25*, 0.5, 1.0 daily ATR} x retest tolerance {0.05, 0.1*, 0.25} (C1, C3 only) x direction {orig*, reverse}; groups JUDGED*/GOLD/CRYPTO/CRYPTO_fee10/FX and both twins (existing); base x cost {0..3}, x entry-hour block, x instrument.

- `metrics/intraday_confluence/variants.csv`: 748 variants (28 existing, 720 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| C1_JUDGED_t2_be0_stop0.25_tol0.1 | existing |
| C1_JUDGED_dirtwin_t2_be0_stop0.25_tol0.1 | existing |
| C1_JUDGED_leveltwin_t2_be0_stop0.25_tol0.1 | existing |
| C1_FX_t2_be0_stop0.25_tol0.1 | existing |
| C1_GOLD_t2_be0_stop0.25_tol0.1 | existing |
| C1_CRYPTO_t2_be0_stop0.25_tol0.1 | existing |
| C1_CRYPTO_fee10_t2_be0_stop0.25_tol0.1 | existing |
| C2_JUDGED_t2_be0_stop0.25_tol0.1 | existing |
| C2_JUDGED_dirtwin_t2_be0_stop0.25_tol0.1 | existing |
| C2_JUDGED_leveltwin_t2_be0_stop0.25_tol0.1 | existing |
| C2_FX_t2_be0_stop0.25_tol0.1 | existing |
| C2_GOLD_t2_be0_stop0.25_tol0.1 | existing |
| C2_CRYPTO_t2_be0_stop0.25_tol0.1 | existing |
| C2_CRYPTO_fee10_t2_be0_stop0.25_tol0.1 | existing |
| C3_JUDGED_t2_be0_stop0.25_tol0.1 | existing |
| C3_JUDGED_dirtwin_t2_be0_stop0.25_tol0.1 | existing |
| C3_JUDGED_leveltwin_t2_be0_stop0.25_tol0.1 | existing |
| C3_FX_t2_be0_stop0.25_tol0.1 | existing |
| C3_GOLD_t2_be0_stop0.25_tol0.1 | existing |
| C3_CRYPTO_t2_be0_stop0.25_tol0.1 | existing |
| C3_CRYPTO_fee10_t2_be0_stop0.25_tol0.1 | existing |
| C4_JUDGED_t2_be0_stop0.25_tol0.1 | existing |
| C4_JUDGED_dirtwin_t2_be0_stop0.25_tol0.1 | existing |
| C4_JUDGED_leveltwin_t2_be0_stop0.25_tol0.1 | existing |
| C4_FX_t2_be0_stop0.25_tol0.1 | existing |
| C4_GOLD_t2_be0_stop0.25_tol0.1 | existing |
| C4_CRYPTO_t2_be0_stop0.25_tol0.1 | existing |
| C4_CRYPTO_fee10_t2_be0_stop0.25_tol0.1 | existing |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 748.
