"""Frozen scoring for PREREGISTERED_portfolio.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && PYTHONPATH=../holdout_mp:../code SURR=1 python3 portfolio.py | tee portfolio.out
"""
import numpy as np, audit as A
import pickle; DUMP = {}  # failed-edges: dump portfolio monthly series

EXCL = 0.5; VOL = 0.10; KS = (20, 50); TBAR = 2.39


def build(MOs, NMs, K):
    """MOs, NMs: stacked monthly R / trade counts of the candidate configs (one group: real or null)."""
    disc = A.yr <= 2016; chk = A.yr >= 2017
    nd = NMs[:, disc].sum(1); dm = MOs[:, disc].sum(1) / np.maximum(nd, 1)
    Yd = np.stack([MOs[:, A.yr == y].sum(1) for y in A.years if y <= 2016], 1)
    act = np.stack([NMs[:, A.yr == y].sum(1) > 0 for y in A.years if y <= 2016], 1)
    posy = np.where(act, Yd > 0, False).sum(1) / np.maximum(act.sum(1), 1)
    el = np.nonzero((dm > 0) & (nd >= 100) & (posy >= 0.6))[0]
    if len(el) == 0: return None, 0
    t = A.nw_t(MOs[el][:, disc])
    order = el[np.argsort(-t)]
    pick = []
    for i in order:
        x = MOs[i, disc]
        if x.std() == 0: continue
        if all(abs(np.corrcoef(x, MOs[j, disc])[0, 1]) <= EXCL for j in pick):
            pick.append(i)
        if len(pick) == K: break
    X = MOs[pick]
    X = X / X[:, disc].std(1, keepdims=True)                 # equal discovery monthly vol
    p = X.mean(0)
    p = p * (VOL / (p[disc].std() * np.sqrt(12))) * 100      # % per month, discovery vol 10%/yr
    C = np.corrcoef(MOs[pick][:, chk]); n = len(pick)
    rho = (C.sum() - n) / (n * (n - 1)) if n > 1 else np.nan
    return dict(n=n, eligible=len(el), p=p, rho=rho, neff=n / (1 + (n - 1) * rho) if n > 1 else 1.0), len(el)


def stats(p):
    chk = A.yr >= 2017; x = p[chk]
    eq = np.cumsum(x); dd = (np.maximum.accumulate(eq) - eq).max()
    Y = [x[A.yr[chk] == y].sum() for y in A.years if y >= 2017]
    return dict(ann=x.mean() * 12, t=float(A.nw_t(x[None, :])[0]), dd=dd, posy=np.mean(np.array(Y) > 0),
                disc_ann=p[A.yr <= 2016].mean() * 12, years=np.round(Y, 1))


print("=== PRE-REGISTERED portfolio test (PREREGISTERED_portfolio.md) ===")
for mode in ("gross", "data", "prior"):
    MO, NM, NULL = [], [], []
    for fam in A.FAMS:
        L = A.load(mode, fam); MO.append(L[0]); NM.append(L[1]); NULL.append(L[3])
    MO, NM, NULL = np.vstack(MO), np.vstack(NM), np.concatenate(NULL)
    print(f"\n--- cost = {mode} ---")
    res = {}
    for K in KS:
        for tag, g in (("real", ~NULL), ("null", NULL)):
            b, ne = build(MO[g], NM[g], K)
            if b is None:
                print(f"  K={K} {tag}: no eligible configs"); res[(K, tag)] = None; continue
            s = stats(b["p"]); res[(K, tag)] = s; DUMP[(mode, K, tag)] = b["p"]; pickle.dump(DUMP, open("~/failed-edges/reruns/protocol_pockets_portfolio/portfolio_series.pkl", "wb"))
            print(f"  K={K} {tag}: picked {b['n']} of {ne} eligible | disc {s['disc_ann']:+.1f}%/yr | CHECK 2017-25 {s['ann']:+.2f}%/yr "
                  f"t {s['t']:+.2f} maxDD {s['dd']:.1f}% posYears {s['posy']:.2f} | check corr {b['rho']:.2f} N_eff {b['neff']:.1f}")
            print(f"           yearly %: {list(s['years'])}")
    r, n = res[(20, "real")], res[(20, "null")]
    if r is None:
        print("  VERDICT (K=20): FAIL (no portfolio)"); continue
    p1 = r["ann"] >= 5; p2 = r["t"] > TBAR; p3 = n is None or r["ann"] > n["ann"]
    print(f"  P1 >=5%/yr {'PASS' if p1 else 'FAIL'} | P2 t>{TBAR} {'PASS' if p2 else 'FAIL'} | P3 real>null {'PASS' if p3 else 'FAIL'}"
          f"  => {'PASS' if p1 and p2 and p3 else 'FAIL'}")
