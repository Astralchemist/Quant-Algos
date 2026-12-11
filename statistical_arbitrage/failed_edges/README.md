# Statistical arbitrage: failed edges (6)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-033](fx033_fx_carry_from_rate_differentials/) | FX carry from interest-rate differentials | DEAD | NOSIG |
| [FX-035](fx035_brent_leads_cad/) | Brent oil leads CAD by a day | DEAD | NOSIG (+ COST) |
| [FX-036](fx036_nasdaq_leads_risk_fx/) | Nasdaq leads risk currencies by a day | DEAD | NOSIG (+ COST) |
| [FX-PAS](fxpas__crypto_funding_carry/) |  Crypto funding carry (long spot, short perpetual) | PASSED-WITH-CAVEATS | none (passed its frozen rules); caveats: DECAY, STRUCT |
| [LR-005](lr005_cross_venue_gap_trading/) | Cross-venue gap trading on BTC perpetuals | DEAD | COST |
| [LR-006](lr006_btc_funding_carry_between_venues/) | BTC funding-rate carry between venues | DEAD | COST |
