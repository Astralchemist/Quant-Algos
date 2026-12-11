# PRE-REGISTRATION: open FX search, ROUND 2

Frozen 2026-11-08, after round 1 (`PREREGISTERED_search.md`, result in `PROTOCOL_REPORT.md`) and before round 2
started. Scripts: `search_r2.py` and `holdout_2026_r2.py`. Their sha256, this file's and the holdout files' are
in `search_r2.sha256`.

## What changed from round 1, and why (decided after round 1's candidate failed)
1. **Signal over structure.**
   - Round 1's candidate was a small-target / huge-stop grid. Its own random-direction twin scored almost as
     well (t 8.62 vs 8.23), so it had no directional signal.
   - Round 2 requires the config to beat its OWN twin. The Newey-West t of the monthly difference
     (real R - twin R) must exceed the Bonferroni bar.
   - The "largest null t" part of the bar is dropped. Structural grids make that number large without any luck
     being involved, and the twin-difference test handles them instead.
2. **Swap charged.**
   - Per night, the cost of the worse side is charged, using the pair's broker swap stored in the data files
     (`swap_long` / `swap_short`, IC Markets figures).
   - Credits are ignored, and Wednesday counts 3 nights (as in the engines).
   - These swap figures are a PRIOR in the protocol's sense: broker numbers I cannot verify against another
     source.
3. **AUDCAD excluded.** It is no longer drawn as a single pair, and it is not in the holdout. Its 2026 bars were
   used in round 1. All-19-pair draws still include it in the 2007-25 search data.

Everything else is unchanged from round 1:
- search space;
- engines Z and G;
- 2007-25 data with observed-spread cost;
- no commission or slippage;
- n >= 200 and both halves (h1, h2) positive;
- batches of 20,000;
- budget of 1,000,000 real configs.

## PASS in the search (after each batch, N = real configs so far)
- bar = one-sided 5% Bonferroni z for N tests.
- n >= 200 and h1 > 0 and h2 > 0 (both with swap).
- Real t > bar.
- t of (real - own twin) monthly difference > bar.
- If any configs pass, the one with the largest difference-t is the single CANDIDATE and the search stops.

## Holdout (ONE shot, `holdout_2026_r2.py`)
- **Pairs:** a single-pair candidate is scored on its own pair. An all-pairs candidate is scored on these 10:
  AUDNZD AUDUSD EURCAD EURCHF EURGBP EURUSD GBPAUD GBPCAD GBPUSD NZDCAD.
- **Costs:** the round-1 cost rule (max of the 2026 bar spread and the 2025 Dukascopy median) plus the same swap
  as the search.
- **PASS:** n_2026 >= 30, mean R/trade > 0, and trade-level t > 1.645.
  - n_2026 < 30 is INCONCLUSIVE.
  - The twin's 2026 result is reported, not judged.
