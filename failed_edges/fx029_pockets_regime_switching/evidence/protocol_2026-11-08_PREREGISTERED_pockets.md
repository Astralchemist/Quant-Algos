# PRE-REGISTRATION: "pockets" — run each algo only while its own recent record is positive

Frozen 2026-11-08 before the switch was computed on any config. Script: `pockets.py` (sha256 in `pockets.sha256`).
One run.

## Disclosure
The 2017-2025 check years of every config were already seen in `audit.out` and `portfolio.out`, as per-config
summaries and portfolio results. The switch rule below is mechanical: it has no fitted parameter, and the
12-month window is fixed here. Even so, this is a test on seen years, and a PASS would need fresh data
(2026+) before any money is risked.

## Question (user, 2026-11-08)
Does each algo have "pockets" where it works? Can we keep it on in those pockets and cut it when it bleeds?

## Rule (causal: uses only months before the one traded)
For each config and month m, trade in month m only if the sum of the config's monthly R over months m-12 .. m-1
is > 0. Otherwise the month is flat (0 R). The first 12 months are flat.

## Universe and modes
- Universe: all REAL configs of sweep, sweep2, fade and grid.
- Cost modes: data (observed spread only) and prior (worst case) are judged. gross is reported.

## Measured on 2017-2025, per mode
- S = share of configs whose switched 2017-25 total R > 0.
- M = median over configs of the switched 2017-25 mean monthly R.
- D = median over configs of (switched - always-on) 2017-25 mean monthly R.

## Controls
- **Scrambled dates:** permute the month order (the same permutation for all configs, 20 draws, seed 20261108),
  apply the same switch, and compute S.
  - This keeps each config's return distribution but destroys any persistence, so it shows what switching
    does to pure noise.
- **Null:** the same switch on the random-direction twins.

## PASS for a cost mode (all must hold)
1. M > 0.
2. S > the 95th percentile of S under scrambled dates.
3. S(real) > S(null twins).
