"""Grid family at three cost levels: zero (gross edge), realistic (IC raw spread, 1x comm, 0.15 pip slip/side,
1x swap cost, no credits), worst-case (as sweep). Real vs random-direction null. EXPLORATORY (seen data)."""
import sys, numpy as np, pandas as pd, multiprocessing as mp
D = "~/failed-edges/reruns/mega_grid"; sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S, families as F, mp_eval as M
S.LOOK = [168]; GP = S.prep(); RAW = {s: M.load(s) for s in M.PAIRS}
import scan; from pathlib import Path; scan.DATA = Path("~/Development/algo-scan/data")
for _s in ("GBPCAD", "EURCAD", "AUDCAD"): RAW[_s] = scan.load(_s)
for s, p in GP.items():
    d = RAW[s]; pip = d["pipv"]
    p["c_worst"], p["s_worst"] = p["cost"], p["swc"]
    p["c_real"] = np.full(len(p["o"]), (d["spread"] + d["commv"] + 0.3) * pip)
    p["s_real"] = max(-d["swap_lv"], -d["swap_sv"], 0.0) * pip
    p["c_zero"] = np.zeros(len(p["o"])); p["s_zero"] = 0.0
    cs = pd.Series(p["c"]); dl = cs.diff()
    up = dl.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-dl.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    p["rsi"] = (100 - 100 / (1 + up / dn.replace(0, np.nan))).fillna(50).values
    yrs = pd.DatetimeIndex(p["t"]).year.values if "t" in p else None
    p["mon"] = p["mon"]
rng = np.random.default_rng(777)
NULL = {s: rng.choice(np.array([-1, 1], np.int64), len(p["o"])) for s, p in GP.items()}
ZERO = {s: np.zeros(len(p["o"]), np.int64) for s, p in GP.items()}
mo_year = pd.period_range("2007-01", periods=S.NMO, freq="M").year.values

def run(job):
    cfg, lvl, null = job; ri, st, lg, tb, sp, g, hd = cfg; lo, hi = F.G_RSI[int(ri)]
    tot = np.zeros(2); n = np.zeros(2)
    for s, p in GP.items():
        e, R = F.grid_sim(p["o"], p["h"], p["l"], p["c"], p["atr"], p["rsi"], p[f"c_{lvl}"], p[f"s_{lvl}"], p["day"],
                          p["dow"], p["gates"][int(g)], lo, hi, st, int(lg), tb, sp, int(hd), (NULL if null else ZERO)[s], p["start"])
        mm = p["mon"][e]; ok = (mm >= 0) & (mm < S.NMO); half = (mo_year[np.clip(mm, 0, S.NMO-1)] >= 2017).astype(int)
        for h in (0, 1):
            sel = ok & (half == h); tot[h] += R[sel].sum(); n[h] += sel.sum()
    return cfg, lvl, null, tot[0], n[0], tot[1], n[1]

if __name__ == "__main__":
    gg = [(ri, st, lg, tb, sp, g, hd) for ri in range(3) for st in F.G_STEP for lg in F.G_LEGS for tb in F.G_TPB
          for sp in F.G_STOP for g in F.G_GATE for hd in F.G_HOLD]
    jobs = [(c, l, nl) for c in gg for l in ("zero", "real", "worst") for nl in (False, True)]
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1))) as pool:
        res = pool.map(run, jobs, chunksize=16)
    f = pd.DataFrame(res, columns=["cfg", "cost", "null", "dR", "dn", "cR", "cn"])
    f["d_mean"] = f.dR / f.dn.clip(lower=1); f["c_mean"] = f.cR / f.cn.clip(lower=1)
    f["tpy"] = (f.dn + f.cn) / 19
    f.to_pickle(f"{D}/grid_costs.pkl")
    out = []
    for (lvl, nl), g in f.groupby(["cost", "null"], sort=False):
        best = g.loc[g.d_mean.idxmax()]
        out.append(dict(cost=lvl, null=nl, median_R_trade=g[["d_mean","c_mean"]].mean(1).median(),
                        pct_pos_both=100*((g.d_mean > 0) & (g.c_mean > 0)).mean(),
                        best_disc_R=best.d_mean, its_chk_R=best.c_mean, its_tpy=best.tpy))
    print(pd.DataFrame(out).round(4).to_string(index=False))
    # top 5 real at realistic cost picked on 2007-16, graded 2017-25
    g = f[(f.cost == "real") & ~f.null].sort_values("d_mean", ascending=False).head(5)
    print("\nTop 5 real @ realistic cost, picked on 2007-16 -> graded 2017-25:")
    print(g[["cfg", "tpy", "d_mean", "c_mean"]].round(4).to_string(index=False))
