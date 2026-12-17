import sys, numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S
from scipy import stats

OUT = S.OUT
z = np.load(OUT / "sweep_raw.npz")
MO, NM, CFG, NULL = z["MO"].astype(float), z["NM"].astype(float), z["cfg"], z["null"]
S.P = S.prep(); VOLM = S.vol_months()
months = pd.period_range("2007-01", periods=S.NMO, freq="M")
yr = months.year.values
disc = yr <= 2016; chk = yr >= 2017
def msk(a, b): return (months >= pd.Period(a, "M")) & (months <= pd.Period(b, "M"))
WINS = {"GFC": msk("2008-09", "2009-03"), "SNB/CNY15": msk("2015-01", "2015-09"),
        "COVID": msk("2020-02", "2020-06"), "Rates22": msk("2022-01", "2022-12")}
years = np.unique(yr)
Y = np.stack([MO[:, yr == y].sum(1) for y in years], 1)


def r2(x):
    e = np.cumsum(x, 1); t = np.arange(e.shape[1])
    tc = t - t.mean(); ec = e - e.mean(1, keepdims=True)
    num = (ec * tc).sum(1); r = num / np.sqrt((ec ** 2).sum(1) * (tc ** 2).sum() + 1e-12)
    return np.where(num > 0, r ** 2, -r ** 2)          # signed: negative slope -> negative


ndisc = NM[:, disc].sum(1); nchk = NM[:, chk].sum(1)
f = pd.DataFrame(dict(null=NULL,
    disc_meanR=MO[:, disc].sum(1) / np.maximum(ndisc, 1), disc_n=ndisc,
    chk_meanR=MO[:, chk].sum(1) / np.maximum(nchk, 1), chk_n=nchk,
    chk_R_yr=MO[:, chk].sum(1) / 9, all_R_yr=MO.sum(1) / 19,
    pos_years=(Y > 0).mean(1), worst_year=Y.min(1),
    chk_pos_years=(Y[:, years >= 2017] > 0).mean(1),
    r2_all=r2(MO), r2_disc=r2(MO[:, disc]), r2_chk=r2(MO[:, chk]),
    vol_months_R=MO[:, VOLM].sum(1)))
for k, m in WINS.items():
    f[k] = MO[:, m].sum(1)
cols = ["L", "ez", "xz", "sl", "hold", "be", "tp", "gate", "dir"]
for i, c in enumerate(cols):
    f[c] = CFG[:, i]
f["S1"] = (f.disc_meanR > 0) & (f.disc_n >= 100)
f["S2"] = np.all([f[k] > 0 for k in WINS], 0)
f["S3"] = f.vol_months_R > 0
f["S4"] = f.pos_years >= 0.6
f["surv"] = f.S1 & f.S2 & f.S3 & f.S4
f.to_pickle(OUT / "sweep_scored.pkl")

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print("worst-case costs, 19 pairs, 2007-2025; discovery 2007-16, check 2017-25\n")
for nl, g in f.groupby("null"):
    tag = "NULL (random direction)" if nl else "REAL"
    print(f"{tag}: configs {len(g)}  S1 {g.S1.sum()}  S1+S2 {(g.S1&g.S2).sum()}  "
          f"S1-3 {(g.S1&g.S2&g.S3).sum()}  ALL {g.surv.sum()}   "
          f"configs positive overall {(g.all_R_yr>0).sum()}  check-positive {(g.chk_meanR>0).sum()}")
    s = g[g.surv]
    if len(s):
        print(f"   survivors on CHECK 2017-25: positive {(s.chk_meanR>0).mean():.0%}, "
              f"median meanR {s.chk_meanR.median():+.3f}, median R/yr {s.chk_R_yr.median():+.1f}, "
              f"median check R2 {s.r2_chk.median():+.2f}")
show = ["L", "ez", "xz", "sl", "hold", "be", "tp", "gate", "dir", "disc_n", "disc_meanR", "chk_n", "chk_meanR",
        "chk_R_yr", "pos_years", "chk_pos_years", "worst_year", "r2_disc", "r2_chk", "GFC", "SNB/CNY15", "COVID", "Rates22", "vol_months_R"]
real = f[~f.null]
print("\nTOP 20 REAL survivors ranked by DISCOVERY steadiness (R2), then their CHECK results:")
print(real[real.surv].sort_values("r2_disc", ascending=False).head(20)[show].round(3).to_string(index=False))
print("\nTOP 10 NULL survivors (pure luck benchmark):")
nul = f[f.null]
print(nul[nul.surv].sort_values("r2_disc", ascending=False).head(10)[show].round(3).to_string(index=False))
print("\nBest 10 REAL by whole-period R2 (hindsight, no rules) vs best NULL:")
print(real.sort_values("r2_all", ascending=False).head(10)[show + ["r2_all", "all_R_yr"]].round(3).to_string(index=False))
print("null best r2_all:", nul.r2_all.max().round(3), " null 99th pct all_R_yr:", nul.all_R_yr.quantile(.99).round(2),
      " real 99th pct all_R_yr:", real.all_R_yr.quantile(.99).round(2))
print("\nby family (real): share of configs positive overall")
print(real.groupby(["dir", "gate"]).apply(lambda g: pd.Series(dict(pos=(g.all_R_yr > 0).mean(),
      best=g.all_R_yr.max(), med=g.all_R_yr.median()))).round(3).to_string())
