# crypto_carry: variant catalogue

Dimensions (* = pre-registered / source value): switch window {0 = rule A*, 1, 3, 7 = rule B*, 14, 30 days} x funding threshold {-0.0001, 0*, 0.0001, 0.0003 per day} x capital per notional {1.0, 1.5*, 2.0} x hedge rebalance {M*, W} x direction {long spot/short perp*, reverse} x fee multiplier {0*, 0.5, 1*, 1.5, 2, 3}; plus 11 per-coin rule-A rows (existing in carry_clean.out).

- `metrics/crypto_carry/variants.csv`: 1523 variants (15 existing, 1508 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| A_cap1.5_rebM_long-carry_fee0.0 | existing |
| A_cap1.5_rebM_long-carry_fee1.0 | existing |
| B7d>0.0_cap1.5_rebM_long-carry_fee0.0 | existing |
| B7d>0.0_cap1.5_rebM_long-carry_fee1.0 | existing |
| A_percoin_ADAUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_AVAXUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_BNBUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_BTCUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_DOGEUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_DOTUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_ETHUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_LINKUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_LTCUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_SOLUSDT | existing (per-coin rows in carry_clean.out) |
| A_percoin_XRPUSDT | existing (per-coin rows in carry_clean.out) |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 1523.
