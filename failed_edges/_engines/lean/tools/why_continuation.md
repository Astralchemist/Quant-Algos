## Strategy notes
- **Trade counts reproduce the source exactly** (e.g. D time 56,110 = 28,791 + 27,319 in `continuation.out`).
- **Mean R differs from the source because of cost, not the rule.**
  - The source charged the sealed broker h1f hourly-median spread for 10 pairs.
  - Here every pair uses the Dukascopy hourly-median fallback (`continuation.py:31,38`), because h1f files are not loaded.
- **LEAN entry reference.** Risk and target are measured from the signal bar's mid close, not the next open, which LEAN cannot know when the order is sent.
- **Swap is the worse side's cost every night**, credits ignored (`continuation.py:39`). That figure is a PRIOR.
- **LEAN-only sweeps** (stop distance, hold, target R, fade) have no source-simulator twin.
