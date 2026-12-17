# PRE-REGISTERED: YES-taker-only maker rule (Kalshi daily-high complex)

Frozen 2026-11-06, before any data in `~/kalshi/data2` existed. This file,
`prereg_eval.py`, `01-recorders/rec3.py` and `01-recorders/xsec.py` are hashed in
`prereg.sha256`. Do not edit any of them. If a criterion fails, the rule is
rejected. Do not tune it and do not re-run it with changed thresholds.

## Where the hypothesis came from (already-seen data, NOT evidence)
24h capture 2026-11-05 04:22 → 11-06 04:22 UTC (`~/kalshi/data`), 27,996 trades, 42 markets:
- Markout at 120s by taker side: NO-takers 1.115¢ [0.966, 1.263], YES-takers 0.151¢ [0.030, 0.273].
- Pooled 300s markout 0.497¢ [0.369, 0.626], level with the 0.50¢ half-tick a maker earns.
- The asymmetry was first noticed at the 12:00 UTC checkpoint, so all of that day counts as seen.
- The hour gate "avoid 13–15 UTC" was proposed at 16:00 UTC and failed on the later hours.
  It is **not** part of this pre-registration.

## Rule under test
A maker who is filled **only by YES-takers** earns more than adverse selection
costs. Concretely, the maker rests YES asks (equivalently NO bids) and never
rests YES bids.

## Data (fresh holdout)
- `~/kalshi/data2`, a fresh 72h capture with the frozen recorders, unchanged parameters:
  - `rec3.py 259200 1.0 10 5`
  - `xsec.py 259200 30`
- The same series and the same market-picking logic.
- No interim markout analysis is run on data2. The health check reports counts only.
- Scored once by `prereg_eval.py` after both recorders finish.

## Measurement (identical to leaks2.py)
- Mid = (bb+ba)/2 from the nearest book snapshot within 30s.
- Markout(h) = (mid(t+h) − mid(t)) × 100 in cents, signed in the taker's favour.
  Positive means the maker was adversely selected.
- One observation per trade (unweighted).
- "Event" = ticker without its last leg (city-date), e.g. `KXHIGHNY-26NOV07`.
- 95% CIs are cluster bootstrap over events, 10,000 resamples, seed 20261106.

## Pass criteria (ALL must pass for CONFIRMED)
- **P1 Primary:** YES-taker markout at 300s. n ≥ 2,000 trades, and the upper bound of the
  cluster-bootstrap 95% CI is < 0.50¢.
- **P2 Repeatability:** split the capture into three 24h blocks from the first book
  timestamp. The YES-taker 300s mean is < 0.50¢ in at least 2 of the 3 blocks
  (only blocks with n ≥ 300 count, and at least 2 blocks must qualify).
- **P3 Asymmetry replicates:** mean(NO 300s) − mean(YES 300s) > 0, with the lower bound
  of the cluster-bootstrap 95% CI > 0.
- **P4 Not a price-location artefact:** among trades with mid in [0.35, 0.65), the
  YES-taker 300s mean is < 0.50¢ with n ≥ 300.

The verdict is CONFIRMED only if P1–P4 all pass. Otherwise it is REJECTED.

## Reported but not judged
- 30/60/120s markouts.
- By hour, city and price bucket.
- Contract-weighted means.

## Known limits (stated before the data)
- Markout on all YES-taker prints is not the same as our own fills. Queue position,
  one-sided inventory held to settlement, and fill rate are untested here.
- A CONFIRMED result therefore only earns the next stage: a paper-quote simulation.
  It is not a reason to go live.
- 72h means about 3 weather days, one of them a weekend day.
