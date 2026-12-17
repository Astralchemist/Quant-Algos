# 7-day capture: discovery / holdout split (frozen before any data)

Frozen 2026-11-06 06:09 UTC, before ~/kalshi/data2 had any rows.

- Data: ~/kalshi/data2, recorded by the frozen recorders 01-recorders/rec3.py and xsec.py
  (hashes in capture7d.sha256) with "rec3.py 604800 1.0 10 5" and "xsec.py 604800 30".
- T0 = the first book timestamp in data2/books.jsonl.
- DISCOVERY = trades with ts in [T0, T0 + 4 x 86400). Free to explore.
- HOLDOUT = trades with ts in [T0 + 4 x 86400, end]. SEALED.
  - Nothing may compute markout or any outcome on the holdout until a rule is
    written up as a PREREGISTERED_*.md file and hashed together with its scoring script.
  - The holdout is scored once, and failing rules are dropped, not tuned.
- Confidence intervals must be cluster bootstrap by event (city-date ticker prefix),
  never per-trade iid. Only 18 events per day: the 2026-11-06 lesson.
- While the capture runs, the health check reports counts only, never markout.
- The old 2026-11-05 data (~/kalshi/data) may be used for discovery too. It is seen data.
