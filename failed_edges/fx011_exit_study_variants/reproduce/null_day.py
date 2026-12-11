"""Null: random day, same hour and side as the real signal, same exits."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import scan

rng = np.random.default_rng(23)
SYMS = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
D = {}
for s in SYMS:
    d = scan.load(s); scan.prep_rolls(d); D[s] = d
cfg = (168, 2.5, 0.1, 3.5, 36)
E = {}
for s, d in D.items():
    idx, side = scan.make_candidates("mrz", cfg, d)
    E[s] = (d["minute"][idx], d["year"][idx], side)


def sim():
    allr, allyr, alld = [], [], []
    for s, d in D.items():
        mins, yrs, sides = E[s]
        idx = []
        for m, y, sd in zip(mins, yrs, sides):
            cand = np.flatnonzero((d["minute"] == m) & (d["year"] == y) & (np.arange(d["n"]) >= 200))
            idx.append(rng.choice(cand))
        idx = np.array(idx)
        mu = d["rolls"][("sma", 168)]; sd = np.maximum(d["rolls"][("std", 168)], 1e-12)
        zz = (d["c"] - mu) / sd
        ei, xi, ret, g = scan.simulate_z(idx, sides, zz, d["o"], d["h"], d["l"], d["c"],
                                          d["spread"], d["commv"], d["swap_lv"], d["swap_sv"],
                                          d["dow"], d["atr"], 0.1, 3.5, 36, d["pipv"], d["date"])
        allr.append(ret); allyr.append(d["t"][ei].astype("datetime64[Y]").astype(int) + 1970)
        alld.append(d["date"][ei])
    r = np.concatenate(allr); yr = np.concatenate(allyr); dt = np.concatenate(alld)
    o = np.argsort(dt); r, yr, dt = r[o], yr[o], dt[o]
    out = []
    for y0, y1 in [(2006, 2015), (2016, 2020), (2021, 2025)]:
        st = scan.pstats(r, dt, yr, y0, y1)
        out.append(st["t"] if st else 0)
    return out


res = np.array([sim() for _ in range(200)])
np.save(Path(__file__).parent.parent / "results/null_randday.npy", res)
f, v, t = res[:, 0], res[:, 1], res[:, 2]
print("P fit>=1.5", (f >= 1.5).mean(), "val>=.5", (v >= .5).mean(), "test>=.5", (t >= .5).mean(),
      "all", ((f >= 1.5) & (v >= .5) & (t >= .5)).mean())
print("fit p50/95/99", np.percentile(f, [50, 95, 99]))
