# Prediction markets: failed edges (14)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [KS-001](ks001_orderflow_leak_detection/) | Orderflow leak detection (depth withdrawal before quote moves) | DEAD | NOSIG |
| [KS-002](ks002_trade_quote_lift_as_alpha/) | Trade → quote-move lift as alpha | DEAD | NOSIG (+ STRUCT) |
| [KS-003](ks003_cross_venue_arb_kalshi_polymarket/) | Cross-venue arbitrage, Kalshi ↔ Polymarket | DEAD | COST |
| [KS-004](ks004_taker_routes/) | Taker routes on Kalshi daily-high buckets | DEAD | COST |
| [KS-005](ks005_one_second_round_trip_churn/) | One-second round-trip churn | DEAD | COST |
| [KS-006](ks006_complete_set_minting/) | Complete-set minting (all six buckets as maker) | DEAD | STRUCT |
| [KS-007](ks007_dual_hedge/) | Dual hedge (rest 6 maker bids, take the stragglers) | DEAD | STRUCT (+ COST) |
| [KS-008](ks008_delta_neutral_subsets/) | Delta-neutral subsets (make live buckets, take dead tails) | DEAD | COST |
| [KS-009](ks009_continuous_loop_risk_spreading/) | Continuous-loop risk spreading | DEAD | COST |
| [KS-010](ks010_bucket_sum_taker_arbitrage/) | Bucket-sum taker arbitrage (buy-all / sell-all) | DEAD | COST |
| [KS-011](ks011_hour_of_day_gate/) | Hour-of-day gate ("avoid 13–15 UTC") | DEAD | SELECT (+ DECAY) |
| [KS-012](ks012_yes_no_taker_asymmetry_event_clustering/) | YES/NO taker asymmetry (24 h run, under event clustering) | SHELVED (power) on the 24 h data; the fresh pre-registered test (Study 2) is PENDING and not in this file | POWER (+ SELECT) |
| [KS-013](ks013_forecast_vs_market/) | Calibrated weather forecast vs Kalshi bucket prices | DEAD | NOSIG (+ COST) |
| [KS-014](ks014_size_based_toxicity_filter/) | Size-based toxicity filter (large prints are informed) | DEAD | REVERSED (+ POWER) |
