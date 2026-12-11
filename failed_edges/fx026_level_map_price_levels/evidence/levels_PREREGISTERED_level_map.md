# PRE-REGISTRATION: Stage 1 level edge map

Frozen 2026-11-08, BEFORE the first run. Script: `level_map.py` (sha256 in `prereg.sha256`).
Purpose: decide which price-level building blocks (if any) go into the Stage 2 strategy generator.

## Data
H1 bars, IC server time (NY+7), 19 FX pairs (the 16 holdout pairs + GBPCAD, EURCAD, AUDCAD), 2007-01-01..2025-12-31.
Discovery = 2007-2016, check = 2017-2025. 2026 bars and the new `~/market-data` set are NOT used (reserved for Stage 2's final test).

## Levels (all known before the bar they are tested on: no lookahead)
- PD_H, PD_L: prior server-day high/low. PW_H, PW_L: prior week. PM_H, PM_L: prior month.
- PIV_P, PIV_R1, PIV_S1, PIV_R2, PIV_S2: classic pivots from the prior day's H/L/C.
- D_OPEN: today's first bar open (valid from the 2nd bar). W_OPEN: this week's first bar open.
- RN00_UP/DN: nearest 100-pip round number above/below the previous close. RN50_UP/DN: same for 50 pips.
- SW_H, SW_L: most recent swing high/low (fractal: extreme of 12 bars each side), usable only once confirmed (12 bars later).

## Events (first event per level per server day, per pair)
Approach side s = sign(prev close - level). Touch: bar low <= level <= bar high.
- TOUCH: any touch. Direction "bounce" = s, "through" = -s.
- BREAK: touch AND the close ends on the other side. "follow" = -s, "fade" = s.
- FALSE: touch, price pierces, close back on the approach side. "reverse" = s, "follow" = -s.
Entry at the next bar's open; exit at the close H bars later, H in {1, 4, 12, 24, 72}.

## Measure
x = direction * (exit - entry) / cost, with cost = REALISTIC round trip per pair:
IC raw spread (holdout prereg) + 1x commission + 0.15 pip slippage per side.
edge/cost = mean(x); net = mean(x) - 1 (in cost units); t = mean(x - 1) / sd(x) * sqrt(n). Swap ignored (holds <= 3 days).

## Null (do levels matter?)
The same pipeline on PSEUDO-levels: every level shifted by a random offset, uniform in ±0.5 x the prior server-day range,
drawn once per pair, day and level kind (seed 2026). (Amended before the first run: the draft said 24 x H1 ATR, which
puts pseudo-levels too far away to be touched.) The null's 99th percentile of |edge/cost| across all cells = the noise bar.

## PASS (a block goes on to Stage 2), all must hold
1. Discovery: net > 0 with t >= 3.0, n >= 300.
2. Check: net > 0 (same direction, same H).
3. Discovery edge/cost > the null's 99th percentile of |edge/cost|.
4. Same sign of net in >= 60% of pairs (discovery).

CANDIDATE (allowed into Stage 2, but must earn it there): edge/cost >= 0.5 in BOTH periods and above the null bar in both.
If there are 0 PASS and 0 CANDIDATE: level-based FX on H1 has no usable edge at realistic costs, and Stage 2 is not run on it.
