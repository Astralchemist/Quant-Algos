import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "Ict"
VARIANTS = [dict(vid=f"{cell}_obs", cost="obs", src="existing",
                 lean={**C["BASE"], "risk": "0.0001", "pairs": C["FX19"], "cell": cell},
                 ours=("ict", {"pairs": C["FX19"], "cell": cell}), note="PREREGISTERED_ict.md Track 1 cell")
            for cell in ("FVG", "FVG_KZ", "IFVG", "IFVG_KZ", "SWEEP", "SWEEP_FVG")]
