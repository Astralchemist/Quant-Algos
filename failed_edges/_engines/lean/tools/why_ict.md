## Strategy notes
- **Trade counts reproduce the source** (FVG 72,625 = 36,599 + 36,026 in `ict.out`).
- **Mean R differs from the source because of cost, not the rule.** The cost line is the h1f-free fallback (Dukascopy hourly median), not the sealed broker table.
- **The stop-fill gap is largest here.**
  - Stops sit at the far side of a 3-bar gap or a sweep high, often only 0.25-1 ATR away. An H1 close beyond the stop is therefore frequent and large in R.
  - Matched stopped trades: LEAN -1.27 to -1.55 R vs ours -1.03 to -1.09 R.
  - This roughly doubles every cell's loss per trade in LEAN.
- **No swap**, because the source charges none.
- **`_fade` variants** trade the opposite side with the mirrored stop, like the source's random-direction twin but always flipped.
