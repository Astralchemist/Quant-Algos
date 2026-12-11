import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "ScanBracket"
VARIANTS = []
# REPORT.md:71-72: "at 02:00 server, fade the previous 3-hour move if it exceeded 0.5 ATR, TP 2.5 ATR, SL 1.5-2.5 ATR,
# max hold 72 h" (4 survivors; the exact 4 tuples were not saved). small_account.py:23 uses mx=2, sl=1.5.
# The {mx 0,2,3} x {sl 1.5,2.5} grid below contains every tuple matching that description.
for mx in (2, 0, 3):
    for sl in (1.5, 2.5):
        cfg = (2, 3, 0.5, mx, 0, 2.5, sl, 72)
        VARIANTS.append(dict(vid=f"mx{mx}_sl{sl}_obs", cost="obs", src="existing",
                             lean={**C["BASE"], "pairs": C["S5"], "fam": "fade", "hour": "2", "L": "3", "th": "0.5",
                                   "mx": str(mx), "dir": "0", "tp": "2.5", "sl": str(sl), "hold": "72"},
                             ours=("fade", {"pairs": C["S5"], "cfg": repr(cfg)}),
                             note="small_account.py:23 candidate" if (mx, sl) == (2, 1.5) else "REPORT.md survivor description"))
