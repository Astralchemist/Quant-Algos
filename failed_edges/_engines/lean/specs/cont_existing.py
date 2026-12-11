import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "Continuation"
VARIANTS = []
for tf in ("D", "W"):
    for ex in ("time", "2R"):
        VARIANTS.append(dict(vid=f"{tf}_{ex}_obs", cost="obs", src="existing",
                             lean={**C["BASE"], "risk": "0.0002", "pairs": C["FX19"], "tf": tf, "ex": ex},
                             ours=("cont", {"pairs": C["FX19"], "tf": tf, "ex": ex}),
                             note="PREREGISTERED_continuation.md cell"))
