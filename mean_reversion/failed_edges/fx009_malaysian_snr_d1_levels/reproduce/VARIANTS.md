# snr_levels: variation catalogue

Source: `metrics/snr_levels/variants.csv` (648 rows; one row per variant with the battery key columns).
existing = reproduces a variant that exists in the source runs; new = added here, EXPLORATORY (seen data).

| Group (what changed) | source | n variants | example variant ids |
|---|---|---:|---|
| snr.py D1 support/resistance grid (stored results/snr_scan.csv) | existing | 648 | snr_(2,0.1,0.1,0.3,1.0,3,True), snr_(2,0.1,0.1,0.3,1.0,5,True), snr_(2,0.1,0.1,0.3,1.0,10,True) ... |

Totals: existing 648, new 0, all 648.
Parameter columns in variants.csv: p_strength, p_tol, p_conf, p_buf, p_rr, p_hold.

