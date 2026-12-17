"""Night-fade variant grid on Dukascopy M1 2006-2025 (duka #6 cost variants, #11 books, + EXPLORATORY grid).

usage: python nf_grid.py validate | grid [N_SAMPLE]
Outputs (this dir): validate.out, grid_cfg.csv, grid_mo.npy (cfg x pair x month x [n, gross, spread, comm, swap]),
trades_base/*.csv for selected configs.
"""
import sys, time, itertools, json
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import nf_engine as E

HERE = Path(__file__).parent
PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
MONTHS = pd.period_range("2006-01", "2025-12", freq="M")
X4 = 24 * 60 + 240
XR = 23 * 60 + 58
BASE = dict(entry_h=23, lb=60, mn=3, mx=0, tp=4, sl=45, exit_off=X4, dirn=1, etype=0, elim=0.0, be=0.0)

# existing variants from the sources
EXISTING = {
    "A_shared": dict(BASE),
    "B_GBPCAD": dict(BASE, lb=60, mn=5, tp=6, sl=45),
    "B_EURAUD": dict(BASE, lb=60, mn=3, mx=20, tp=3, sl=45),
    "B_USDCAD": dict(BASE, lb=30, mn=3, tp=6, sl=30, exit_off=24 * 60 + 120),
    "ICM_23h": dict(BASE, lb=15, mn=3, tp=5, sl=250),
    "X4-M": dict(BASE), "X4-L2": dict(BASE, etype=1, elim=0.2), "X4-L5": dict(BASE, etype=1, elim=0.5),
    "XR-M": dict(BASE, exit_off=XR), "XR-L2": dict(BASE, exit_off=XR, etype=1, elim=0.2),
    "XR-L5": dict(BASE, exit_off=XR, etype=1, elim=0.5),
}
SPACE = dict(lb=[15, 30, 60, 90, 120], mn=[2, 3, 5, 8], mx=[0, 20], tp=[2, 3, 4, 6, 8], sl=[15, 30, 45, 60, 250],
             exit_off=[XR, 24 * 60 + 120, X4, 24 * 60 + 360, 24 * 60 + 480], dirn=[1, -1],
             entry=[(0, 0.0), (1, 0.2), (1, 0.5), (2, 0.5)], entry_h=[22, 23], be=[0.0, 2.0])
FULL_SIZE = int(np.prod([len(v) for v in SPACE.values()]))


def cfg_from(d, smult=1.0):
    return dict(d, smult=smult)


def configs(n_sample):
    rows = []
    for k, d in EXISTING.items():
        rows.append(dict(id=k, source="existing", **cfg_from(d)))
    # structured slices
    for lb, mn in itertools.product(SPACE["lb"], SPACE["mn"]):
        rows.append(dict(id=f"S1_lb{lb}_mn{mn}", source="new slice LBxMN", **cfg_from(dict(BASE, lb=lb, mn=mn))))
    for tp, sl in itertools.product(SPACE["tp"], SPACE["sl"]):
        rows.append(dict(id=f"S2_tp{tp}_sl{sl}", source="new slice TPxSL", **cfg_from(dict(BASE, tp=tp, sl=sl))))
    for sm, tp in itertools.product([0.0, 0.5, 1.0, 1.5, 2.0, 3.0], SPACE["tp"]):
        rows.append(dict(id=f"S3_spread{sm}_tp{tp}", source="new slice spread-mult x TP", **cfg_from(dict(BASE, tp=tp), sm)))
    for ex, d in itertools.product(SPACE["exit_off"], [1, -1]):
        rows.append(dict(id=f"S4_exit{ex}_dir{d}", source="new slice exit x direction", **cfg_from(dict(BASE, exit_off=ex, dirn=d))))
    for (et, el), eh in itertools.product(SPACE["entry"], SPACE["entry_h"]):
        rows.append(dict(id=f"S5_entry{et}_{el}_h{eh}", source="new slice entry type x hour", **cfg_from(dict(BASE, etype=et, elim=el, entry_h=eh))))
    for be in [1.0, 2.0, 3.0]:
        rows.append(dict(id=f"S6_be{be}", source="new break-even", **cfg_from(dict(BASE, be=be))))
    rng = np.random.default_rng(2026)
    keys = list(SPACE)
    for i in range(n_sample):
        d = {k: SPACE[k][rng.integers(len(SPACE[k]))] for k in keys}
        et, el = d.pop("entry")
        d.update(etype=et, elim=el)
        rows.append(dict(id=f"R{i:05d}", source=f"new random sample ({n_sample} of {FULL_SIZE})", **cfg_from(d)))
    return pd.DataFrame(rows)


def monthly_block(df):
    mi = df["exit_time"].dt.to_period("M")
    idx = MONTHS.get_indexer(mi)
    ok = idx >= 0
    out = np.zeros((len(MONTHS), 5), np.float32)
    sl = df["r_net"] / df["net_pips"].replace(0, np.nan)  # 1/sl
    for col, j in (("n", 0), ("r_gross", 1), ("cost_spread_r", 2), ("cost_comm_r", 3), ("cost_swap_r", 4)):
        v = np.ones(len(df)) if col == "n" else df[col].to_numpy()
        np.add.at(out[:, j], idx[ok], v[ok])
    return out


def run_cfg(P, c):
    kw = {k: c[k] for k in ["entry_h", "lb", "mn", "mx", "tp", "sl", "exit_off", "dirn", "etype", "elim", "be", "smult"]}
    kw["entry_h"] = int(kw["entry_h"]); kw["dirn"] = int(kw["dirn"]); kw["etype"] = int(kw["etype"])
    for k in ["lb", "exit_off"]:
        kw[k] = int(kw[k])
    for k in ["mn", "mx", "tp", "sl", "elim", "be", "smult"]:
        kw[k] = float(kw[k])
    return E.run(P, **kw)


def validate():
    sp = E.specs()
    lines = []
    tr = {}
    for s in ["GBPCAD", "EURAUD", "USDCAD"]:
        P = E.Pair(s, sp)
        for k in ["A_shared", "X4-M", "X4-L2", "X4-L5", "XR-M", "XR-L2", "XR-L5", f"B_{s}"]:
            d = run_cfg(P, cfg_from(EXISTING[k]))
            tr.setdefault(k, []).append(d)
        del P
    out = []
    for k, parts in tr.items():
        d = pd.concat(parts)
        for lo, hi, lab in [("2006-01-01", "2010-12-31", "holdout"), ("2011-01-01", "2025-12-31", "seen"),
                            ("2006-01-01", "2025-12-31", "all")]:
            m = (d["night"] >= lo) & (d["night"] <= hi)
            x = d[m]
            for comm in ([7.0, 5.0, 3.5] if k.startswith("X") else [7.0]):
                net = x["pips_net_spread"] + x["swap_pips"] - x["comm_pips"] * comm / 7.0
                out.append(dict(variant=k, window=lab, comm=comm, trades=len(x), pips_per_trade=net.mean(),
                                net_pips=net.sum(), pos_years=int((net.groupby(x["night"].dt.year).sum() > 0).sum()),
                                n_years=int(x["night"].dt.year.nunique())))
    res = pd.DataFrame(out)
    res.to_csv(HERE / "validate.csv", index=False)
    print(res.to_string())
    Path(HERE / "trades_base").mkdir(exist_ok=True)
    for k in ["A_shared", "X4-M", "XR-M"] + [f"B_{s}" for s in ["GBPCAD", "EURAUD", "USDCAD"]]:
        pd.concat(tr[k]).to_csv(HERE / "trades_base" / f"{k}.csv", index=False)


def grid(n_sample):
    sp = E.specs()
    C = configs(n_sample)
    C.to_csv(HERE / "grid_cfg.csv", index=False)
    MO = np.zeros((len(C), len(PAIRS), len(MONTHS), 5), np.float32)
    keep = {"A_shared", "S3_spread0.0_tp4", "S4_exit1680_dir-1"}
    t0 = time.time()
    for pi, s in enumerate(PAIRS):
        P = E.Pair(s, sp)
        for ci, c in C.iterrows():
            d = run_cfg(P, c)
            if len(d):
                MO[ci, pi] = monthly_block(d)
            if c["id"] in keep or c["id"].startswith("S2_") or c["id"].startswith("S1_"):
                Path(HERE / "trades_grid").mkdir(exist_ok=True)
                d.to_csv(HERE / "trades_grid" / f"{c['id']}_{s}.csv.gz", index=False)
            if ci % 500 == 0:
                print(s, ci, f"{time.time() - t0:.0f}s", flush=True)
        del P
        np.save(HERE / "grid_mo.npy", MO)
    print("done", f"{time.time() - t0:.0f}s", "configs", len(C), "full space", FULL_SIZE)


if __name__ == "__main__":
    if sys.argv[1] == "validate":
        validate()
    else:
        grid(int(sys.argv[2]) if len(sys.argv) > 2 else 3000)
