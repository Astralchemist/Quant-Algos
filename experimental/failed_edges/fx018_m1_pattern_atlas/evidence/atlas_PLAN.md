# Pattern atlas: is there short-horizon edge after IC costs? (fixed 2026-11-06, before running)

Data: Dukascopy M1 bid/ask, GBPCAD EURAUD USDCAD EURCAD AUDCAD, server time.
Costs per round trip: IC 2026 median spread for the entry and exit minute (avg) +
$7/lot commission (~0.98 pip) + 0.3 pip slippage. Swap ignored (holds <= 4 h, and
events are skipped if the hold crosses 00:00 server).

Splits (fixed): DISCOVERY 2011-2018, VALIDATION 2019-2022, TEST 2023-2025.
Horizons: 5, 15, 60, 240 minutes. Entry next-minute open, exit close at t+h.
Events thinned so trades on one pair/pattern never overlap.

Families (direction both ways = 2 tests each):
- SEASON: per pair, each 15-min slot of the day x horizon (long/short).
- MOVE: |L-min return| >= k sigma (L 5/15/60/240, k 2/3/4) x session x horizon, fade/follow.
- BREAK: close crosses prior N-hour high/low (N 4/8/24) x session x horizon, fade/follow.
- VOLX: last-15-min range >= k x its 1-day median (k 2/3/4) x horizon, fade/follow of the 15-min move.
- GAP: week-open gap >= k sigma (k 1/2/3) x horizon, fade/follow.
- TRI: EURAUD vs EURCAD/AUDCAD synthetic, deviation z >= k (2/3/4) x horizon, fade.

Gates:
- DISCOVERY: net mean > 0, day-clustered t >= 3.0, >= 200 trades,
  pooled families also net-positive on >= 3 of 5 pairs.
- VALIDATION: net mean > 0 and t >= 1.5.
- TEST: net mean > 0 and t >= 1.0.
Expected false discoveries at t>=3 one-sided: ~0.13% of tests.
Also reported: gross edge vs cost by family and horizon (where edge exists but costs eat it).
Seen-data caveat: these pair-years were used before for Vendor-F1/ICM night fades and H1 weekly MR;
new families here are untested on them, but night-fade-like SEASON/MOVE hits are rediscoveries.
