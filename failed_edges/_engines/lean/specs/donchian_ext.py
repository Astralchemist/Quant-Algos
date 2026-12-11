import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "donchian_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
b = [v for v in V0 if v["vid"] == "L168_buf0.25_fade_obs"][0]
for tp, sl in ((1.5, 1.5), (3.0, 3.0), (6.0, 3.0)):
    VARIANTS.append(E["sweep"](b, f"L168_buf0.25_fade_tp{tp}_sl{sl}", {"tp": str(tp), "sl": str(sl)}, False, "exit grid (LEAN only)"))
for s in ("asia", "london", "ny"):
    VARIANTS.append(E["sweep"](b, f"L168_buf0.25_fade_{s}", {"session": s}, False, "session filter on entry hour (LEAN only)"))
VARIANTS += E["cost_twins"](b)
