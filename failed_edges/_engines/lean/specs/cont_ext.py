import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "cont_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
for b in V0:
    if b["vid"] in ("D_time_obs", "W_time_obs"):
        t = b["vid"][:1]
        VARIANTS.append(E["sweep"](b, f"{t}_time_fade", {"dir": "fade"}, False, "fade the break (LEAN only)"))
        for sa in (0.25, 1.0):
            VARIANTS.append(E["sweep"](b, f"{t}_time_stop{sa}", {"stop-atr": str(sa)}, False, "stop distance (LEAN only)"))
        for hd in ((12, 48) if t == "D" else (60, 240)):
            VARIANTS.append(E["sweep"](b, f"{t}_time_hold{hd}", {"hold": str(hd)}, False, "hold (LEAN only)"))
for b in V0:
    if b["vid"] in ("D_2R_obs", "W_2R_obs"):
        for rr in (1, 3):
            VARIANTS.append(E["sweep"](b, f"{b['vid'][:1]}_{rr}R", {"rr": str(rr)}, False, "target R (LEAN only)"))
for b in V0:
    if b["vid"] == "W_time_obs":
        VARIANTS += E["cost_twins"](b)
