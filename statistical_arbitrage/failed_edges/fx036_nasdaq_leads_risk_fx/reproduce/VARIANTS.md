# leadlag: variant catalogue

Dimensions (* = pre-registered / source value): per hypothesis: signal series {Brent*/WTI for H1, Nasdaq*/SP500 for H2} x signal look-back {1*, 2, 5, 10, 20 days} x holding {1*, 2, 5, 10 days, overlapping} x magnitude threshold {0*, 0.5, 1.0 x 250d sd} x direction {prereg*, reversed} x spread multiplier {0..3}; plus 5 per-pair rows (existing).

- `metrics/leadlag/H1/variants.csv`: 1445 variants (7 existing, 1438 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| H1_Brent_look1_hold1_thr0.0_prereg-dir_c0.0 | existing |
| H1_Brent_look1_hold1_thr0.0_prereg-dir_c1.0 | existing |
| H1_perpair_GBPCAD | existing (per-pair rows in leadlag_clean.out) |
| H1_perpair_EURCAD | existing (per-pair rows in leadlag_clean.out) |
| H1_perpair_AUDCAD | existing (per-pair rows in leadlag_clean.out) |
| H1_perpair_NZDCAD | existing (per-pair rows in leadlag_clean.out) |
| H1_perpair_USDCAD | existing (per-pair rows in leadlag_clean.out) |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

- `metrics/leadlag/H2/variants.csv`: 1445 variants (7 existing, 1438 new). Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.

Existing variants reproduced from the source run:

| variant id | source |
|---|---|
| H2_Nasdaq_look1_hold1_thr0.0_prereg-dir_c0.0 | existing |
| H2_Nasdaq_look1_hold1_thr0.0_prereg-dir_c1.0 | existing |
| H2_perpair_AUDJPY | existing (per-pair rows in leadlag_clean.out) |
| H2_perpair_EURJPY | existing (per-pair rows in leadlag_clean.out) |
| H2_perpair_GBPJPY | existing (per-pair rows in leadlag_clean.out) |
| H2_perpair_AUDUSD | existing (per-pair rows in leadlag_clean.out) |
| H2_perpair_NZDUSD | existing (per-pair rows in leadlag_clean.out) |

New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).

Total variant rows: 2890.
