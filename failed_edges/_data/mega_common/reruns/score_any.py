"""Score sweep2 / fade / grid with the frozen rules of sweep.py + steadiness, frequency bands, null compare,
then Part B: mega-combo of top discovery picks across ALL families with risk overlays, graded on 2017-25."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S
OUT = S.OUT
months = pd.period_range("2007-01", periods=S.NMO, freq="M"); yr = months.year.values
disc, chk = yr <= 2016, yr >= 2017
def msk(a, b): return (months >= pd.Period(a, "M")) & (months <= pd.Period(b, "M"))
WINS = {"GFC": msk("2008-09", "2009-03"), "SNB15": msk("2015-01", "2015-09"),
        "COVID": msk("2020-02", "2020-06"), "Rates22": msk("2022-01", "2022-12")}
years = np.unique(yr)
COLS = {"sweep2": ["L", "ez", "xz", "sl", "hold", "be", "tp", "ptp", "trail", "gate", "dir"],
        "fade": ["band", "tp_pips", "sl_pips", "start", "close", "be", "maxdow", "reentry"],
        "grid": ["rsi", "step", "legs", "tpb", "stop", "gate", "hold"]}
FILES = {"sweep2": "sweep2_raw.npz", "fade": "fade_raw.npz", "grid": "grid_raw.npz"}
S.LOOK = [168]; S.P = S.prep(); VOLM = S.vol_months()


def r2(x):
    e = np.cumsum(x, 1); t = np.arange(e.shape[1]); tc = t - t.mean(); ec = e - e.mean(1, keepdims=True)
    num = (ec * tc).sum(1); r = num / np.sqrt((ec ** 2).sum(1) * (tc ** 2).sum() + 1e-12)
    return np.where(num > 0, r ** 2, -r ** 2)


def score(fam):
    z = np.load(OUT / FILES[fam]); MO, NM, CFG, NULL = z["MO"].astype(float), z["NM"].astype(float), z["cfg"], z["null"]
    active = NM.sum(0) > 0                                       # months the family has data (fade: 2007/2011+)
    Y = np.stack([MO[:, yr == y].sum(1) for y in years], 1); ya = np.array([active[yr == y].any() for y in years])
    nd, nc = NM[:, disc].sum(1), NM[:, chk].sum(1)
    f = pd.DataFrame(dict(fam=fam, null=NULL, trades_yr=NM.sum(1) / ya.sum(),
        disc_meanR=MO[:, disc].sum(1) / np.maximum(nd, 1), disc_n=nd, chk_meanR=MO[:, chk].sum(1) / np.maximum(nc, 1),
        chk_n=nc, chk_R_yr=MO[:, chk].sum(1) / 9, all_R_yr=MO.sum(1) / ya.sum(),
        pos_years=(Y[:, ya] > 0).mean(1), worst_year=Y[:, ya].min(1), chk_pos_years=(Y[:, years >= 2017] > 0).mean(1),
        r2_disc=r2(MO[:, disc & active]), r2_chk=r2(MO[:, chk]), vol_months_R=MO[:, VOLM].sum(1)))
    for k, m in WINS.items():
        f[k] = MO[:, m].sum(1)
    f["crisis_ok"] = np.all([(f[k] > 0) | (~active[WINS[k]].any()) for k in WINS], 0)
    for i, c in enumerate(COLS[fam]):
        f[c] = CFG[:, i]
    f["surv"] = (f.disc_meanR > 0) & (f.disc_n >= 100) & f.crisis_ok & (f.vol_months_R > 0) & (f.pos_years >= 0.6)
    f["key"] = [f"{fam}:" + " ".join(f"{c}={v:g}" for c, v in zip(COLS[fam], row)) for row in CFG]
    return f, MO


pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
ALL, MOS = [], {}
for fam in FILES:
    try:
        f, MO = score(fam)
    except FileNotFoundError:
        print(fam, "missing"); continue
    ALL.append(f); MOS[fam] = MO
    print(f"\n================ {fam.upper()} ================")
    for nl, g in f.groupby("null"):
        print(f"{'NULL' if nl else 'REAL'}: configs {len(g)}  disc-positive {(g.disc_meanR>0).sum()}  crisis-ok {g.crisis_ok.sum()}  "
              f"SURVIVE {g.surv.sum()}  positive overall {(g.all_R_yr>0).sum()}  check-positive {(g.chk_meanR>0).sum()}  "
              f"best R/yr {g.all_R_yr.max():.2f}")
    real = f[~f.null]
    f["band"] = pd.cut(f.trades_yr, [0, 25, 100, 250, 1000, 1e9], labels=["<25", "25-100", "100-250", "250-1000", "1000+"])
    t = f.groupby(["band", "null"], observed=True).agg(n=("all_R_yr", "size"), pct_pos=("all_R_yr", lambda x: 100 * (x > 0).mean()),
            best=("all_R_yr", "max"), med_meanR=("disc_meanR", "median")).round(3).unstack("null")
    print("by trades/year (False=REAL, True=NULL):\n" + t.to_string())
    show = ["key", "trades_yr", "disc_meanR", "chk_meanR", "chk_R_yr", "pos_years", "worst_year", "r2_disc", "r2_chk"] + list(WINS)
    if real.surv.any():
        print("SURVIVORS (real), by discovery steadiness:")
        print(real[real.surv].sort_values("r2_disc", ascending=False).head(15)[show].round(3).to_string(index=False))
    print("Top 8 real by discovery meanR with >=100 trades/yr:")
    print(real[real.trades_yr >= 100].sort_values("disc_meanR", ascending=False).head(8)[show].round(3).to_string(index=False))

F = pd.concat(ALL, ignore_index=True); F.to_pickle(OUT / "all_scored.pkl")

# ---------------- Part B: mega combo + overlays, picked on discovery only ----------------
def overlay_stack(m):
    """monthly R -> vol-target (12m trailing sd vs expanding median, clip .25-1.5), equity filter (6m trailing>0), dd brake."""
    s = pd.Series(m)
    sd = s.rolling(12, min_periods=6).std().shift(1); tgt = sd.expanding(min_periods=6).median()
    vt = s * (tgt / sd).clip(0.25, 1.5).fillna(1.0)
    on = (s.rolling(6, min_periods=3).sum().shift(1) > 0).astype(float).fillna(1.0)
    ef = vt * on
    out, eq, pk = [], 0.0, 0.0
    for v in ef.values:
        k = 1.0 if pk - eq < 8 else 0.5 if pk - eq < 16 else 0.25
        out.append(v * k); eq += v * k; pk = max(pk, eq)
    return np.array(out)

def summarize(name, m):
    a = m[chk]; yy = np.array([m[yr == y].sum() for y in years])
    e = np.cumsum(a); dd = (np.maximum.accumulate(e) - e).max()
    return dict(combo=name, chk_R_yr=a.sum() / 9, chk_pos_years=(yy[years >= 2017] > 0).mean(), chk_maxDD_R=dd,
                chk_r2=r2(a[None])[0], **{k: m[v].sum() for k, v in WINS.items()})

rows = []
for nl in (False, True):
    G = F[F.null == nl]
    picks = G[(G.disc_meanR > 0) & (G.disc_n >= 50)].sort_values("disc_meanR", ascending=False)
    for N in (5, 20, 50):
        sel = []
        for fam in FILES:                                       # spread picks across families
            sel += list(picks[picks.fam == fam].head(max(1, N // 3)).index)
        if not sel: continue
        mats = []
        for i in sel:
            fam = F.loc[i, "fam"]; j = i - F.index[F.fam == fam][0]
            m = MOS[fam][j].astype(float); sd = m[disc].std() or 1.0
            mats.append(m / sd)                                # inverse-vol weight from discovery only
        combo = np.mean(mats, 0)
        tag = "NULL" if nl else "REAL"
        rows.append(summarize(f"{tag} top{N} raw", combo))
        rows.append(summarize(f"{tag} top{N} + overlays", overlay_stack(combo)))
print("\n================ MEGA COMBO (picked on 2007-16 only; graded 2017-25; units = combo R) ================")
print(pd.DataFrame(rows).round(3).to_string(index=False))
