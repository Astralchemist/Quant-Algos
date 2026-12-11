# fx_carry: variant catalogue

Dimensions (* = pre-registered / source value): rate lag {1, 2*, 3 months} x rate-gap threshold {0, 0.25*, 0.5, 1.0 % p.a.} x vol window {20, 60*, 120} x rebalance {W*, M} x sizing {vol target*, fixed 1x} x direction {carry*, anti} x spread multiplier {0, 0.5, 1*, 1.5, 2, 3}.

- `metrics/fx_carry/variants.csv`: 1728 variants (2 existing, 1726 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| lag2_thr0.25_vw60_W_voltarget_carry_c0.0 | existing |
| lag2_thr0.25_vw60_W_voltarget_carry_c1.0 | existing |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 1728.
