# Addendum 1 to PREREGISTERED_caution_filter.md

Added 2026-11-02, before any 2011-2019 holdout data was downloaded or seen
(GBPCAD files for 2011-2019 at the time of writing: 0). It adds a criterion
from the user; it does not change any variant or existing criterion.

## Criterion 6: worst calendar year (user requirement)

Monthly drawdowns are acceptable; a losing year is not, beyond a small amount.
Each variant is sized so its maximum drawdown over the holdout equals 3 % of the
account (as in sim_candles.py). At that size:

- Target: no calendar year worse than -1.2 % of the account.
- Hard limit: no calendar year worse than -1.9 %. A variant with any year below
  -1.9 % FAILS even if criteria 1-5 pass.
- Between -1.2 % and -1.9 %: reported as "marginal", not a pass.

Also reported per variant: worst month and number of losing months (informative only).
