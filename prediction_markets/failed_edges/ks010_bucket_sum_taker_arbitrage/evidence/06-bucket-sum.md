# Bucket-sum consistency (2026-11-08, discovery window only)

Script: `02-analysis/bucket_sum.py`. Data: data2/xsec.jsonl, 11-06 06:09 -> 11-08 13:14 UTC, 59,382 snapshots of
21 city-date events (6 buckets each, all complete). A full set of buckets pays exactly $1.

- Sum of mids: median 1.020 (a ~2c overround, as expected from the spread).
- BUY-ALL (sum of asks < $1): gross gap in 1.4% of snapshots (up to 4c). After taker fees (0.07 p(1-p)/contract):
  7 snapshots in 3 events, max 0.46c per set, lasting at most ~2 min.
- SELL-ALL (sum of bids > $1): every leg has a bid in only 12% of snapshots; gross gap in 404 of them, 0 after fees.
- Not counted, and all of it makes things worse: fees round UP to 1c per order (6 legs = at least 6c on small orders),
  unknown depth at the quoted price, and legging risk across 6 orders.

**Conclusion: the buckets are priced consistently. There is no taker arbitrage after fees.** Any edge here belongs to
a MAKER (resting bids across buckets that sum to < $1), which is the same adverse-selection question as
PREREGISTERED_yes_side. Next contradiction to test: Kalshi bucket prices vs the NWS/Open-Meteo forecast distribution.
