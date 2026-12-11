import runpy, os
C = runpy.run_path(os.path.join(os.path.dirname(__file__), "common.py"))
ALGO = "MrWeekly"
VARIANTS = []
for uni, pairs in (("h16", C["H16"]), ("s3", C["S3"])):
    for v, extra, ov in (("v1", {}, {}), ("v2", {"atrpct-min": "0.0012", "zmax": "3.2"}, {"v2": "1"})):
        VARIANTS.append(dict(vid=f"{v}_{uni}_obs", cost="obs", src="existing",
                             lean={**C["BASE"], "pairs": pairs, **extra},
                             ours=("mr", {"pairs": pairs, "t0": "2007-01-01", **ov}),
                             note=f"{v.upper()} {'16 holdout pairs (prereg)' if uni == 'h16' else '3 seen candidate pairs (candidate.md)'}"))
