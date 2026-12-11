# trend_xasset: variant catalogue

Dimensions (* = pre-registered / source value): lookback set {21-63-252*, 21, 63, 126, 252, 63-252, 10-21-63, 21-63-126-252} x vol window {20, 60*, 120} x rebalance {W*, D, M} x sizing {10% vol target*, fixed 1x notional} x universe {all*, FX, GOLD, CRYPTO} x direction {trend*, flip} x cost multiplier {0, 0.5, 1*, 1.5, 2, 3} (spread and the 0.05% crypto fee PRIOR scale; funding is a cash flow and does not).

- `metrics/trend_xasset/variants.csv`: 6912 variants (10 existing, 6902 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| lb21-63-252_vw60_W_voltarget_all_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_all_trend_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_all_flip_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_all_flip_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_FX_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_FX_trend_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_GOLD_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_GOLD_trend_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_CRYPTO_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_CRYPTO_trend_c1.0 | existing |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 6912.
