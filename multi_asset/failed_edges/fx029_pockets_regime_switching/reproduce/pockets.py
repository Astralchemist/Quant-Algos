"""Frozen scoring for PREREGISTERED_pockets.md. Run once:
    cd ~/Development/algo-scan/protocol_2026-11-08 && PYTHONPATH=../holdout_mp:../code SURR=1 python3 pockets.py | tee pockets.out
"""
import numpy as np, audit as A
import pickle; DUMP = {}  # failed-edges: dump mean switched series

W = 12; NPERM = 20
chk = A.yr >= 2017
rng = np.random.default_rng(20261108)


def switched(MO):
    cs = np.cumsum(np.pad(MO, ((0, 0), (1, 0))), 1)            # cs[:, m] = sum of months < m
    trail = cs[:, W:-1] - cs[:, :-W - 1]                      # sum of months m-12 .. m-1, for m >= 12
    on = np.zeros_like(MO, bool); on[:, W:] = trail > 0
    return np.where(on, MO, 0.0), on


def measure(MO):
    Sw, on = switched(MO)
    tot = Sw[:, chk].sum(1)
    return dict(S=float((tot > 0).mean()), M=float(np.median(Sw[:, chk].mean(1))),
                D=float(np.median(Sw[:, chk].mean(1) - MO[:, chk].mean(1))), on=float(on[:, chk].mean()),
                S_always=float((MO[:, chk].sum(1) > 0).mean()))


print("=== PRE-REGISTERED pockets test (PREREGISTERED_pockets.md) ===")
for mode in ("gross", "data", "prior"):
    MO, NULL = [], []
    for fam in A.FAMS:
        L = A.load(mode, fam); MO.append(L[0]); NULL.append(L[3])
    MO, NULL = np.vstack(MO), np.concatenate(NULL)
    R, N = MO[~NULL], MO[NULL]
    r, n = measure(R), measure(N)
    DUMP[mode] = dict(real_sw=switched(R)[0].mean(0), real_on=R.mean(0), null_sw=switched(N)[0].mean(0)); pickle.dump(DUMP, open("~/failed-edges/reruns/protocol_pockets_portfolio/pockets_series.pkl", "wb"))
    sc = [measure(R[:, rng.permutation(A.S.NMO)])["S"] for _ in range(NPERM)]
    s95 = float(np.percentile(sc, 95))
    print(f"\n--- cost = {mode}: {len(R)} real configs ---")
    print(f"  REAL : switched check-positive S {r['S']:.4f} (always-on {r['S_always']:.4f}) | median switched monthly R M {r['M']:+.4f} "
          f"| median improvement D {r['D']:+.4f} R/month | time switched on {r['on']:.2f}")
    print(f"  NULL : S {n['S']:.4f} (always-on {n['S_always']:.4f}) | M {n['M']:+.4f} | D {n['D']:+.4f}")
    print(f"  SCRAMBLED dates (20): S median {np.median(sc):.4f}, 95th pct {s95:.4f}")
    p1, p2, p3 = r["M"] > 0, r["S"] > s95, r["S"] > n["S"]
    tag = "reported only" if mode == "gross" else ("PASS" if p1 and p2 and p3 else "FAIL")
    print(f"  P1 M>0 {'PASS' if p1 else 'FAIL'} | P2 S>scrambled95 {'PASS' if p2 else 'FAIL'} | P3 S>null {'PASS' if p3 else 'FAIL'}  => {tag}")
