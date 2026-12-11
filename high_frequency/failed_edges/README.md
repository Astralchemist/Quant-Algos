# High frequency: failed edges (4)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [LR-001](lr001_void_revisit_entry_gate/) | Liquidity-void revisit entry gate (pre-registered) | DEAD | NOSIG (+ COST, POWER) |
| [LR-004](lr004_taker_momentum_after_pumps/) | Taker momentum after 3σ / 5σ BTC pumps | DEAD | NOSIG (+ COST) |
| [LR-007](lr007_next_interval_ofi_taker_signal/) | Next-interval order-flow imbalance as a taker signal | DEAD | COST |
| [LR-008](lr008_bybit_leads_binance_okx/) | Bybit leading Binance and OKX (lead-lag) | DEAD | DECAY (+ STRUCT) |
