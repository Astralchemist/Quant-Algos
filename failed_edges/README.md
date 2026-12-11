# 📉 Failed Edges

Every trading edge we tested across FX, gold, indices, crypto and prediction markets that did **not** work: 92 entries, each with its claim, test, numbers, failure mode and evidence.
The other categories in this repo show how a strategy is built; this one shows what happened when we tried to make money with them at real retail costs.

**Three engines.** Every FX verdict was checked by our own Python simulators, by stock QuantConnect LEAN (181 backtests, [_engines/lean](_engines/lean/README.md)) and by LEAN-V (custom-made model), our own Rust variant of LEAN (3,087 backtests and 1,008 robustness reports in under 3 hours; about 40x LEAN's per-bar speed, [_engines/leanv](_engines/leanv/README.md)).

**Vendors are anonymised.** Third-party MyFxBook systems appear as `Vendor-G1`, `Vendor-F1` and so on (G gold, F forex, C crypto, T trend).

**Layout.** One folder per edge: `README.md` (the profile), `evidence/` (verbatim outputs it cites), `metrics/` and `reproduce/` where a study exists, and `chart.png` (one 3D surface). Raw market data is not in the repo; each profile names its source. Shared helpers for the `reproduce/` scripts are in [_common](_common/); the metric battery is in [_shared/metrics](../_shared/metrics/).
Paths starting with `~/` refer to our private research tree and are kept so each number stays traceable.


Every trading edge we tested across FX, gold, indices, crypto and Kalshi that did not work, why it did not work, and where the evidence is.
Built 2026-11-12 from the run ledgers on the research server. Numbers in each entry are copied from cited files; anything else is labelled (inference).

- By trading community: [CIRCLES.md](CIRCLES.md).
- Failure codes: [FAILURE_MODES.md](../docs/FAILURE_MODES.md). Entry format: [TEMPLATE.md](../_templates/failed_edge_template/README.md).
- Primary failure mode counts: NOSIG 33, COST 27, STRUCT 9, SELECT 8, REVERSED 5, BUG 4, POWER 4, none 1, DECAY 1.
- Status counts: DEAD 85, SHELVED 5, PASSED-WITH-CAVEATS 1, PENDING 1.
- Kalshi Study 2 (YES-taker-only maker rule) was later REJECTED on its sealed holdout; see <https://github.com/Astralchemist/kalshi>.

Grouped by latency class (how fast the decision and holding period are), then by ID. The Sample column gives source, instruments, period, resolution and size.

## tick/sub-second (3)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [LR-002](lr002_maker_at_the_touch_retail_fees/) | Joining the touch as a maker at retail fees | DEAD | STRUCT (+ COST) | BTC/USDT linear perpetuals on Binance U… | Public WebSocket feeds, top-20 depth + trades · BTCUSDT perps, 3 venues · 2026-10-02 sessions A–D, about 25 m… |
| [LR-005](lr005_cross_venue_gap_trading/) | Cross-venue gap trading on BTC perpetuals | DEAD | COST | BTC/USDT linear perpetuals, Binance USD… | Public WebSocket top-20 depth, one local clock · BTCUSDT perps, 3 venues · 2026-10-02, about 1.4 h · midpoint… |
| [LR-008](lr008_bybit_leads_binance_okx/) | Bybit leading Binance and OKX (lead-lag) | DEAD | DECAY (+ STRUCT) | BTC/USDT linear perpetuals, Bybit vs Bi… | Public WebSocket feeds on one local clock · BTCUSDT perps, 3 venues · 2026-10-02: a 60 s and two 300 s sessio… |

## seconds (12)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [DK-004](dk004_vendor_g1_burst_breakout/) | Vendor-G1 burst breakout (fixed TP exits E1/E2) | DEAD | COST (+ NOSIG) | XAUUSD (spot gold CFD) | Dukascopy XAUUSD ticks 08-18 server + M1 candles · 2023-01-01..2024-12-31 · ticks, IC 2026 hourly half spread… |
| [DK-005](dk005_vendor_g1_burst_trailing_exit/) | Vendor-G1 burst breakout with vendor-style trailing exit (E3) | DEAD | COST (+ NOSIG) | XAUUSD | Dukascopy XAUUSD ticks 08-18 server + M1 candles · 2023-01-01..2024-12-31 · ticks · 54-329 trades per variant… |
| [DK-007](dk007_silver_burst_fade/) | Silver burst fade | DEAD | COST (+ NOSIG) | XAGUSD (spot silver CFD) | Octa MT5 demo ticks · XAGUSD · 2016-07-14..2026-10-31 · ticks (116,383,443 exported) · 878 or 1689 trades per… |
| [KS-001](ks001_orderflow_leak_detection/) | Orderflow leak detection (depth withdrawal before quote moves) | DEAD | NOSIG | Kalshi daily-high temperature markets (… | Kalshi public API polling (`01-recorders/rec3.py`) · KXHIGH* city-date buckets, 16 markets (Sept) and 42 mark… |
| [KS-002](ks002_trade_quote_lift_as_alpha/) | Trade → quote-move lift as alpha | DEAD | NOSIG (+ STRUCT) | Kalshi daily-high temperature markets (… | Kalshi public API polling · KXHIGH* buckets, 16 markets (Sept), 42 (Nov) · 2026-09-21 3.2 h and 2026-11-05/06… |
| [KS-005](ks005_one_second_round_trip_churn/) | One-second round-trip churn | DEAD | COST | Kalshi (and Polymarket) short-horizon b… | No market data: best-case cost arithmetic · Kalshi binaries · not applicable · not applicable · 3 price level… |
| [KS-010](ks010_bucket_sum_taker_arbitrage/) | Bucket-sum taker arbitrage (buy-all / sell-all) | DEAD | COST | Kalshi daily-high temperature events (6… | Kalshi cross-section snapshots (`xsec.py`) · 21 city-date events, 6 buckets each · 2026-11-06 06:09 → 11-08 1… |
| [LR-001](lr001_void_revisit_entry_gate/) | Liquidity-void revisit entry gate (pre-registered) | DEAD | NOSIG (+ COST, POWER) | BTC/USDT linear perpetuals on Binance U… | Public WebSocket feeds, top-20 depth + trades, one local monotonic clock · BTCUSDT perps on 3 venues · 2026-1… |
| [LR-003](lr003_loosened_entry_and_ungated_cycling/) | Loosened entry and ungated two-sided cycling | DEAD | COST (+ STRUCT) | BTC/USDT linear perpetuals on Binance U… | Public WebSocket feeds, top-20 depth + trades · BTCUSDT perps, 3 venues · sessions B–E pooled, 1.42 h · event… |
| [LR-004](lr004_taker_momentum_after_pumps/) | Taker momentum after 3σ / 5σ BTC pumps | DEAD | NOSIG (+ COST) | BTC/USDT linear perpetuals on Binance U… | Public WebSocket trade prints by receive time · BTCUSDT perps, 3 venues · 2026-10-02, all sessions, about 1.4… |
| [LR-007](lr007_next_interval_ofi_taker_signal/) | Next-interval order-flow imbalance as a taker signal | DEAD | COST | BTC/USDT linear perpetuals on Binance U… | Public WebSocket best quotes + trades · BTCUSDT perps, 3 venues · 2026-10-02, about 1.4 h · 1 s and 10 s inte… |
| [MB-001](mb001_vendor_g1_breakout_reconstruction_ic_ticks/) | Vendor-G1 breakout reconstruction on IC gold ticks | DEAD | SELECT (+ COST) | XAUUSD | IC Markets MT5 ticks · XAUUSD · 2026 (fit before 2026-07-01, test after; tick file now a dangling symlink) · … |

## minutes (22)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [DK-001](dk001_night_fade_multi_year_dukascopy/) | Night fade "A shared" / "B" books, multi-year Dukascopy test | DEAD | COST (+ DECAY) | FX crosses: GBPCAD, EURAUD, USDCAD (mai… | Dukascopy M1 mid candles · GBPCAD/EURAUD/USDCAD 2006-2025, EURCAD/AUDCAD 2011-2025 · M1 bars, IC 2026 per-min… |
| [DK-002](dk002_night_fade_volume_caution_filter/) | Volume caution filter on the night fade | DEAD | SELECT (+ NOSIG) | FX crosses: GBPCAD, EURAUD, USDCAD | Dukascopy M1 candles + quote volume · GBPCAD/EURAUD/USDCAD · design 2020-2025 + IC ticks 2026, holdout 2011-2… |
| [DK-003](dk003_night_fade_cost_reduction_variants/) | Night fade cost-reduction variants (exit before rollover, limit entry… | DEAD | COST (+ DECAY) | FX crosses: GBPCAD, EURAUD, USDCAD | Dukascopy M1 candles · GBPCAD/EURAUD/USDCAD · holdout 2006-2010, seen 2011-2025 · M1 bars, IC 2026 spread pro… |
| [DK-006](dk006_gold_burst_breakout_v2_wide_targets/) | Gold burst breakout v2 (wide targets, minutes-long holds) | DEAD | REVERSED (+ COST) | XAUUSD | Octa MT5 demo ticks · XAUUSD · 2016-07-13..2022-12-31 · ticks (98,323,911 exported) · 234 or 489 trades per v… |
| [FX-008](fx008_rsi_stoch_m5_rebate_ea/) | RSI + stochastic M5 "rebate farming" EA | DEAD | NOSIG (+ COST, BUG) | FX: GBPCAD, EURCAD, AUDCAD | M5 bars · 3 FX pairs · 2025-2026 · M5 · 2,386 trades · in-sample (no split recorded) |
| [FX-018](fx018_m1_pattern_atlas/) | M1 pattern atlas (SEASON, MOVE, BREAK, VOLX, GAP, TRI) | DEAD | COST (+ SELECT) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy M1 bid/ask · 5 FX pairs · discovery 2011-18, validation 2019-22, test 2023-25 · M1 · e.g. 75,107 di… |
| [FX-019](fx019_week_open_gap_fade/) | Week-open gap fade (with delayed entry) | DEAD | STRUCT (+ COST) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy M1 · 5 FX pairs · discovery 2011-18 only · M1 · ~2.6 trades/month at >= 2 sigma (AGENT_NOTES_CLAUDE… |
| [FX-022](fx022_night_range_fade_m1/) | Night range fade on M1 (CAD/AUD pairs) | DEAD | COST (+ POWER) | FX: 5 CAD/AUD pairs (mega_sweep/CONCLUS… | Dukascopy M1 bid/ask · 5 CAD/AUD pairs · 2007-2025 · M1 · 250-1,000+ trades/yr per config (`mega_sweep/score_… |
| [FX-038](fx038_minute_mean_reversion_patterns/) | Minute patterns: fading breakouts, spikes, z-stretches, round numbers | DEAD | COST | FX: USDCAD, GBPCAD, EURAUD, AUDCAD, EUR… | Dukascopy M1 mid · 5 FX pairs · 2006/2011-2025 · M1 · cell counts in `timemap_cells.csv` (not copied) · disco… |
| [FX-039](fx039_passive_limit_minute_fade/) | Minute fade with passive limit-order entry | DEAD | STRUCT (+ COST) | FX: USDCAD, GBPCAD, EURAUD, AUDCAD, EUR… | Dukascopy M1 bid/ask · 5 FX pairs · 2007-2025 · M1 · e.g. 70,205 trades for the top cell (`protocol_2026-11-0… |
| [KS-004](ks004_taker_routes/) | Taker routes on Kalshi daily-high buckets | DEAD | COST | Kalshi binary contracts (daily-high tem… | No market data: fee and half-spread arithmetic · Kalshi binaries · not applicable · not applicable · 5 price … |
| [KS-006](ks006_complete_set_minting/) | Complete-set minting (all six buckets as maker) | DEAD | STRUCT | Kalshi daily-high temperature events (6… | Kalshi public API trade prints · 8 events (MIA, LAX, TATL, NY, two dates each) · 2026-09-21 and 2026-11-05/06… |
| [KS-007](ks007_dual_hedge/) | Dual hedge (rest 6 maker bids, take the stragglers) | DEAD | STRUCT (+ COST) | Kalshi daily-high temperature events (6… | Kalshi trade prints for co-arrival plus fee arithmetic · 8 events per capture · 2026-09-21 and 2026-11-05/06 … |
| [KS-008](ks008_delta_neutral_subsets/) | Delta-neutral subsets (make live buckets, take dead tails) | DEAD | COST | Kalshi daily-high temperature events (6… | Kalshi public API book snapshots · 12 city-date events (CHI, LAX, MIA, NY, TATL, TDAL; Sept 21–22) · 2026-09-… |
| [KS-009](ks009_continuous_loop_risk_spreading/) | Continuous-loop risk spreading | DEAD | COST | Kalshi daily-high market making (the ar… | No new data: random-walk arithmetic using the measured markout · Kalshi KXHIGH* · 2026-09-21 · not applicable… |
| [KS-011](ks011_hour_of_day_gate/) | Hour-of-day gate ("avoid 13–15 UTC") | DEAD | SELECT (+ DECAY) | Kalshi daily-high temperature markets, … | Kalshi public API polling · KXHIGH* buckets, 42 markets · 2026-11-05 04:22 → 11-06 04:22 UTC · ~1 s book snap… |
| [KS-012](ks012_yes_no_taker_asymmetry_event_clustering/) | YES/NO taker asymmetry (24 h run, under event clustering) | SHELVED (power) on the 24 h d… | POWER (+ SELECT) | Kalshi daily-high temperature markets, … | Kalshi public API polling · KXHIGH* buckets, 42 markets, about 18 city-date events · 2026-11-05 04:22 → 11-06… |
| [KS-014](ks014_size_based_toxicity_filter/) | Size-based toxicity filter (large prints are informed) | DEAD | REVERSED (+ POWER) | Kalshi daily-high temperature markets, … | Kalshi public API polling · KXHIGH* buckets · 2026-09-21 3.2 h and 2026-11-05/06 24 h · ~1 s books, trade pri… |
| [LN-001](ln001_vendor_f1_euraud_range_fade_lean_port/) | Vendor-F1-EURAUD prior-range fade, QuantConnect LEAN port | SHELVED (power) | SELECT (+ BUG, POWER) | EURAUD | Dukascopy bid-only M5 bars · EURAUD · 2025-01-01..2026-10-30 · M5 bars (161,877 lines) · 365 round trips (731… |
| [MB-004](mb004_vendor_f1_euraud_vendor_record/) | Vendor-F1-EURAUD vendor track record (copying the live account) | DEAD | COST (+ STRUCT, DECAY) | EURAUD, AUDCAD | MyFxBook public history (IronFX account <redacted>) · EURAUD/AUDCAD · 2019-01-22..2026-11-05 · per trade · 1,848… |
| [SC-001](sc001_vf1_night_fade_ic_ticks/) | Vendor-F1-EURAUD night fade ("fade the last move") on IC Markets ticks | DEAD | COST (+ SELECT, POWER) | FX crosses: EURAUD, AUDCAD, GBPCAD, USD… | IC Markets MT5 · 8 FX crosses · bars 2025-01..2026-11, ticks 2026-01..2026-10 · M1 bars (screen) and bid/ask … |
| [SC-002](sc002_icm_vendor_f2_night_fade/) | IC Markets (Vendor-F2) night fade on IC ticks | PENDING (tick grid failed; mu… | COST (+ SELECT) | FX crosses: GBPCAD, EURCAD, EURAUD, EUR… | IC MT5 ticks 2026-01..2026-10, fit Jan-Jun / test Jul-Oct; Dukascopy M1 2006-2025 (EURCAD/AUDCAD 2011-2025) ·… |

## hours (31)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [EA-001](ea001_basket_hedge_recovery/) | Basket-and-hedge recovery for an MT5 Expert Advisor | DEAD (ruled out by argument; … | STRUCT (+ COST) | Retail FX via MetaTrader 5 (the EA trad… | none (no backtest or live data was used) · not applicable · not applicable · not applicable · 0 trades · not … |
| [FX-001](fx001_0200_time_of_day_fade/) | 02:00 time-of-day fade (H1) | DEAD | COST (+ SELECT, BUG) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy M1 bid/ask built to H1, plus IC Markets 2026 M1 forward · 5 FX pairs + XAUUSD · 2006-2025 + 2026 · … |
| [FX-002](fx002_session_range_breakout/) | Session range breakout (H1) | DEAD | NOSIG (+ COST) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · n trades per config in `results/… |
| [FX-003](fx003_donchian_all_bar_breakout/) | All-bar Donchian breakout (H1) | DEAD | NOSIG | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · e.g. 15,584 fit trades for confi… |
| [FX-004](fx004_short_lookback_z_band_mean_reversion/) | Short-lookback z-band mean reversion (H1) | DEAD | NOSIG (+ COST) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs + gold · 2006-2025 + 2026 · H1 · e.g. 38,601 fit trades for confi… |
| [FX-005](fx005_day_of_week_seasonality/) | Day-of-week and hour seasonality | DEAD | NOSIG | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy H1 bid/ask + IC 2026 · 5 FX pairs (+ gold on H1) · 2006-2025 + 2026 · H1 and D1 · e.g. 2,150 fit tr… |
| [FX-007](fx007_weekly_atr_z_mean_reversion/) | Weekly ATR-z mean reversion (3 CAD crosses, then 16-pair holdout) | DEAD | SELECT (+ COST, BUG) | FX: discovered on GBPCAD, EURCAD, AUDCA… | Dukascopy H1 bid/ask · discovery 3 pairs 2011-2026, 2,534 trades (`results/final_eval_fixed.txt`: line 1), in… |
| [FX-011](fx011_exit_study_variants/) | Exit study: partial TP, breakeven, trailing, fixed TP on the weekly MR | DEAD | NOSIG | FX: GBPCAD, EURCAD, AUDCAD | Dukascopy H1 · 3 CAD crosses · 2006-2025 (fit / validation / test columns) · H1 · ~2,527 trades per variant (… |
| [FX-012](fx012_weekly_mr_confluence_add_ons/) | Confluence add-ons to the weekly MR (trend filter, candles, S/R, week… | DEAD | SELECT (+ NOSIG) | FX: GBPCAD, EURCAD, AUDCAD | Dukascopy H1 · 3 CAD crosses · 20 years to 2026 · H1 · base 2,534 trades; "Thursday ... only 397 trades" (ENV… |
| [FX-013](fx013_london_false_break_fade/) | London false-break fade | DEAD | COST (+ POWER, SELECT) | FX: the 5 CAD/AUD pairs of the first sc… | Dukascopy H1 (as RUNS.md #2) · pairs not recorded · 2006-2025 · H1 · top rows 305-384 trades (`results/intrad… |
| [FX-014](fx014_satellite_portfolio/) | Satellite portfolio (weekly MR + 02:00 fade + London false-break) | DEAD | COST (+ SELECT) | FX: CAD crosses and the 5-pair scan set | Trade lists of FX-001, FX-007, FX-013 · 3-5 FX pairs · 20 years · H1 · n not recorded · in-sample |
| [FX-015](fx015_bug_atr_units_treated_as_r/) | BUG: ATR units treated as R (weekly MR overstated ~3.5x) | DEAD | BUG | FX: GBPCAD, EURCAD, AUDCAD (weekly MR) … | Dukascopy H1 · 3 CAD crosses · 2011-2026 · H1 · 2,534 trades (`results/final_eval_fixed.txt`: line 1) · in-sa… |
| [FX-017](fx017_bug_fade_family_no_swap/) | BUG: fade family never charged swap | DEAD | BUG (+ COST) | FX: the 5 pairs of the first scan | As FX-001 · 5 FX pairs · 2006-2026 · H1 · n not recorded · in-sample |
| [FX-020](fx020_z_score_fade_follow_mega_sweep/) | Z-score fade/follow mega sweep (with BE, TP, partial TP, trailing, re… | DEAD | NOSIG (+ COST, SELECT) | FX: 19 pairs | Dukascopy H1 bid/ask · 19 FX pairs · 2007-2025 · H1 · per-config trade counts in gitignored `sweep_raw.npz` ·… |
| [FX-021](fx021_edge_map_raw_move_vs_cost/) | Edge map: raw move vs worst-case cost (306 signal x horizon cells) | DEAD | COST | FX: 19 pairs | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · e.g. 588.84 signals/yr for the top cell (`mega_sweep/edge_map.o… |
| [FX-023](fx023_grid_basket/) | RSI-triggered grid basket | DEAD | NOSIG (+ COST) | FX: 19 pairs | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · 100-2,500 trades/yr per config (`mega_sweep/score_any.out`: lin… |
| [FX-024](fx024_bug_grid_1r_normalisation/) | BUG: grid 1R normalisation (54 false survivors) | DEAD | BUG | FX: 19 pairs | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · 1,282 trades/yr for the top false survivor (`mega_sweep/score_a… |
| [FX-025](fx025_mega_combo_with_risk_overlays/) | Mega-combo of top picks with risk overlays | DEAD | NOSIG (+ COST) | FX: 19 pairs (weekly MR 19 pairs + nigh… | Dukascopy H1 and M1 · 19 FX pairs · 2007-2025 (score_any) and 2011-2025 (`mega_combo.py`: Y0, Y1) · H1 · n no… |
| [FX-026](fx026_level_map_price_levels/) | Level map: pivots, prior highs/lows, round numbers, swings | DEAD | NOSIG (+ DECAY, POWER) | FX: 19 pairs | Dukascopy H1, IC server time · 19 FX pairs · 2007-2025 · H1 · e.g. 20,231 discovery events for PIV_R1 touch (… |
| [FX-027](fx027_cheaper_cost_would_fix_it/) | "A cheaper broker (cost < 0.5 pip) would fix it" | DEAD | NOSIG | FX: 19 pairs (H1 sweep families) | Dukascopy H1 · 19 FX pairs · 2007-2025 · H1 · top-1% sets of 589 (sweep) and 856 (sweep2) configs (`protocol_… |
| [FX-028](fx028_portfolio_of_small_algos/) | Portfolio of many small algos ("they reach 5%/yr combined") | DEAD | NOSIG (+ COST) | FX: 19 pairs (all four mega-sweep famil… | Dukascopy H1/M1 · 19 FX pairs · 2007-2025 · H1 · 9 check years · selection 2007-16 (in-sample), score 2017-25… |
| [FX-032](fx032_open_search_r2_no_candidate/) | Open search round 2: no candidate in 1,000,000 configs | DEAD | NOSIG (+ SELECT) | FX: 19 pairs (AUDCAD not drawn as a sin… | Dukascopy H1, observed spread + broker swap (PRIOR) · 19 FX pairs · 2007-2025 · H1 · per-config n not stored … |
| [FX-037](fx037_time_map_hour_weekday_neighbours/) | Time map: hour x weekday (A), hourly momentum (B), neighbour-pair lea… | DEAD | NOSIG (+ POWER) | FX: 19 pairs | Dukascopy H1 mid · 19 FX pairs · 2007-2025 · H1 · e.g. 312/468 trades for the best A cell (`protocol_2026-11-… |
| [FX-040](fx040_ict_fvg_ifvg_sweep_mss_killzones/) | ICT rulebook: FVG, IFVG, liquidity sweep, sweep + FVG (MSS), killzones | DEAD | NOSIG (+ COST) | FX: 19 pairs on H1 (judged); 5 pairs on… | Dukascopy H1 mid (19 pairs) and M5 built from M1 (5 pairs) · 2007-2025 · H1 / M5 · e.g. FVG 36,599 / 36,026 H… |
| [FX-041](fx041_poi_zone_reaction_vs_random/) | POI zones (FVG, order block, S/R, supply/demand) react differently fr… | DEAD | NOSIG | FX: 19 pairs | Dukascopy H1, resampled to H4/D/W/M/Y · 19 FX pairs · 2007-2025 · about 1.3M POIs (PROTOCOL_REPORT.md: census… |
| [FX-042](fx042_liquidity_grab_reverses/) | "Liquidity grab reverses" at prior highs/lows and equal highs/lows | DEAD | REVERSED | 19 FX pairs; XAUUSD; 11 crypto (spot, H… | Dukascopy H1 (FX, gold), Binance spot H1 (crypto) · 31 instruments · 2007/2008-2025 (FX, gold), crypto to 202… |
| [FX-046](fx046_intraday_htf_break_confluence/) | Intraday confluence: weekly/daily break as bias, 15-minute entries (C… | DEAD | COST (+ NOSIG) | Gold + 11 crypto (judged); 5 FX pairs (… | Dukascopy raw bi5 gold, Binance spot crypto, Dukascopy M1 FX, all built to M15 · gold 2011-2025, crypto from … |
| [FX-047](fx047_month_end_usd_hedge_flow/) | Month-end USD hedge-rebalancing flow (London 16:00 fix) | SHELVED (power) | POWER | FX: EURUSD, GBPUSD, AUDUSD, NZDUSD, USD… | Dukascopy H1 mid + spread; S&P 500 daily (Yahoo, FRED-checked) · 6 USD pairs · 2007-2025 · H1 · 228 monthly e… |
| [FX-048](fx048_gotobi_tokyo_fix_usdjpy/) | Gotobi-day Tokyo-fix USD buying in USDJPY | SHELVED (power) | POWER | FX: USDJPY (EURJPY, GBPJPY, AUDJPY as h… | Dukascopy H1 mid + spread; `holidays` 0.108 JP calendar · USDJPY · 2007-2025 · H1 · 4,648 JP business days, 1… |
| [FX-049](fx049_jp_us_holiday_overlay/) | JP/US holiday overlay on gotobi days | SHELVED (power) | POWER | FX: USDJPY | `holidays` 0.108 JP + US calendars · USDJPY · 2007-2025 · H1 (noise from power.out) · 53 / 304 / 55 event day… |
| [MB-002](mb002_vendor_g2_gold_day_extreme_fade/) | Vendor-G2 gold day-extreme fade reconstruction | DEAD | NOSIG (+ SELECT) | XAUUSD | IC Markets MT5 ticks · XAUUSD · 2026 (fit before 2026-07-01, test after) · bid/ask ticks · trades per config … |

## days (13)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [FX-006](fx006_daily_momentum_and_breakout/) | Daily-bar momentum and breakout | DEAD | NOSIG (+ SELECT) | FX: GBPCAD, EURAUD, USDCAD, EURCAD, AUD… | Dukascopy H1 built to D1 · 5 FX pairs · 2006-2025 (`results/daily/log`: GBPCAD 4909 days) · D1 · e.g. 849 fit… |
| [FX-009](fx009_malaysian_snr_d1_levels/) | Malaysian SnR (fresh D1 support/resistance rejection) | DEAD | NOSIG (+ POWER) | FX: GBPCAD, EURCAD, AUDCAD, EURAUD, USD… | D1 bars from Dukascopy · gold + 5 FX · ~18-20 years (`results/snr/log2`: XAUUSD 2787 days, GBPCAD 4909) · D1 … |
| [FX-010](fx010_index_weekly_mean_reversion/) | Index weekly mean reversion | DEAD | REVERSED (+ NOSIG) | US equity indices: NDX, DJI, SPX (AGENT… | `data/idx_*.csv` daily closes · NDX, DJI, SPX · period not recorded in a report · D1 · e.g. 2,214 trades for … |
| [FX-016](fx016_bug_swap_sign_inverted/) | BUG: swap sign inverted (CAD-cross shorts credited instead of charged) | DEAD | BUG | FX: GBPCAD, AUDCAD, USDCAD shorts (and … | IC Markets symbol swap specs + Dukascopy H1 · 3 CAD crosses · 2011-2026 · H1 · 2,534 trades · in-sample |
| [FX-031](fx031_open_search_r1_audcad_grid/) | Open search round 1: AUDCAD grid candidate | DEAD | NOSIG (+ STRUCT, POWER) | FX: AUDCAD (search over 19 pairs) | Dukascopy H1, observed spread · 19 FX pairs · 2007-2025 search; AUDCAD 2026-01-01..2026-11-02 holdout · H1 · … |
| [FX-035](fx035_brent_leads_cad/) | Brent oil leads CAD by a day | DEAD | NOSIG (+ COST) | FX: GBPCAD, EURCAD, AUDCAD, NZDCAD, USD… | FRED DCOILBRENTEU + Dukascopy H1 daily closes · 5 CAD pairs · 2008-2025 · daily · 4,689 days (`protocol_2026-… |
| [FX-036](fx036_nasdaq_leads_risk_fx/) | Nasdaq leads risk currencies by a day | DEAD | NOSIG (+ COST) | FX: AUDJPY, EURJPY, GBPJPY, AUDUSD, NZD… | FRED NASDAQCOM + Dukascopy H1 daily closes · 5 risk FX pairs · 2008-2025 · daily · 4,706 days (`protocol_2026… |
| [FX-045](fx045_prior_period_break_continuation/) | Prior-day / prior-week break continuation trades (FX) | DEAD | NOSIG (+ COST) | FX: 19 pairs (judged); gold and crypto … | Dukascopy H1 mid · 19 FX pairs · 2007-2025 · H1 · e.g. 28,791 / 27,319 trades for D time (`protocol_2026-11-0… |
| [FX-PASS](fxpas__crypto_funding_carry/) | Crypto funding carry (long spot, short perpetual) | PASSED-WITH-CAVEATS | none (passed its frozen rules); caveats: DECAY, STRUCT | Crypto: 11 Binance USDT coins, spot + p… | Binance spot + perp M1 closes and 8 h funding · 11 coins · 2020-01 .. 2026-10 (`protocol_2026-11-08/carry_cle… |
| [KS-003](ks003_cross_venue_arb_kalshi_polymarket/) | Cross-venue arbitrage, Kalshi ↔ Polymarket | DEAD | COST | Kalshi and Polymarket binary contracts … | No market data: a fee-arithmetic table · Kalshi + Polymarket binaries · not applicable · not applicable · 4 p… |
| [KS-013](ks013_forecast_vs_market/) | Calibrated weather forecast vs Kalshi bucket prices | DEAD | NOSIG (+ COST) | Kalshi daily-high temperature buckets, … | Kalshi hourly yes_bid/yes_ask candles + Open-Meteo previous-run forecasts + NWS CLI highs · 8 series · settle… |
| [LR-006](lr006_btc_funding_carry_between_venues/) | BTC funding-rate carry between venues | DEAD | COST | BTC/USDT perpetual funding on Binance, … | Public funding-rate history · BTC perps, 3 venues · Binance–Bybit 2025-10-03 .. 2026-10-02 (OKX about 3 month… |
| [MB-003](mb003_myfxbook_pull2_vendor_screen/) | MyFxBook pull #2 screen: copy a long, real, verified vendor system | DEAD for the 24 rejected syst… | SELECT (+ STRUCT, POWER) | Mixed: FX, gold, crypto, indices (vendo… | MyFxBook public pages, daily chart points and trade histories · 53 systems · account lifetimes to 2026-11-06 … |

## weeks (6)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [FX-029](fx029_pockets_regime_switching/) | "Pockets": run each algo only while its own last 12 months were posit… | DEAD | NOSIG (+ SELECT) | FX: 19 pairs (all mega-sweep configs) | Mega-sweep monthly R series · 19 FX pairs · 2007-2025, measured 2017-25 · H1 · 163,206 configs · seen data (p… |
| [FX-030](fx030_slow_cross_asset_trend/) | Slow cross-asset trend (FX + gold + crypto, weekly) | DEAD | NOSIG | 19 FX pairs, XAUUSD, 11 Binance USDT pe… | Dukascopy H1 (FX, gold) and Binance M1 + funding (crypto) · 31 instruments · FX/gold 2007/2008-2025/2026, cry… |
| [FX-033](fx033_fx_carry_from_rate_differentials/) | FX carry from interest-rate differentials | DEAD | NOSIG | FX: 19 pairs | FRED 3-month interbank rates + Dukascopy H1 daily closes · 19 FX pairs · 2008-2025 · daily, weekly stats · 94… |
| [FX-034](fx034_index_and_commodity_trend/) | Index and commodity trend | DEAD | NOSIG | NASDAQ, Nikkei 225, S&P 500, Dow; Brent… | FRED daily closes · 7 series · 2008-01 .. 2026-11 (SP500 and DJIA from 2016-11) · daily, weekly stats · 984 w… |
| [FX-043](fx043_htf_zones_monthly_weekly_sr_ob/) | Higher-timeframe zones: monthly/weekly S/R and order blocks (P, S1, S… | DEAD | NOSIG | 19 FX pairs; XAUUSD; 11 crypto (spot) | Dukascopy H1 (FX, gold), Binance spot M1 to H1 (crypto) · 31 instruments · FX 2007-2025, gold 2008-2025, cryp… |
| [FX-044](fx044_stacked_htf_zones/) | Stacked higher-timeframe zones reinforce each other | DEAD | REVERSED | 19 FX pairs; XAUUSD; 11 crypto (spot) | As FX-043 · 31 instruments · H1 · e.g. 14,198 single and 12,179 stacked-3+ zones (`protocol_2026-11-08/htf_st… |

## not recorded (5)

| ID | Edge | Status | Failure mode | Market | Sample |
|---|---|---|---|---|---|
| [MB-005](mb005_vendor_t1_vendor_record/) | Vendor-T1 vendor track record | DEAD (screen reject) | STRUCT (+ POWER) | not recorded in the screen summary (ven… | MyFxBook public history · instruments not summarised · 2022-04-19..2026-11-06 · per trade · 304 trades · vend… |
| [MB-006](mb006_vendor_g1_m30_vendor_record/) | Vendor-G1-M30 vendor track record | DEAD (screen reject) | SELECT (+ STRUCT, DECAY) | XAUUSD (inferred from the system name; … | MyFxBook public history · gold (inferred) · 2023-02-09..2026-11-04 · per trade · 746 trades · vendor live rec… |
| [MB-007](mb007_vendor_g3_vendor_record/) | Vendor-G3 vendor track record | DEAD (screen reject) | STRUCT (+ SELECT) | Gold (inferred from the system name; no… | MyFxBook public history · gold (inferred) · 2022-03-31..2026-11-06 · per trade · 634 trades · vendor record, … |
| [MB-008](mb008_vendor_c1_vendor_record/) | Vendor-C1 vendor track record | DEAD (screen reject) | STRUCT (+ DECAY, SELECT) | Crypto CFDs (inferred from the system n… | MyFxBook public history · crypto (inferred) · 2023-09-01..2026-11-06 · per trade · 17,047 trades · vendor rec… |
| [MB-009](mb009_vendor_f3_vendor_record/) | Vendor-F3 vendor track record | DEAD (screen reject) | COST (+ SELECT) | not recorded in the screen summary (IC … | MyFxBook public history · instruments not summarised · 2021-12-09..2026-11-06 · per trade (profit column hidd… |

## Metrics, 3D models and LEAN

- `metrics/`: uniform metric battery per family (73 families, partial: scan_1105 families have variant lists only).
- `models3d/`: 154 3D robustness surfaces (Plotly HTML + PNG); tool choice in models3d/TOOLS.md.
- `lean/`: LEAN engine replays, 181 variant runs over 6 strategies. LEAN agrees with our simulator on the sign for 5 of 6; the 02:00 fade flips to negative under LEAN stop fills. Agreement table: [lean/README.md](_engines/lean/README.md).
- `LEAN-V/`: the user LEAN-V engine (long side only), 44 strategies + 5 templates x 21 pairs x 3 cost levels = 3,087 backtests; the robustness check gave 1,008 verdicts, all FAIL (no strategy passes the deflated Sharpe gate on any pair). Limitations and LEAN-V bugs found: [LEAN-V/README.md](_engines/leanv/README.md).
