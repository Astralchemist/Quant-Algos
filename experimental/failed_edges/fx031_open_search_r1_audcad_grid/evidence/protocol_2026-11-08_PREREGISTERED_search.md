# PRE-REGISTRATION: open-ended FX strategy search ("grid") with an honest stopping rule and a sealed 2026 holdout

Frozen 2026-11-08 before the search started. Scripts: `search.py` (search) and `holdout_2026.py` (one-shot
scoring). The sha256 of both scripts, this file and the sealed holdout files are in `search.sha256`.

## Requested by the user
Run all manner of FX simulations until the search finds a ready algo.

## Sealed holdout
- Data: 2026-01-01 .. 2026-11-02 H1 bars (`data/h1f_*.npz`) for the 11 search pairs that have them:
  AUDCAD AUDNZD AUDUSD EURCAD EURCHF EURGBP EURUSD GBPAUD GBPCAD GBPUSD NZDCAD.
- `search.py` runs with SURR=1. It loads only bars before 2026 and asserts it.
- Disclosure: the 2026 bars of 9 of these pairs were used once, in a cross-instrument check before 2026-11-06
  (`holdout_mp/PREREGISTERED_weekly_mr_multipair.md`). None of them has been used for any rule in this search space.

## Search space (random search, seed 20261108). Each draw is one config.
**Engine Z** (`sweep2.sim`): z-score entry, fade or follow.

| Parameter | Range |
|---|---|
| L | {12, 24, 48, 72, 120, 168, 240, 336, 504, 720, 1000} |
| ez | U[0.8, 4] |
| xz | U[0, 1.5] |
| stop | U[1, 8] ATR |
| hold | int U[6, 500] bars |
| BE, TP, partial TP, trail | each off (p = 0.5) or U-drawn |
| gate | {none, ranging, no-vol-spike} |
| direction | {fade, follow} |

**Engine G** (`families.grid_sim`): RSI-triggered grid basket.

| Parameter | Range |
|---|---|
| RSI lo | U[10, 45], hi = 100 - lo |
| step | U[0.2, 3] ATR |
| legs | int [2, 14] |
| basket TP | U[0.05, 2] ATR x legs |
| stop | U[1.5, 20] ATR |
| gate | {none, ranging, no-vol-spike} |
| hold | int U[12, 600] |

**Universe per draw:** with p = 0.5 all 19 pairs (portfolio), otherwise ONE pair drawn from the 11 holdout pairs.
Engines are drawn with p = 0.5 each.

## Data and costs (search)
- 2007-01 .. 2025-12 H1 bars.
- Cost = observed Dukascopy bid/ask spread per bar (or the measured spread for the CAD pairs). These are the
  `data` cost mode of `sweep.py`.
- Commission, slippage and swap are NOT charged. That is optimistic and known.

## Statistics per config (monthly R, 228 months)
- n = trades.
- t = Newey-West t (lag 3) of the monthly R series.
- h1 / h2 = mean R per trade in 2007-16 and 2017-25.
- Every config is run with a random-direction null twin (same parameters).

## Stopping rule
- Batches of 20,000 real configs plus 20,000 null twins.
- After each batch, with N = all real configs tested so far:
  - bar = max(one-sided 5% Bonferroni z for N tests, the largest null-twin t seen so far).
  - A config PASSES the search if n >= 200, t > bar, h1 > 0 and h2 > 0.
- If any pass, the one with the largest t becomes the single CANDIDATE and the search stops.
- Budget: 1,000,000 real configs. If none passes, the result is "no candidate".

## Holdout (`holdout_2026.py`, run ONCE on the candidate only)
- **Same engine and parameters.** Indicators are warmed up on the pre-2026 bars, and only trades entered on or
  after 2026-01-01 count.
- **Pairs:** a single-pair candidate is scored on its pair. An all-pairs candidate is scored on the 11 holdout pairs.
- **Cost per bar** = max(the bar's spread in `h1f`, the pair's 2025 median Dukascopy spread) x pip. No commission
  or swap, the same as the search.
- **PASS:** n_2026 >= 30, mean R/trade > 0, and trade-level t > 1.645 (one-sided 5%).
- **Outcomes:** n_2026 < 30 is INCONCLUSIVE. FAIL means the candidate is treated as luck.

## What a PASS means
- The candidate is a "ready algo" for paper trading only.
- Commission, slippage and swap must still be added before real money, and it must still pass after them.
