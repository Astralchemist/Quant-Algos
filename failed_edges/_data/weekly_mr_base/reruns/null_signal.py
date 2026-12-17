"""Nulls for the weekly mean-reversion rule.

mode=side: random day, same hour, side from the real signal (tests timing).
mode=z:    random day, same hour, side = -sign(current z) (unconditional fade).
mode=rand: random day, random side.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import scan

mode = sys.argv[1] if len(sys.argv) > 1 else "z"
rng = np.random.default_rng(31)
SYMS = ["GBPCAD", "EURCAD", "AUDCAD"]
CFG = (168, 2.5, 0.1, 3.5, 36)
D = {}
for s in SYMS:
    d = scan.load(s); scan.prep_rolls(d); D[s] = d
E = {}
for s, d in D.items():
    idx, side = scan.make_candidates("mrz", CFG, d)
    E[s] = (d["minute"][idx], d["year"][idx], side)


def sim():
    allr, allyr, alld = [], [], []
    for s, d in D.items():
        mins, yrs, sides = E[s]
        idx = []
        for m, y in zip(mins, yrs):
            cand = np.flatnonzero((d["minute"] == m) & (d["year"] == y) & (np.arange(d["n"]) >= 200))
            idx.append(rng.choice(cand))
        idx = np.array(idx)
        mu = d["rolls"][("sma", 168)]; sd = np.maximum(d["rolls"][("std", 168)], 1e-12)
        zz = (d["c"] - mu) / sd
        if mode == "z":
            sd_ = (-np.sign(zz[idx - 1])).astype(np.int64)
        elif mode == "rand":
            sd_ = rng.choice(np.array([-1, 1], np.int64), len(idx))
        else:
            sd_ = sides
        ei, xi, ret, g = scan.simulate_z(idx, sd_, zz, d["o"], d["h"], d["l"], d["c"],
                                          d["spread"], d["commv"] + 0.3, d["swap_lv"], d["swap_sv"],
                                          d["dow"], d["atr"], 0.1, 3.5, 36, d["pipv"], d["date"])
        allr.append(ret); allyr.append(d["t"][ei].astype("datetime64[Y]").astype(int) + 1970)
        alld.append(d["date"][ei])
    r = np.concatenate(allr); yr = np.concatenate(allyr); dt = np.concatenate(alld)
    o = np.argsort(dt); r, yr, dt = r[o], yr[o], dt[o]
    out = []
    for y0, y1 in [(2006, 2015), (2016, 2020), (2021, 2025)]:
        st = scan.pstats(r, dt, yr, y0, y1)
        out.append((st["t"] if st else 0, st["mean"] if st else 0))
    return out


res = np.array([sim() for _ in range(100)])
np.save(Path(__file__).parent.parent / f"results/null_{mode}.npy", res)
print(mode, "fit>=1.5", (res[:, 0] >= 1.5).mean(), "mean fit t", res[:, 0].mean(),
      "p95", np.percentile(res[:, 0], 95))
