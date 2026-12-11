"""Calendar overlay JP x US, 2007-2025. Dates and counts ONLY: no returns are read.
Alignment: the Tokyo window on JP date D is 23:00 UTC D-1 .. 01:00 UTC D = NY evening of D-1.
Spot USDJPY settles T+2 on a day that must be a business day in BOTH countries (prior: market convention).
MDE uses the control-day sd 17.06 bp and median cost 0.579 bp from power.out (unconditional, already seen).
Run: python3 overlay_calendar.py > overlay_calendar.out
"""
import calendar, sys
from pathlib import Path
import numpy as np, pandas as pd, holidays
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt_lib as L

wk = pd.date_range("2007-01-04", "2025-12-31", freq="B")
jp = holidays.JP(years=range(2007, 2027)); us = holidays.US(years=range(2007, 2027))
jp_bank = lambda d: d.date() not in jp and not ((d.month == 12 and d.day == 31) or (d.month == 1 and d.day in (2, 3)))
us_bank = lambda d: d.date() not in us
nominal = set()
for y in range(2007, 2026):
    for m in range(1, 13):
        for dom in (5, 10, 15, 20, 25, calendar.monthrange(y, m)[1]):
            nominal.add(pd.Timestamp(y, m, dom))
b = L.jp_business_days(); g = set(L.gotobi_days(b))

df = pd.DataFrame(index=wk)
df["jp_open"] = [jp_bank(d) for d in wk]
df["us_open"] = [us_bank(d) for d in wk]
df["nominal_gotobi"] = df.index.isin(nominal)
df["gotobi"] = df.index.isin(g)
prev = wk - pd.offsets.BDay(1)
df["us_open_prev"] = [us_bank(d) for d in prev]   # NY evening during the Tokyo window

def spot(d):  # T+2 business days in both calendars
    n, x = 0, d
    while n < 2:
        x += pd.Timedelta(days=1)
        if x.dayofweek < 5 and jp_bank(x) and us_bank(x): n += 1
    return x
df["spot_gap"] = [(spot(d) - d).days for d in wk]

print("== Weekdays 2007-2025 by calendar state")
print(pd.crosstab(df.jp_open.map({True: "JP open", False: "JP holiday"}),
                  df.us_open.map({True: "US open", False: "US holiday"}), margins=True))
print("\n== Nominal gotobi dates (5/10/15/20/25/end) falling on weekdays")
nd = df[df.nominal_gotobi]
print(pd.crosstab(nd.jp_open.map({True: "JP open", False: "JP holiday"}),
                  nd.us_open.map({True: "US open", False: "US holiday"}), margins=True))
G = df[df.gotobi]
print("\n== Actual (shifted) gotobi days used by the prereg")
print(f"total {len(G)}; US holiday same date {int((~G.us_open).sum())}; "
      f"US holiday on D-1 (NY side of the window) {int((~G.us_open_prev).sum())}; "
      f"spot date pushed out by a holiday (gap > normal) {int((G.spot_gap > np.where(G.index.dayofweek >= 3, 4, 2)).sum())}")
print(f"JP-holiday weekdays (no Tokyo fix, FX still trades): {int((~df.jp_open).sum())}; "
      f"of which nominal gotobi dates: {int((~nd.jp_open).sum())}")

sd, c, tb = 17.06, 0.579, 2.128 + 0.8416
print("\n== MDE80 for subset comparisons (sd 17.06 bp, cost 0.579 bp)")
for name, n1, n0 in [("all gotobi vs control", 1362, 3286),
                     ("gotobi with US holiday (same date) vs other gotobi", int((~G.us_open).sum()), len(G) - int((~G.us_open).sum())),
                     ("gotobi with spot pushed by holiday vs other gotobi",
                      int((G.spot_gap > np.where(G.index.dayofweek >= 3, 4, 2)).sum()), len(G)),
                     ("JP-holiday nominal gotobi (placebo) vs gotobi", int((~nd.jp_open).sum()), len(G))]:
    if n1 < 2: print(f"{name}: n1={n1}, untestable"); continue
    m = tb * sd * np.sqrt(1 / n1 + 1 / n0)
    print(f"{name:<52} n1 {n1:>5}  MDE {m:5.2f} bp = {m / c:5.1f}x cost")
