# Edges by circle

Each edge sits in the trading community (circle) where the idea circulates, so you can see which belief systems were tested and how they failed. One primary circle per edge; many ideas cross circles.

## ICT / Smart Money Concepts (9)

YouTube, Discord and course sellers: liquidity grabs, FVGs, order blocks, killzones, multi-timeframe bias.

Main failure modes: NOSIG 5, REVERSED 2, COST 2.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-040](../smart_money_concepts/failed_edges/fx040_ict_fvg_ifvg_sweep_mss_killzones/) | ICT rulebook: FVG, IFVG, liquidity sweep, sweep + FVG (MSS), killzones | DEAD | NOSIG |
| [FX-041](../smart_money_concepts/failed_edges/fx041_poi_zone_reaction_vs_random/) | POI zones (FVG, order block, S/R, supply/demand) react differently from random | DEAD | NOSIG |
| [FX-042](../smart_money_concepts/failed_edges/fx042_liquidity_grab_reverses/) | "Liquidity grab reverses" at prior highs/lows and equal highs/lows | DEAD | REVERSED |
| [FX-043](../smart_money_concepts/failed_edges/fx043_htf_zones_monthly_weekly_sr_ob/) | Higher-timeframe zones: monthly/weekly S/R and order blocks (P, S1, S2, S3) | DEAD | NOSIG |
| [FX-044](../smart_money_concepts/failed_edges/fx044_stacked_htf_zones/) | Stacked higher-timeframe zones reinforce each other | DEAD | REVERSED |
| [FX-045](../momentum/failed_edges/fx045_prior_period_break_continuation/) | Prior-day / prior-week break continuation trades (FX) | DEAD | NOSIG |
| [FX-046](../momentum/failed_edges/fx046_intraday_htf_break_confluence/) | Intraday confluence: weekly/daily break as bias, 15-minute entries (C1-C4) | DEAD | COST |
| [FX-013](../mean_reversion/failed_edges/fx013_london_false_break_fade/) | London false-break fade | DEAD | COST |
| [FX-009](../mean_reversion/failed_edges/fx009_malaysian_snr_d1_levels/) | Malaysian SnR (fresh D1 support/resistance rejection) | DEAD | NOSIG |

## Classic technical analysis (6)

Chart books, TradingView scripts, forums: breakouts, channels, oscillators, pivots, round numbers, gap fills.

Main failure modes: NOSIG 5, STRUCT 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-002](../trend_following/failed_edges/fx002_session_range_breakout/) | Session range breakout (H1) | DEAD | NOSIG |
| [FX-003](../trend_following/failed_edges/fx003_donchian_all_bar_breakout/) | All-bar Donchian breakout (H1) | DEAD | NOSIG |
| [FX-004](../mean_reversion/failed_edges/fx004_short_lookback_z_band_mean_reversion/) | Short-lookback z-band mean reversion (H1) | DEAD | NOSIG |
| [FX-006](../momentum/failed_edges/fx006_daily_momentum_and_breakout/) | Daily-bar momentum and breakout | DEAD | NOSIG |
| [FX-019](../mean_reversion/failed_edges/fx019_week_open_gap_fade/) | Week-open gap fade (with delayed entry) | DEAD | STRUCT |
| [FX-026](../mean_reversion/failed_edges/fx026_level_map_price_levels/) | Level map: pivots, prior highs/lows, round numbers, swings | DEAD | NOSIG |

## EA marketplace and night scalpers (11)

MQL5 Market, Forex Factory threads, EA sellers: rollover and night scalps, grids, recovery baskets, rebate farming.

Main failure modes: COST 6, NOSIG 2, SELECT 2, STRUCT 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-001](../seasonal_calendar/failed_edges/fx001_0200_time_of_day_fade/) | 02:00 time-of-day fade (H1) | DEAD | COST |
| [FX-022](../mean_reversion/failed_edges/fx022_night_range_fade_m1/) | Night range fade on M1 (CAD/AUD pairs) | DEAD | COST |
| [FX-008](../momentum/failed_edges/fx008_rsi_stoch_m5_rebate_ea/) | RSI + stochastic M5 "rebate farming" EA | DEAD | NOSIG |
| [FX-023](../mean_reversion/failed_edges/fx023_grid_basket/) | RSI-triggered grid basket | DEAD | NOSIG |
| [EA-001](../mean_reversion/failed_edges/ea001_basket_hedge_recovery/) | Basket-and-hedge recovery for an MT5 Expert Advisor | DEAD | STRUCT |
| [DK-001](../mean_reversion/failed_edges/dk001_night_fade_multi_year_dukascopy/) | Night fade "A shared" / "B" books, multi-year Dukascopy test | DEAD | COST |
| [DK-002](../mean_reversion/failed_edges/dk002_night_fade_volume_caution_filter/) | Volume caution filter on the night fade | DEAD | SELECT |
| [DK-003](../mean_reversion/failed_edges/dk003_night_fade_cost_reduction_variants/) | Night fade cost-reduction variants (exit before rollover, limit entry, lower commission) | DEAD | COST |
| [SC-001](../mean_reversion/failed_edges/sc001_vf1_night_fade_ic_ticks/) | Vendor-F1-EURAUD night fade ("fade the last move") on IC Markets ticks | DEAD | COST |
| [SC-002](../mean_reversion/failed_edges/sc002_icm_vendor_f2_night_fade/) | IC Markets (Vendor-F2) night fade on IC ticks | PENDING | COST |
| [LN-001](../mean_reversion/failed_edges/ln001_vendor_f1_euraud_range_fade_lean_port/) | Vendor-F1-EURAUD prior-range fade, QuantConnect LEAN port | SHELVED | SELECT |

## Signal sellers and copy trading (13)

MyFxBook, copy-trading leaderboards, verified-badge vendors: copy or rebuild a public track record.

Main failure modes: COST 5, SELECT 3, STRUCT 3, NOSIG 1, REVERSED 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [MB-001](../momentum/failed_edges/mb001_vendor_g1_breakout_reconstruction_ic_ticks/) | Vendor-G1 breakout reconstruction on IC gold ticks | DEAD | SELECT |
| [MB-002](../mean_reversion/failed_edges/mb002_vendor_g2_gold_day_extreme_fade/) | Vendor-G2 gold day-extreme fade reconstruction | DEAD | NOSIG |
| [MB-003](mb003_myfxbook_pull2_vendor_screen/) | MyFxBook pull #2 screen: copy a long, real, verified vendor system | DEAD | SELECT |
| [MB-004](../mean_reversion/failed_edges/mb004_vendor_f1_euraud_vendor_record/) | Vendor-F1-EURAUD vendor track record (copying the live account) | DEAD | COST |
| [MB-005](../trend_following/failed_edges/mb005_vendor_t1_vendor_record/) | Vendor-T1 vendor track record | DEAD | STRUCT |
| [MB-006](../momentum/failed_edges/mb006_vendor_g1_m30_vendor_record/) | Vendor-G1-M30 vendor track record | DEAD | SELECT |
| [MB-007](../mean_reversion/failed_edges/mb007_vendor_g3_vendor_record/) | Vendor-G3 vendor track record | DEAD | STRUCT |
| [MB-008](mb008_vendor_c1_vendor_record/) | Vendor-C1 vendor track record | DEAD | STRUCT |
| [MB-009](mb009_vendor_f3_vendor_record/) | Vendor-F3 vendor track record | DEAD | COST |
| [DK-004](../momentum/failed_edges/dk004_vendor_g1_burst_breakout/) | Vendor-G1 burst breakout (fixed TP exits E1/E2) | DEAD | COST |
| [DK-005](../momentum/failed_edges/dk005_vendor_g1_burst_trailing_exit/) | Vendor-G1 burst breakout with vendor-style trailing exit (E3) | DEAD | COST |
| [DK-006](../momentum/failed_edges/dk006_gold_burst_breakout_v2_wide_targets/) | Gold burst breakout v2 (wide targets, minutes-long holds) | DEAD | REVERSED |
| [DK-007](../mean_reversion/failed_edges/dk007_silver_burst_fade/) | Silver burst fade | DEAD | COST |

## Strategy generators and data mining (10)

StrategyQuant-style builders, genetic/random search, "run 100k backtests and keep the best", combine many small algos.

Main failure modes: NOSIG 8, COST 2.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-018](../experimental/failed_edges/fx018_m1_pattern_atlas/) | M1 pattern atlas (SEASON, MOVE, BREAK, VOLX, GAP, TRI) | DEAD | COST |
| [FX-020](../mean_reversion/failed_edges/fx020_z_score_fade_follow_mega_sweep/) | Z-score fade/follow mega sweep (with BE, TP, partial TP, trailing, regime gates) | DEAD | NOSIG |
| [FX-021](../experimental/failed_edges/fx021_edge_map_raw_move_vs_cost/) | Edge map: raw move vs worst-case cost (306 signal x horizon cells) | DEAD | COST |
| [FX-025](../multi_asset/failed_edges/fx025_mega_combo_with_risk_overlays/) | Mega-combo of top picks with risk overlays | DEAD | NOSIG |
| [FX-027](fx027_cheaper_cost_would_fix_it/) | "A cheaper broker (cost < 0.5 pip) would fix it" | DEAD | NOSIG |
| [FX-028](../multi_asset/failed_edges/fx028_portfolio_of_small_algos/) | Portfolio of many small algos ("they reach 5%/yr combined") | DEAD | NOSIG |
| [FX-029](../multi_asset/failed_edges/fx029_pockets_regime_switching/) | "Pockets": run each algo only while its own last 12 months were positive | DEAD | NOSIG |
| [FX-031](../experimental/failed_edges/fx031_open_search_r1_audcad_grid/) | Open search round 1: AUDCAD grid candidate | DEAD | NOSIG |
| [FX-032](../experimental/failed_edges/fx032_open_search_r2_no_candidate/) | Open search round 2: no candidate in 1,000,000 configs | DEAD | NOSIG |
| [FX-037](../seasonal_calendar/failed_edges/fx037_time_map_hour_weekday_neighbours/) | Time map: hour x weekday (A), hourly momentum (B), neighbour-pair lead (C) | DEAD | NOSIG |

## Systematic quant research (9)

Academic papers and CTAs: mean reversion, calendar anomalies, momentum, carry, trend, exits and portfolio construction.

Main failure modes: NOSIG 5, SELECT 2, REVERSED 1, COST 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-005](../seasonal_calendar/failed_edges/fx005_day_of_week_seasonality/) | Day-of-week and hour seasonality | DEAD | NOSIG |
| [FX-007](../mean_reversion/failed_edges/fx007_weekly_atr_z_mean_reversion/) | Weekly ATR-z mean reversion (3 CAD crosses, then 16-pair holdout) | DEAD | SELECT |
| [FX-010](../mean_reversion/failed_edges/fx010_index_weekly_mean_reversion/) | Index weekly mean reversion | DEAD | REVERSED |
| [FX-011](../mean_reversion/failed_edges/fx011_exit_study_variants/) | Exit study: partial TP, breakeven, trailing, fixed TP on the weekly MR | DEAD | NOSIG |
| [FX-012](../mean_reversion/failed_edges/fx012_weekly_mr_confluence_add_ons/) | Confluence add-ons to the weekly MR (trend filter, candles, S/R, weekday, side) | DEAD | SELECT |
| [FX-014](../multi_asset/failed_edges/fx014_satellite_portfolio/) | Satellite portfolio (weekly MR + 02:00 fade + London false-break) | DEAD | COST |
| [FX-030](../trend_following/failed_edges/fx030_slow_cross_asset_trend/) | Slow cross-asset trend (FX + gold + crypto, weekly) | DEAD | NOSIG |
| [FX-033](../statistical_arbitrage/failed_edges/fx033_fx_carry_from_rate_differentials/) | FX carry from interest-rate differentials | DEAD | NOSIG |
| [FX-034](../trend_following/failed_edges/fx034_index_and_commodity_trend/) | Index and commodity trend | DEAD | NOSIG |

## Macro and institutional flow (5)

Bank-desk folklore and research notes: fixes, month-end rebalancing, gotobi, cross-asset lead-lag.

Main failure modes: POWER 3, NOSIG 2.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-035](../statistical_arbitrage/failed_edges/fx035_brent_leads_cad/) | Brent oil leads CAD by a day | DEAD | NOSIG |
| [FX-036](../statistical_arbitrage/failed_edges/fx036_nasdaq_leads_risk_fx/) | Nasdaq leads risk currencies by a day | DEAD | NOSIG |
| [FX-047](../seasonal_calendar/failed_edges/fx047_month_end_usd_hedge_flow/) | Month-end USD hedge-rebalancing flow (London 16:00 fix) | SHELVED | POWER |
| [FX-048](../seasonal_calendar/failed_edges/fx048_gotobi_tokyo_fix_usdjpy/) | Gotobi-day Tokyo-fix USD buying in USDJPY | SHELVED | POWER |
| [FX-049](../seasonal_calendar/failed_edges/fx049_jp_us_holiday_overlay/) | JP/US holiday overlay on gotobi days | SHELVED | POWER |

## Microstructure, HFT and market making (13)

Order-book research and market makers: queue position, adverse selection, order-flow imbalance, venue lead-lag.

Main failure modes: COST 4, NOSIG 4, STRUCT 2, DECAY 1, SELECT 1, REVERSED 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-038](../mean_reversion/failed_edges/fx038_minute_mean_reversion_patterns/) | Minute patterns: fading breakouts, spikes, z-stretches, round numbers | DEAD | COST |
| [FX-039](../mean_reversion/failed_edges/fx039_passive_limit_minute_fade/) | Minute fade with passive limit-order entry | DEAD | STRUCT |
| [LR-001](../high_frequency/failed_edges/lr001_void_revisit_entry_gate/) | Liquidity-void revisit entry gate (pre-registered) | DEAD | NOSIG |
| [LR-002](../market_making/failed_edges/lr002_maker_at_the_touch_retail_fees/) | Joining the touch as a maker at retail fees | DEAD | STRUCT |
| [LR-003](../market_making/failed_edges/lr003_loosened_entry_and_ungated_cycling/) | Loosened entry and ungated two-sided cycling | DEAD | COST |
| [LR-004](../high_frequency/failed_edges/lr004_taker_momentum_after_pumps/) | Taker momentum after 3σ / 5σ BTC pumps | DEAD | NOSIG |
| [LR-007](../high_frequency/failed_edges/lr007_next_interval_ofi_taker_signal/) | Next-interval order-flow imbalance as a taker signal | DEAD | COST |
| [LR-008](../high_frequency/failed_edges/lr008_bybit_leads_binance_okx/) | Bybit leading Binance and OKX (lead-lag) | DEAD | DECAY |
| [KS-001](../prediction_markets/failed_edges/ks001_orderflow_leak_detection/) | Orderflow leak detection (depth withdrawal before quote moves) | DEAD | NOSIG |
| [KS-002](../prediction_markets/failed_edges/ks002_trade_quote_lift_as_alpha/) | Trade → quote-move lift as alpha | DEAD | NOSIG |
| [KS-009](../prediction_markets/failed_edges/ks009_continuous_loop_risk_spreading/) | Continuous-loop risk spreading | DEAD | COST |
| [KS-011](../prediction_markets/failed_edges/ks011_hour_of_day_gate/) | Hour-of-day gate ("avoid 13–15 UTC") | DEAD | SELECT |
| [KS-014](../prediction_markets/failed_edges/ks014_size_based_toxicity_filter/) | Size-based toxicity filter (large prints are informed) | DEAD | REVERSED |

## Crypto basis and arbitrage (3)

Crypto desks and DeFi/CeFi arbitrageurs: funding carry, cross-venue gaps.

Main failure modes: COST 2, none 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-PASS](../statistical_arbitrage/failed_edges/fxpas__crypto_funding_carry/) | Crypto funding carry (long spot, short perpetual) | PASSED-WITH-CAVEATS | none |
| [LR-005](../statistical_arbitrage/failed_edges/lr005_cross_venue_gap_trading/) | Cross-venue gap trading on BTC perpetuals | DEAD | COST |
| [LR-006](../statistical_arbitrage/failed_edges/lr006_btc_funding_carry_between_venues/) | BTC funding-rate carry between venues | DEAD | COST |

## Prediction-market traders (9)

Kalshi/Polymarket communities: bucket arbitrage, complete sets, forecast-vs-market, YES/NO flow.

Main failure modes: COST 5, STRUCT 2, POWER 1, NOSIG 1.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [KS-003](../prediction_markets/failed_edges/ks003_cross_venue_arb_kalshi_polymarket/) | Cross-venue arbitrage, Kalshi ↔ Polymarket | DEAD | COST |
| [KS-004](../prediction_markets/failed_edges/ks004_taker_routes/) | Taker routes on Kalshi daily-high buckets | DEAD | COST |
| [KS-005](../prediction_markets/failed_edges/ks005_one_second_round_trip_churn/) | One-second round-trip churn | DEAD | COST |
| [KS-006](../prediction_markets/failed_edges/ks006_complete_set_minting/) | Complete-set minting (all six buckets as maker) | DEAD | STRUCT |
| [KS-007](../prediction_markets/failed_edges/ks007_dual_hedge/) | Dual hedge (rest 6 maker bids, take the stragglers) | DEAD | STRUCT |
| [KS-008](../prediction_markets/failed_edges/ks008_delta_neutral_subsets/) | Delta-neutral subsets (make live buckets, take dead tails) | DEAD | COST |
| [KS-010](../prediction_markets/failed_edges/ks010_bucket_sum_taker_arbitrage/) | Bucket-sum taker arbitrage (buy-all / sell-all) | DEAD | COST |
| [KS-012](../prediction_markets/failed_edges/ks012_yes_no_taker_asymmetry_event_clustering/) | YES/NO taker asymmetry (24 h run, under event clustering) | SHELVED | POWER |
| [KS-013](../prediction_markets/failed_edges/ks013_forecast_vs_market/) | Calibrated weather forecast vs Kalshi bucket prices | DEAD | NOSIG |

## Backtest-engine pitfalls (every circle) (4)

Not an edge anyone sells: apparent edges our own simulator created. Every circle that backtests can hit these.

Main failure modes: BUG 4.

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-015](fx015_bug_atr_units_treated_as_r/) | BUG: ATR units treated as R (weekly MR overstated ~3.5x) | DEAD | BUG |
| [FX-016](fx016_bug_swap_sign_inverted/) | BUG: swap sign inverted (CAD-cross shorts credited instead of charged) | DEAD | BUG |
| [FX-017](fx017_bug_fade_family_no_swap/) | BUG: fade family never charged swap | DEAD | BUG |
| [FX-024](fx024_bug_grid_1r_normalisation/) | BUG: grid 1R normalisation (54 false survivors) | DEAD | BUG |
