import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "session_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
b = V0[1]
for hr in (8, 12, 13, 14):
    h, L, buf, dr, tp, sl, hold = (hr, 24, 0.25, 0, 2.0, 2.5, 72)
    VARIANTS.append(E["sweep"](b, f"hour{hr}", {"hour": str(hr)}, {"cfg": repr((h, L, buf, dr, tp, sl, hold))}, "session hour"))
VARIANTS.append(E["sweep"](b, "follow", {"dir": "1"}, {"cfg": repr((7, 24, 0.25, 1, 2.0, 2.5, 72))}, "follow the break"))
