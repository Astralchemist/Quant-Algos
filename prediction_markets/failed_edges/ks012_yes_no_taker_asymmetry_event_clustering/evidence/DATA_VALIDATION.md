# Data validation: Kalshi datasets

Re-run: `python3 -I tools/validate_data.py` (add `--nohash` to skip sha256). It rewrites `DATA_MANIFEST.tsv`, one row
per dataset: path, frozen/live, bytes, rows, first/last timestamp, sha256 for frozen files, and the check results.

The script is **safe on sealed data**. For `data2/` (holdout) and `forecast/candles/` it reports only structure, counts
and timestamps. It never computes markout, P&L, or prices against outcomes or forecasts.

## What each check does
| Dataset | Checks |
|---|---|
| `data/`, `data2/` books / xsec / trades | every line parses as JSON; first and last timestamp; largest gap between timestamps; distinct tickers; duplicate trade ids |
| `*.deadline` | the recorder's planned end time |
| `forecast/events.jsonl` | count per series, duplicate events, how many still carry their nested buckets |
| `forecast/candles/` | coverage against the 2025-09-01..2026-11-07 events; empty candle sets; events that do not settle exactly one YES bucket |
| `forecast/fcst/*.json` | hourly rows, date span, null count per lead |
| `forecast/cli/*.json` | days per station-year with a numeric high |
| pre-registration | `sha256` of every file listed in `06-prereg/capture7d.sha256` and `forecast/prereg.sha256` |

## Findings, 2026-11-08 19:38 UTC run
| # | Finding | Impact |
|---|---|---|
| V1 | All 5 pre-registration hashes match (recorders, 7-day split, forecast prereg, compare.py) | none: the frozen files are unchanged |
| V2 | `data/` (the 11-05 capture) has a 318-minute gap 11-06 04:22→09:40, then about 20 min of extra rows. `rec3.log` shows the 24h run finished, then a resumed run started at 09:40 with a 162.7h deadline (RUNS #6) | Low. The extra rows came after the analyses on this data. Anyone re-running on `data/` should cut at 11-06 04:22:10 to reproduce the 11-05 numbers |
| V3 | `data/trades.jsonl` starts 2026-11-03 15:02: the trade history backfilled when each market was first polled. The 707-min gap is that backfill plus V2 | none. Markout only uses trades that have a book within 30s |
| V4 | `data2/` (live): 0 bad lines, 0 duplicate trade ids, largest book gap 7s, largest xsec gap 43s | Healthy. Trades start 11-05 17:46 (backfill again). The T0 cut uses books, so the split is unaffected |
| V5 | `forecast/events.jsonl` has nested buckets/results for only 542 of 7,862 events (the most recent ones). Older events are archived | none for scoring: `compare.py` reads buckets and results from `candles/*.json` (historical tier), not events.jsonl |
| V6 | `KXHIGHMIA-26APR11` settled as `scalar` (2 buckets "scalar", the rest "no"), with no single YES | `compare.py` drops it (`no_single_winner`). One event out of 2,986 |
| V7 | Forecast nulls: 492 (lead 1) and 516 (lead 2) hourly values missing for AUS, CHI, MIA, NY; none for ATL, BOS, DAL, LAX. AUS and LAX forecasts end 11-06, so their 11-07 events have no forecast | `compare.py` only uses days with all 24 hours, so incomplete days are skipped, not filled |
| V8 | CLI: a few days a year have no numeric high (e.g. KMIA 2025: 360 of 363) | Calibration windows lose a handful of days. The ≥60-day rule is unaffected |
| V9 | `06-prereg/PREREGISTERED_yes_side.md` says that file and `prereg_eval.py` are hashed in `06-prereg/prereg.sha256`, **which does not exist**. `capture7d.sha256` covers only the recorders and the split | **Integrity gap.** The YES-side rule and its scoring script were never hash-frozen. Git commit `Initial import` (11-08) is now the earliest tamper-evident record of them. Before scoring, compare them with that commit |
| V10 | `PREREGISTERED_yes_side.md` specifies a 72h capture (`259200`); the units run 7 days (`604800`), per `CAPTURE_7D_SPLIT.md` (which is hashed) | Already planned for: `deploy/capture_done.sh` requires an addendum that scores only the holdout window |
| V11 | Candles: 2,801 of 2,986 in-window events downloaded so far, 0 empty sets, 0 unreadable | Re-run after the download finishes. The expectation is 2,986 with 0 missing |
