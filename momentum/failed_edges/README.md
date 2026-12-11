# Momentum: failed edges (9)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [DK-004](dk004_vendor_g1_burst_breakout/) | Vendor-G1 burst breakout (fixed TP exits E1/E2) | DEAD | COST (+ NOSIG) |
| [DK-005](dk005_vendor_g1_burst_trailing_exit/) | Vendor-G1 burst breakout with vendor-style trailing exit (E3) | DEAD | COST (+ NOSIG) |
| [DK-006](dk006_gold_burst_breakout_v2_wide_targets/) | Gold burst breakout v2 (wide targets, minutes-long holds) | DEAD | REVERSED (+ COST) |
| [FX-006](fx006_daily_momentum_and_breakout/) | Daily-bar momentum and breakout | DEAD | NOSIG (+ SELECT) |
| [FX-008](fx008_rsi_stoch_m5_rebate_ea/) | RSI + stochastic M5 "rebate farming" EA | DEAD | NOSIG (+ COST, BUG) |
| [FX-045](fx045_prior_period_break_continuation/) | Prior-day / prior-week break continuation trades (FX) | DEAD | NOSIG (+ COST) |
| [FX-046](fx046_intraday_htf_break_confluence/) | Intraday confluence: weekly/daily break as bias, 15-minute entries (C1-C4) | DEAD | COST (+ NOSIG) |
| [MB-001](mb001_vendor_g1_breakout_reconstruction_ic_ticks/) | Vendor-G1 breakout reconstruction on IC gold ticks | DEAD | SELECT (+ COST) |
| [MB-006](mb006_vendor_g1_m30_vendor_record/) | Vendor-G1-M30 vendor track record | DEAD (screen reject) | SELECT (+ STRUCT, DECAY) |
