# Variants: Kalshi 24 h maker economics (maker P&L = 0.5c - taker markout)

| id | what changed | source |
|---|---|---|
| all / yes_taker_only / no_taker_only x horizon {30,60,120,300} s | which takers are faded | existing breakdowns (leaks2.py; the PREREGISTERED_yes_side.md rule evaluated on SEEN 24 h data only) |
| mid_{5 buckets}, city_{8}, size_{3} x 4 horizons | leaks2.py breakdowns | existing |
| ex_extremes | drop mids < 0.10 / > 0.90 | new |
| maker fee x {0..3} x 0.0175 p(1-p) | hypothetical maker fee (3D only) | new |
