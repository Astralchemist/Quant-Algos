# index_trend: variant catalogue

Dimensions (* = pre-registered / source value): lookback set (8, as trend_xasset) x vol window {20, 60*, 120} x rebalance {W*, D, M} x sizing {vol target*, fixed 1x} x universe {all*, INDEX, COMMODITY} x direction {trend*, flip} x cost multiplier {0..3}.

- `metrics/index_trend/variants.csv`: 5184 variants (6 existing, 5178 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| lb21-63-252_vw60_W_voltarget_all_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_all_trend_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_INDEX_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_INDEX_trend_c1.0 | existing |
| lb21-63-252_vw60_W_voltarget_COMMODITY_trend_c0.0 | existing |
| lb21-63-252_vw60_W_voltarget_COMMODITY_trend_c1.0 | existing |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 5184.
