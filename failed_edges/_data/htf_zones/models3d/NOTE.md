# htf_zones (higher-timeframe zones, algo-scan runs #53-#55)

The source tests a HOLD PROBABILITY (zone held vs 20 random twins), not trade P&L, so the return battery does not apply
and no cost or year surface is drawn. One 3D model is made from the source grid (timeframe x zone type x held-minus-twin,
copied from `protocol_2026-11-08/htf.out`, cells with n < 100 left blank): `surface_tf_x_zone_heldminus_twin.html/.png`.
Per-cell values: `metrics/htf_zones/variants.csv` (23 rows, all existing). `htf_stack.out` (run #55): both stacking tests FAIL
("stacking makes zones hold WORSE", d(3+)-d(1) = -0.014 t -3.11 and -0.022 t -2.37); its trailing printout crashed after the tests.
poi_census (run #53) is recognition-only (no P&L): not covered.
No new variants were run (turning zones into a traded rule would be a new strategy, not a variant).
