# Mean reversion: failed edges (25)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [DK-001](dk001_night_fade_multi_year_dukascopy/) | Night fade "A shared" / "B" books, multi-year Dukascopy test | DEAD | COST (+ DECAY) |
| [DK-002](dk002_night_fade_volume_caution_filter/) | Volume caution filter on the night fade | DEAD | SELECT (+ NOSIG) |
| [DK-003](dk003_night_fade_cost_reduction_variants/) | Night fade cost-reduction variants (exit before rollover, limit entry, lower commission) | DEAD | COST (+ DECAY) |
| [DK-007](dk007_silver_burst_fade/) | Silver burst fade | DEAD | COST (+ NOSIG) |
| [EA-001](ea001_basket_hedge_recovery/) | Basket-and-hedge recovery for an MT5 Expert Advisor | DEAD (ruled out by argument; never backtested) | STRUCT (+ COST) |
| [FX-004](fx004_short_lookback_z_band_mean_reversion/) | Short-lookback z-band mean reversion (H1) | DEAD | NOSIG (+ COST) |
| [FX-007](fx007_weekly_atr_z_mean_reversion/) | Weekly ATR-z mean reversion (3 CAD crosses, then 16-pair holdout) | DEAD | SELECT (+ COST, BUG) |
| [FX-009](fx009_malaysian_snr_d1_levels/) | Malaysian SnR (fresh D1 support/resistance rejection) | DEAD | NOSIG (+ POWER) |
| [FX-010](fx010_index_weekly_mean_reversion/) | Index weekly mean reversion | DEAD | REVERSED (+ NOSIG) |
| [FX-011](fx011_exit_study_variants/) | Exit study: partial TP, breakeven, trailing, fixed TP on the weekly MR | DEAD | NOSIG |
| [FX-012](fx012_weekly_mr_confluence_add_ons/) | Confluence add-ons to the weekly MR (trend filter, candles, S/R, weekday, side) | DEAD | SELECT (+ NOSIG) |
| [FX-013](fx013_london_false_break_fade/) | London false-break fade | DEAD | COST (+ POWER, SELECT) |
| [FX-019](fx019_week_open_gap_fade/) | Week-open gap fade (with delayed entry) | DEAD | STRUCT (+ COST) |
| [FX-020](fx020_z_score_fade_follow_mega_sweep/) | Z-score fade/follow mega sweep (with BE, TP, partial TP, trailing, regime gates) | DEAD | NOSIG (+ COST, SELECT) |
| [FX-022](fx022_night_range_fade_m1/) | Night range fade on M1 (CAD/AUD pairs) | DEAD | COST (+ POWER) |
| [FX-023](fx023_grid_basket/) | RSI-triggered grid basket | DEAD | NOSIG (+ COST) |
| [FX-026](fx026_level_map_price_levels/) | Level map: pivots, prior highs/lows, round numbers, swings | DEAD | NOSIG (+ DECAY, POWER) |
| [FX-038](fx038_minute_mean_reversion_patterns/) | Minute patterns: fading breakouts, spikes, z-stretches, round numbers | DEAD | COST |
| [FX-039](fx039_passive_limit_minute_fade/) | Minute fade with passive limit-order entry | DEAD | STRUCT (+ COST) |
| [LN-001](ln001_vendor_f1_euraud_range_fade_lean_port/) | Vendor-F1-EURAUD prior-range fade, QuantConnect LEAN port | SHELVED (power) | SELECT (+ BUG, POWER) |
| [MB-002](mb002_vendor_g2_gold_day_extreme_fade/) | Vendor-G2 gold day-extreme fade reconstruction | DEAD | NOSIG (+ SELECT) |
| [MB-004](mb004_vendor_f1_euraud_vendor_record/) | Vendor-F1-EURAUD vendor track record (copying the live account) | DEAD | COST (+ STRUCT, DECAY) |
| [MB-007](mb007_vendor_g3_vendor_record/) | Vendor-G3 vendor track record | DEAD (screen reject) | STRUCT (+ SELECT) |
| [SC-001](sc001_vf1_night_fade_ic_ticks/) | Vendor-F1-EURAUD night fade ("fade the last move") on IC Markets ticks | DEAD | COST (+ SELECT, POWER) |
| [SC-002](sc002_icm_vendor_f2_night_fade/) | IC Markets (Vendor-F2) night fade on IC ticks | PENDING (tick grid failed; multi-year normal-cost run mixed; forward demo running) | COST (+ SELECT) |
