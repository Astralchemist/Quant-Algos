# Experimental: failed edges (4)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-018](fx018_m1_pattern_atlas/) | M1 pattern atlas (SEASON, MOVE, BREAK, VOLX, GAP, TRI) | DEAD | COST (+ SELECT) |
| [FX-021](fx021_edge_map_raw_move_vs_cost/) | Edge map: raw move vs worst-case cost (306 signal x horizon cells) | DEAD | COST |
| [FX-031](fx031_open_search_r1_audcad_grid/) | Open search round 1: AUDCAD grid candidate | DEAD | NOSIG (+ STRUCT, POWER) |
| [FX-032](fx032_open_search_r2_no_candidate/) | Open search round 2: no candidate in 1,000,000 configs | DEAD | NOSIG (+ SELECT) |
