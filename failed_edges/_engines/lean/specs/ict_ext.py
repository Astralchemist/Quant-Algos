import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "ict_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
for b in V0:
    VARIANTS.append(E["sweep"](b, b["vid"].replace("_obs", "_fade"), {"dir": "fade"}, False, "opposite side, mirrored stop (LEAN only)"))
b = [v for v in V0 if v["vid"] == "SWEEP_FVG_obs"][0]
for rr in (1, 3):
    VARIANTS.append(E["sweep"](b, f"SWEEP_FVG_{rr}R", {"rr": str(rr)}, False, "target R (LEAN only)"))
for mr in (0.5, 1.0):
    VARIANTS.append(E["sweep"](b, f"SWEEP_FVG_minrisk{mr}", {"min-risk": str(mr)}, False, "min risk in ATR (LEAN only)"))
VARIANTS += E["cost_twins"](b)
