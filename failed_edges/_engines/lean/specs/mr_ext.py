import runpy, os
H = os.path.dirname(__file__)
E = runpy.run_path(os.path.join(H, "ext_common.py"))
B = runpy.run_path(os.path.join(H, "mr_existing.py"))
ALGO = B["ALGO"]
V0 = B["VARIANTS"]
VARIANTS = list(V0) + E["stopfill_twins"](V0) + E["cost_twins"](V0[0])
b = [v for v in V0 if v["vid"] == "v1_s3_obs"][0]
for L in (120, 168, 240):
    for zth in (2.0, 2.5, 3.0):
        for hold in (36, 72):
            if (L, zth, hold) == (168, 2.5, 36):
                continue
            cfg = (L, zth, 0.1, 3.5, hold)
            VARIANTS.append(E["sweep"](b, f"s3_L{L}_z{zth}_h{hold}", {"L": str(L), "zth": str(zth), "hold": str(hold)},
                                       {"cfg": repr(cfg)}, "sweep L x entry z x hold, 3 seen pairs"))
for st in (2.5, 5.0):
    VARIANTS.append(E["sweep"](b, f"s3_stop{st}", {"stop-atr": str(st)}, {"cfg": repr((168, 2.5, 0.1, st, 36))}, "stop ATR multiple"))
for ez in (0.0, 0.5):
    VARIANTS.append(E["sweep"](b, f"s3_exitz{ez}", {"exitz": str(ez)}, {"cfg": repr((168, 2.5, ez, 3.5, 36))}, "exit z"))
VARIANTS.append(E["sweep"](b, "s3_follow", {"dir": "follow"}, False, "follow instead of fade (LEAN only)"))
h = [v for v in V0 if v["vid"] == "v1_h16_obs"][0]
VARIANTS.append(E["sweep"](h, "h16_follow", {"dir": "follow"}, False, "follow instead of fade (LEAN only)"))
VARIANTS += E["cost_twins"](h)
