"""Protocol audit of the FX sweeps (finance-analysis-protocol, 2026-11-08). Deterministic; re-run:
    cd ~/Development/algo-scan/protocol_2026-11-08 && PYTHONPATH=../holdout_mp:../code SURR=1 python3 audit.py > audit.out

Inputs (all produced by run_all.sh from the data files; nothing typed in from memory):
    <mode>/{sweep,sweep2,fade,grid}_raw.npz  for mode in prior | data | gross
    MO[cfg, month] = sum of trade R closed that month; NM = trade count; null = random-direction twin.
Alignment rule: a trade is booked in the month of its EXIT bar (as in sweep.py); months 2007-01 .. 2025-12, server time.
Frozen survival rule (score_any.py, unchanged): disc meanR > 0, disc n >= 100, every crisis window > 0,
    top-20% volatility months R > 0, >= 60% positive years.
"""
import sys, numpy as np, pandas as pd
from pathlib import Path
from scipy import stats
sys.path.insert(0, "~/failed-edges/reruns/mega_common"); sys.path.insert(1, str(Path(__file__).resolve().parent))  # failed-edges copy
import sweep as S

H = Path("~/Development/algo-scan/protocol_2026-11-08")  # failed-edges copy: read stored raws (read-only)
OLD = Path("~/Development/algo-scan/mega_sweep")
FAMS = {"sweep": "sweep_raw.npz", "sweep2": "sweep2_raw.npz", "fade": "fade_raw.npz", "grid": "grid_raw.npz"}
months = pd.period_range("2007-01", periods=S.NMO, freq="M"); yr = months.year.values; years = np.unique(yr)
def msk(a, b): return (months >= pd.Period(a, "M")) & (months <= pd.Period(b, "M"))
# crisis windows: dates are a PRIOR (chosen from general market history, not from these data rows)
WINS = [msk("2008-09", "2009-03"), msk("2015-01", "2015-09"), msk("2020-02", "2020-06"), msk("2022-01", "2022-12")]
S.LOOK = [168]; S.P = S.prep(); VOLM = S.vol_months()
rng = np.random.default_rng(20261108)
NWLAG = 3


def load(mode, fam, root=H):
    p = (root / mode / FAMS[fam]) if root == H else (root / FAMS[fam])
    if not p.exists(): return None
    z = np.load(p)
    return z["MO"].astype(float), z["NM"].astype(float), z["cfg"], z["null"].astype(bool)


def surv(MO, NM, split=2016, posy=0.6, crisis=True):
    active = NM.sum(0) > 0
    disc = yr <= split
    nd = NM[:, disc].sum(1); dm = MO[:, disc].sum(1) / np.maximum(nd, 1)
    ya = np.array([active[yr == y].any() for y in years])
    Y = np.stack([MO[:, yr == y].sum(1) for y in years], 1)[:, ya]
    ok = (dm > 0) & (nd >= 100) & (MO[:, VOLM].sum(1) > 0) & ((Y > 0).mean(1) >= posy)
    if crisis:
        for w in WINS:
            if active[w].any(): ok &= MO[:, w].sum(1) > 0
    return ok


def nw_t(X, lag=NWLAG):
    """Newey-West t of the mean of each row (monthly R), only months with trades in the family."""
    n = X.shape[1]; mu = X.mean(1, keepdims=True); e = X - mu
    v = (e * e).mean(1)
    for l in range(1, lag + 1):
        v += 2 * (1 - l / (lag + 1)) * (e[:, l:] * e[:, :-l]).mean(1) * (n - l) / n
    return mu[:, 0] / np.sqrt(np.maximum(v, 1e-18) / n)


def per_trade(MO, NM, m):
    return MO[:, m].sum(1) / np.maximum(NM[:, m].sum(1), 1)


def audit(fam, mode, out):
    L = load(mode, fam)
    if L is None:
        print(f"[{fam}/{mode}] missing"); return
    MO, NM, CFG, NULL = L
    active = NM.sum(0) > 0; disc = (yr <= 2016) & active; chk = (yr >= 2017) & active
    R, N = ~NULL, NULL
    nreal = int(R.sum())
    s = surv(MO, NM)
    tdisc = nw_t(MO[:, disc])
    bonf = stats.norm.ppf(1 - 0.05 / nreal)               # one-sided 5% family-wise, nreal comparisons
    nullmax = float(np.max(tdisc[N]))
    print(f"\n=== {fam} / cost={mode}: {nreal} real configs (+{int(N.sum())} null twins) = comparisons implied {nreal}")
    print(f"  frozen-rule survivors: real {int(s[R].sum())}  null {int(s[N].sum())}")
    print(f"  discovery NW t (lag {NWLAG} mo): best real {tdisc[R].max():+.2f}, best null {nullmax:+.2f}, "
          f"Bonferroni bar {bonf:.2f} -> real above bar: {int((tdisc[R] > bonf).sum())}, above max(null, 0): {int((tdisc[R] > max(nullmax, 0)).sum())}")
    dm, cm = per_trade(MO, NM, disc), per_trade(MO, NM, chk)
    print(f"  mean R/trade (median over configs): disc real {np.median(dm[R]):+.4f} null {np.median(dm[N]):+.4f} | "
          f"check real {np.median(cm[R]):+.4f} null {np.median(cm[N]):+.4f}")
    print(f"  check-positive share: real {(cm[R] > 0).mean():.3f}  null {(cm[N] > 0).mean():.3f}")
    # persistence: does discovery rank predict check? (real vs null)
    for nm_, g in (("real", R), ("null", N)):
        rho = stats.spearmanr(dm[g], cm[g]).statistic
        top = g & (dm >= np.quantile(dm[g], 0.99))
        print(f"  persistence {nm_}: spearman(disc, check) {rho:+.3f}; top-1% by disc -> check median {np.median(cm[top]):+.4f} R/trade, "
              f"positive {(cm[top] > 0).mean():.2f}")
    # perturbations that should not matter
    pert = {}
    for name, kw in (("split2015", dict(split=2015)), ("split2017", dict(split=2017)), ("posy0.55", dict(posy=0.55)),
                     ("posy0.65", dict(posy=0.65)), ("no_crisis_rule", dict(crisis=False))):
        sp = surv(MO, NM, **kw); pert[name] = (int(sp[R].sum()), int(sp[N].sum()))
    print("  perturbations (real, null survivors): " + "  ".join(f"{k} {v}" for k, v in pert.items()))
    # negative control: scrambled dates (same month permutation for every config; 50 draws)
    sc = []
    for _ in range(50):
        p = rng.permutation(S.NMO)
        sc.append(int(surv(MO[R][:, p], NM[R][:, p]).sum()))
    print(f"  scrambled-dates control (50 perms) real survivors: median {np.median(sc):.0f}, max {max(sc)}")
    # injected known effect: take the NULL twins (real trade timing and variance, no signal), remove each one's own
    # mean R/trade so it is pure noise, then add a TRUE NET edge of +d R/trade. Power = share flagged by the frozen
    # rule AND discovery t > Bonferroni. This separates "no effect" from "effect not detectable with this design".
    pw = {}
    mu0 = per_trade(MO, NM, active)[N][:, None]
    for d in (0.01, 0.02, 0.05, 0.10, 0.20):
        M2 = MO[N] - mu0 * NM[N] + d * NM[N]
        ok = surv(M2, NM[N]); t2 = nw_t(M2[:, disc])
        pw[d] = (ok.mean(), (ok & (t2 > bonf)).mean())
    print("  injected TRUE net edge +d R/trade (centred null twins) -> detection (rule only | rule + Bonferroni): " +
          "  ".join(f"d={d:g}: {a:.2f}|{b:.2f}" for d, (a, b) in pw.items()))
    out.append(dict(fam=fam, mode=mode, n_real=nreal, surv_real=int(s[R].sum()), surv_null=int(s[N].sum()),
                    best_t_real=float(tdisc[R].max()), best_t_null=nullmax, bonf=bonf,
                    med_chk_real=float(np.median(cm[R])), med_chk_null=float(np.median(cm[N])),
                    chkpos_real=float((cm[R] > 0).mean()), chkpos_null=float((cm[N] > 0).mean()),
                    scrambled_med=float(np.median(sc)), **{f"pert_{k}": v for k, v in pert.items()},
                    **{f"power_{d:g}": v[1] for d, v in pw.items()}))
    return MO, NM, CFG, NULL


def reproduce(fam):
    a, b = load("prior", fam), load(None, fam, OLD)
    if a is None or b is None:
        print(f"[repro {fam}] missing"); return
    ka = {(tuple(c), n): i for i, (c, n) in enumerate(zip(a[2], a[3]))}
    idx = [ka[(tuple(c), n)] for c, n in zip(b[2], b[3])]
    d = np.abs(a[0][idx] - b[0]).max(); dn = np.abs(a[1][idx] - b[1]).max()
    print(f"[repro {fam}] rerun vs stored mega_sweep: max |dMO| {d:.2e} R, max |dNM| {dn:.0f} trades over {len(idx)} runs "
          f"-> {'IDENTICAL' if d < 1e-3 and dn == 0 else 'DIFFERENT'}")


def breakeven(fam):
    g, p = load("gross", fam), load("prior", fam)
    if g is None or p is None: return
    kg = {(tuple(c), n): i for i, (c, n) in enumerate(zip(g[2], g[3]))}
    idx = np.array([kg[(tuple(c), n)] for c, n in zip(p[2], p[3])])
    MOg, NMg = g[0][idx], g[1][idx]; MOp, NMp, NULL = p[0], p[1], p[3]
    act = NMp.sum(0) > 0; chk = (yr >= 2017) & act; disc = (yr <= 2016) & act
    gc, pc = per_trade(MOg, NMg, chk), per_trade(MOp, NMp, chk)
    cost = gc - pc
    gd = per_trade(MOg, NMg, disc)
    R = ~NULL
    top = R & (gd >= np.quantile(gd[R], 0.99)) & (NMp[:, disc].sum(1) >= 100)
    bf = np.where(cost[top] > 0, gc[top] / cost[top], np.nan)
    print(f"[breakeven {fam}] prior cost per trade (median, R) {np.median(cost[R]):.4f}; top-1% gross-discovery configs on CHECK: "
          f"gross {np.median(gc[top]):+.4f} R/trade; share of prior cost they could pay: median {np.nanmedian(bf):+.2f}, "
          f"best {np.nanmax(bf):+.2f} (1.0 = breakeven at the prior cost)")


if __name__ == "__main__":
    rows = []
    for fam in FAMS:
        reproduce(fam)
    for mode in ("gross", "data", "prior"):
        for fam in FAMS:
            audit(fam, mode, rows)
    print()
    for fam in FAMS:
        breakeven(fam)
    pd.DataFrame(rows).to_csv(Path(__file__).resolve().parent / "audit_summary.csv", index=False)  # failed-edges copy
    print("\nwrote audit_summary.csv")
