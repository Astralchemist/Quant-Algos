# Multi-asset: failed edges (4)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-014](fx014_satellite_portfolio/) | Satellite portfolio (weekly MR + 02:00 fade + London false-break) | DEAD | COST (+ SELECT) |
| [FX-025](fx025_mega_combo_with_risk_overlays/) | Mega-combo of top picks with risk overlays | DEAD | NOSIG (+ COST) |
| [FX-028](fx028_portfolio_of_small_algos/) | Portfolio of many small algos ("they reach 5%/yr combined") | DEAD | NOSIG (+ COST) |
| [FX-029](fx029_pockets_regime_switching/) | "Pockets": run each algo only while its own last 12 months were positive | DEAD | NOSIG (+ SELECT) |
