# Variants: duka night fade family

## Caution filter (metrics/duka_night_fade_caution/variants.csv; 116 configs x 2 windows = 232 rows)
| id | what changed | source |
|---|---|---|
| V0-V10 | prereg volume-caution filters (on 1.7/2.3, off after 0/2/3 falls, skip/half) | existing (prereg) |
| N_on{1.3,1.5,1.7,2.0,2.3,2.6,3.0}_nd{0..4}_{skip,half} | finer threshold x falls x mode grid | new |
| N_on*_nd*_invert | trade ONLY on cautious nights | new |
| windows | holdout 2011-2019 and 2011-2025 | existing / new |
| cost x {0..3} (3D) | flat 1.3-pip cost scaled | new |

## Cost variants (metrics/duka_night_fade_cost/variants.csv)
X{4,R}-{M,L2,L5}-C{7,5,3.5} x windows {holdout 2006-10, seen 2011-25, all}: the 18 prereg variants, existing.

## Engine grid (metrics/duka_night_fade_books/variants.csv; 3,107 configs, each with pooled + per-pair R)
| id | what changed | source |
|---|---|---|
| A_shared, B_GBPCAD, B_EURAUD, B_USDCAD, ICM_23h | sim_candles.py rules | existing |
| X4-M ... XR-L5 | cost_eval.py execution variants | existing |
| S1_lb{15,30,60,90,120}_mn{2,3,5,8} | lookback x min move | new |
| S2_tp{2,3,4,6,8}_sl{15,30,45,60,250} | target x stop | new |
| S3_spread{0,0.5,1,1.5,2,3}_tp* | IC spread multiplier re-simulated x TP | new |
| S4_exit{23:58,02,04,06,08}_dir{fade,follow} | time stop x direction | new |
| S5_entry{market, limit 0.2, limit 0.5, stop 0.5}_h{22,23} | entry type x entry hour | new |
| S6_be{1,2,3} | break-even stop | new |
| R00000-R02999 | random sample of 3,000 from the full 160,000-config space (lb x mn x mx x tp x sl x exit x dir x entry x hour x BE) | new |

Per-pair vs pooled: R_<pair> columns. ATR/vol buckets and vol-targeted sizing were not run (time).
DSR n_trials = 3,107 engine configs + 45 ledger variants (caution 11 + in-sample design 11 + cost 18 + books 5) = 3,152. PBO over the configs with >= 50 trades.
