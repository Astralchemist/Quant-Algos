# Pre-registered (second set): Vendor-G1 burst breakout with the vendor-style exit

Frozen 2026-11-03, while the 2023-2024 gold data was downloading and BEFORE any
evaluation of it (no result from 2023-2024 had been computed). Companion to
PREREGISTERED_Vendor-G1.md: the same entry rule, a different exit.

Exit evidence (vendor trades 2025-01..2026-10, discovery period only): all 30
losses are exactly -$2.40, 19 % of trades close at exactly $0.00, and wins run
from +$0.10 to +$10 with no fixed level. That points to a fixed stop, a move to
break-even, and a trailing stop.

## Entry: identical to PREREGISTERED_Vendor-G1.md

X in {1.5, 2.0, 2.5} $ over 10 s, P in {0, 15} min, Mon-Thu 08-18 server, one
per side per day, 250 ms latency, Dukascopy mid +/- the IC gold half spread, $8/lot.

## Exit E3 (the only exit in this set), profit measured per oz on the closing side

- Initial stop: -2.40.
- Once the peak profit reaches +0.30: stop moves to +0.05 (break-even plus costs).
- Once the peak profit reaches +0.60: stop trails at peak - 0.40 (never lowered).
- Max hold 20 minutes, then close at market.
- Fill at the first tick at or below the stop (that tick's price, not the stop level).

## Variants: 3 x 2 = 6, all reported. Pass criteria: the same five as
PREREGISTERED_Vendor-G1.md, with the Holm correction across these 6.
