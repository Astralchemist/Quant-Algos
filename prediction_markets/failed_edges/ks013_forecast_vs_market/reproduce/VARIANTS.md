# Variants: Kalshi forecast vs market

| id | what changed | source |
|---|---|---|
| edge0.05_sd1.0_lead12_yes+no | the frozen rule | existing (prereg) |
| edge{0,0.02,0.05,0.08,0.12,0.2} | required edge p - ask - fee | new |
| sd{0.8,1.0,1.2,1.5,2.0} | model sd scale (calibration) | new |
| lead{12,1,2} | both leads / T1 only / T2 only | new |
| sides {yes+no, yes, no} | which side is traded | new |
| fee multiplier {0,0.5,1,1.5,2,3} | taker fee scaling (3D cost surface only) | new |

Grid 6 x 5 x 3 x 3 = 270 variant rows (variants with < 30 trades dropped); n_trials for DSR = 270 (all EXPLORATORY except the frozen rule).
