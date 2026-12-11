import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "ScanBracket"
# scan.py "brk" family has 4,050 configs (scan.py:279-283). Ported: the top 5 by discovery fit_t in
# results/scan_brk.csv (the scan's own ranking statistic; that run predates the swap fix and included XAUUSD).
TOP = [(7, 12, 0.25, 0, 1.0, 2.5, 24), (7, 24, 0.25, 0, 2.0, 2.5, 72), (7, 6, 0.25, 0, 1.0, 2.5, 24),
       (7, 24, 0.25, 0, 2.0, 2.5, 24), (7, 12, 0.25, 0, 1.0, 2.5, 72)]
VARIANTS = []
for cfg in TOP:
    h, L, buf, dr, tp, sl, hold = cfg
    VARIANTS.append(dict(vid=f"h{h}_L{L}_buf{buf}_{'follow' if dr else 'fade'}_tp{tp}_sl{sl}_hold{hold}_obs", cost="obs",
                         src="existing",
                         lean={**C["BASE"], "pairs": C["S5"], "fam": "brk", "hour": str(h), "L": str(L), "buf": str(buf),
                               "dir": str(dr), "tp": str(tp), "sl": str(sl), "hold": str(hold)},
                         ours=("brk", {"pairs": C["S5"], "cfg": repr(cfg)}),
                         note="top-5 fit_t in results/scan_brk.csv"))
