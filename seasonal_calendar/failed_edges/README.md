# Seasonal / calendar: failed edges (6)

Edges in this category that we tested at real costs and that did not survive. Full index of all 92, with the protocol and the engines: [failed_edges/README.md](../../failed_edges/README.md).

| ID | Edge | Status | Failure mode |
|---|---|---|---|
| [FX-001](fx001_0200_time_of_day_fade/) | 02:00 time-of-day fade (H1) | DEAD | COST (+ SELECT, BUG) |
| [FX-005](fx005_day_of_week_seasonality/) | Day-of-week and hour seasonality | DEAD | NOSIG |
| [FX-037](fx037_time_map_hour_weekday_neighbours/) | Time map: hour x weekday (A), hourly momentum (B), neighbour-pair lead (C) | DEAD | NOSIG (+ POWER) |
| [FX-047](fx047_month_end_usd_hedge_flow/) | Month-end USD hedge-rebalancing flow (London 16:00 fix) | SHELVED (power) | POWER |
| [FX-048](fx048_gotobi_tokyo_fix_usdjpy/) | Gotobi-day Tokyo-fix USD buying in USDJPY | SHELVED (power) | POWER |
| [FX-049](fx049_jp_us_holiday_overlay/) | JP/US holiday overlay on gotobi days | SHELVED (power) | POWER |
