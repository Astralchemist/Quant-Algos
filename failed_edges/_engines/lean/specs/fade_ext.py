import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "fade_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
b = V0[0]
for hr in (0, 1, 3, 4, 22, 23):
    cfg = (hr, 3, 0.5, 2, 0, 2.5, 1.5, 72)
    VARIANTS.append(E["sweep"](b, f"hour{hr}", {"hour": str(hr)}, {"cfg": repr(cfg)}, "entry hour"))
cfg = (2, 3, 0.5, 2, 1, 2.5, 1.5, 72)
VARIANTS.append(E["sweep"](b, "follow", {"dir": "1"}, {"cfg": repr(cfg)}, "follow instead of fade"))
for L in (6, 12):
    VARIANTS.append(E["sweep"](b, f"L{L}", {"L": str(L)}, {"cfg": repr((2, L, 0.5, 2, 0, 2.5, 1.5, 72))}, "lookback"))
for th in (0.75, 1.0):
    VARIANTS.append(E["sweep"](b, f"th{th}", {"th": str(th)}, {"cfg": repr((2, 3, th, 2, 0, 2.5, 1.5, 72))}, "threshold"))
for hold in (8, 24):
    VARIANTS.append(E["sweep"](b, f"hold{hold}", {"hold": str(hold)}, {"cfg": repr((2, 3, 0.5, 2, 0, 2.5, 1.5, hold))}, "max hold"))
for tp in (0.75, 1.5):
    VARIANTS.append(E["sweep"](b, f"tp{tp}", {"tp": str(tp)}, {"cfg": repr((2, 3, 0.5, 2, 0, tp, 1.5, 72))}, "target ATR"))
