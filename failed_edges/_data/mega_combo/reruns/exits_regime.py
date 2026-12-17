"""Weekly MR, 19 pairs: breakeven / TP-threshold exits x regime gates.
Fixed grid (5 exits x 4 gates = 20). Pick on 2011-2018, check on 2019-2025.
EXPLORATORY: all years were seen by earlier tests. Units: R (risk at the 3.5 ATR stop).
Bar-by-bar on H1: stop checked before BE activation/TP in the same bar (conservative);
BE moves the stop from the NEXT bar. Swap ignored for all variants alike (so X0 here
differs slightly from the engine's R; compare variants with each other, not with the engine).
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd

MP = Path("~/Development/algo-scan/holdout_mp")
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
os.chdir(MP)
import mp_eval as M
import scan, mr_engine as E

EXITS = {  # be_at R, be_lock R, partial TP at R (fraction), full TP at R
    "X0 base (z-exit/36 bars/SL)": dict(be=None, tp_part=None, tp=None),
    "X1 BE at +0.5R":              dict(be=0.5, tp_part=None, tp=None),
    "X2 BE at +0.3R":              dict(be=0.3, tp_part=None, tp=None),
    "X3 50% TP +0.5R, rest BE":    dict(be=0.5, tp_part=0.5, tp=None),
    "X4 TP +0.5R, BE at +0.3R":    dict(be=0.3, tp_part=None, tp=0.5),
}
LOCK = 0.05  # BE stop sits at +0.05R so it covers exit cost


def sim(d, zz, g, cfg, cost_mult=1.0):
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]
    out = np.empty(len(g))
    for n, (k, side, epx, rpx) in enumerate(zip(g.ei.values, g.side.values, g.entry_px.values, g.risk_px.values)):
        xc = (d["spread"][k] * cost_mult + d["commv"] * cost_mult + 0.3) * d["pipv"] / 2 / rpx  # exit half-cost in R
        stop, be_on, open_frac, realised = -1.0, False, 1.0, 0.0
        last = min(k + 36, len(c) - 1)
        res = None
        for j in range(k, last + 1):
            lo = ((l[j] if side > 0 else h[j]) - epx) * side / rpx
            hi = ((h[j] if side > 0 else l[j]) - epx) * side / rpx
            if lo <= stop:
                op = ((o[j] - epx) * side / rpx)
                fill = min(stop, op) if j > k else stop
                res = realised + open_frac * (fill - xc); break
            if cfg["tp"] is not None and hi >= cfg["tp"]:
                res = realised + open_frac * (cfg["tp"] - xc); break
            if cfg["tp_part"] is not None and open_frac == 1.0 and hi >= cfg["tp_part"]:
                realised += 0.5 * (cfg["tp_part"] - xc); open_frac = 0.5
            cr = (c[j] - epx) * side / rpx
            if j > k and abs(zz[j]) <= 0.1 or j == last:
                res = realised + open_frac * (cr - xc); break
            if cfg["be"] is not None and not be_on and hi >= cfg["be"]:
                be_on, stop = True, LOCK
        out[n] = res
    return out


def gates(d):
    c, atr = d["c"], d["atr"]
    s = pd.Series(c)
    er = (s - s.shift(168)).abs() / s.diff().abs().rolling(168).sum()
    er_ok = (er < er.rolling(24 * 260, min_periods=24 * 60).median()).values
    a = pd.Series(atr)
    atr_ok = (a < a.rolling(24 * 260, min_periods=24 * 60).quantile(0.8)).values
    sh = lambda x: np.r_[False, x[:-1]]   # value at signal bar k-1
    return {"G0 none": None, "G1 ranging (ER<median)": sh(er_ok),
            "G2 no vol spike (ATR<p80)": sh(atr_ok), "G3 both": sh(er_ok & atr_ok)}


def stats(R, ent, lo, hi):
    m = (ent >= lo) & (ent < hi); r = R[m]; dates = ent[m]
    mo = pd.Series(r, index=dates).resample("ME").sum()
    eq = np.cumsum(r); dd = (np.maximum.accumulate(eq) - eq).max() if len(r) else 0
    return dict(n=len(r), meanR=r.mean(), win=(r > 0).mean(), R_mo=mo.mean(),
                mo_sharpe=mo.mean() / mo.std() if mo.std() > 0 else np.nan, maxDD_R=dd)


def main(stress=False):
    D = {s: M.load(s) for s in M.PAIRS}
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = scan.load(s); d["sym"] = s; scan.prep_rolls(d); D[s] = d
    cm = 2.0 if stress else 1.0
    rows = []
    for s, d in D.items():
        T = E.trades(d, cm, 0.5 if stress else 0.15, 1)
        T = T[(T.entry >= "2011-01-01") & (T.entry < "2026-01-01")].reset_index(drop=True)
        zz = E.zscore(d); G = gates(d)
        for xn, cfg in EXITS.items():
            R = sim(d, zz, T, cfg, cm)
            for gn, gm in G.items():
                keep = np.ones(len(T), bool) if gm is None else gm[T.ei.values]
                rows.append(pd.DataFrame(dict(sym=s, exit=xn, gate=gn, entry=T.entry[keep].values, R=R[keep])))
    A = pd.concat(rows)
    A.to_pickle(f"~/failed-edges/reruns/mega_combo/exits_trades_{'stress' if stress else 'base'}.pkl")  # failed-edges dump
    out = []
    for (xn, gn), g in A.groupby(["exit", "gate"]):
        g = g.sort_values("entry"); ent = pd.DatetimeIndex(g.entry); R = g.R.values
        a = stats(R, ent, "2011-01-01", "2019-01-01"); b = stats(R, ent, "2019-01-01", "2026-01-01")
        out.append({"exit": xn, "gate": gn, **{f"pick {k}": v for k, v in a.items()},
                    **{f"check {k}": v for k, v in b.items()}})
    t = pd.DataFrame(out).sort_values("pick mo_sharpe", ascending=False)
    pd.set_option("display.width", 260)
    print(f"\n=== {'STRESS' if stress else 'BASE'} costs. pick = 2011-18, check = 2019-25 ===")
    cols = ["exit", "gate", "pick n", "pick meanR", "pick win", "pick R_mo", "pick mo_sharpe", "pick maxDD_R",
            "check n", "check meanR", "check win", "check R_mo", "check mo_sharpe", "check maxDD_R"]
    print(t[cols].round(3).to_string(index=False))
    t.to_csv(f"~/failed-edges/reruns/mega_combo/exits_{'stress' if stress else 'base'}.csv", index=False)


if __name__ == "__main__":
    main(False); main(True)
