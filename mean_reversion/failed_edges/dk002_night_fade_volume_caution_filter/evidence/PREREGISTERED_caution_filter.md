# Pre-registered: volume caution filter variants for the night fade rule

Frozen 2026-11-02, before any result from 2011-2019 has been seen.
Design data: Dukascopy candles 2020-01 .. 2025-12 and IC ticks 2026 only.
Every variant below is frozen and every one is reported on the holdout. No
variant is added, removed or changed after this file is written.

## Base rule (unchanged in all variants)

"A shared": Mon-Thu at 23:00 server, fade the move of the previous 60 min if
|move| >= 3 pips; TP 4 pips, SL 45 pips, flat by 04:00 server.
Main pairs: GBPCAD, EURAUD, USDCAD. Second check, reported separately: EURCAD, AUDCAD.

## Volume measure (all variants)

rel_volume = Dukascopy quote volume (bid+ask) in 22:00-23:00 server divided by
the median of the same measure over the previous 60 nights (min 20), per pair.

## Frozen variants

| id  | caution ON when | caution OFF after                          | while cautious |
|-----|-----------------|--------------------------------------------|----------------|
| V0  | never (no filter, the baseline)                 | -            | -              |
| V1  | rel_volume > 1.7 | immediately (that night only)             | skip           |
| V2  | rel_volume > 2.3 | immediately (that night only)             | skip           |
| V3  | rel_volume > 1.7 | 2 consecutive falls, each below 1.3       | skip           |
| V4  | rel_volume > 1.7 | 2 consecutive falls, each below 1.3       | half size      |
| V5  | rel_volume > 1.7 | 3 consecutive falls, each below 1.3       | skip           |
| V6  | rel_volume > 1.7 | 3 consecutive falls, each below 1.3       | half size      |
| V7  | rel_volume > 2.3 | 2 consecutive falls, each below 1.3       | skip           |
| V8  | rel_volume > 2.3 | 2 consecutive falls, each below 1.3       | half size      |
| V9  | rel_volume > 2.3 | 3 consecutive falls, each below 1.3       | skip           |
| V10 | rel_volume > 2.3 | 3 consecutive falls, each below 1.3       | half size      |

"Fall" = rel_volume lower than the previous night's.

## In-sample results at freeze time (2020-01..2020-05 + 2021..2025, 3 main pairs)

Net pips after ~1.3 pips/trade cost: V0 +78, V1 +390, V2 +326, V3 +406, V4 +242,
V5 +244, V6 +161, V7 +311, V8 +195, V9 +400, V10 +239.
Shifted-flag permutation (2000 circular shifts per pair, clustering preserved):
V9 p = 0.015, V3 p = 0.034 (unadjusted; 10 variants were tried, so these are
not significant after a Holm/Bonferroni correction).

## Holdout and pass criteria

Holdout: 2011-01 .. 2019-12, run once for all variants.
Costs: IC 2026 per-minute spread profile, $7/lot commission, IC swap (sim_candles.py).
Also reported under the stress costs (spread x the worst month's ratio, swap x2).

A variant passes only if ALL hold on the 3 main pairs combined:
1. Net pips after costs higher than V0.
2. Stop-outs per 100 trades lower than V0.
3. Beats V0 under the permutation test with p < 0.05 after a Holm correction
   across the 10 filter variants.
4. Net positive in at least 6 of the 9 holdout years.
5. Still net positive under the stress costs.

Failing variants are dropped, not tuned. If none pass, the volume caution idea
is rejected for this rule.
