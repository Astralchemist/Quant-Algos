import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "ScanBracket"
VARIANTS = []
# scan.py cfg_list("brkall") (scan.py:285-288): L x buf x direction, trail 0; exits tp 3, sl 1.5, hold 168 (scan.py:323-325)
for L in (12, 24, 48, 96, 168):
    for buf in (0.0, 0.25):
        for dr in (0, 1):
            VARIANTS.append(dict(vid=f"L{L}_buf{buf}_{'follow' if dr else 'fade'}_obs", cost="obs", src="existing",
                                 lean={**C["BASE"], "risk": "0.0002", "pairs": C["S5"], "fam": "brkall", "L": str(L), "buf": str(buf), "dir": str(dr)},
                                 ours=("brkall", {"pairs": C["S5"], "cfg": repr((L, buf, dr, 0))}),
                                 note="scan.py brkall grid (all 20 configs)"))
