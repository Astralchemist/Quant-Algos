# Smart Money Concepts (ICT): failed edges (5)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-040](fx040_ict_fvg_ifvg_sweep_mss_killzones/) | ICT rulebook: FVG, IFVG, liquidity sweep, sweep + FVG (MSS), killzones | DEAD | NOSIG (+ COST) |
| [FX-041](fx041_poi_zone_reaction_vs_random/) | POI zones (FVG, order block, S/R, supply/demand) react differently from random | DEAD | NOSIG |
| [FX-042](fx042_liquidity_grab_reverses/) | "Liquidity grab reverses" at prior highs/lows and equal highs/lows | DEAD | REVERSED |
| [FX-043](fx043_htf_zones_monthly_weekly_sr_ob/) | Higher-timeframe zones: monthly/weekly S/R and order blocks (P, S1, S2, S3) | DEAD | NOSIG |
| [FX-044](fx044_stacked_htf_zones/) | Stacked higher-timeframe zones reinforce each other | DEAD | REVERSED |
