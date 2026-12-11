"""Stage 1 level edge map. Rules frozen in PREREGISTERED_level_map.md. Run once:
    cd ~/Development/algo-scan/holdout_mp && PYTHONPATH=../code python3 ../levels/level_map.py
"""
import sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/Development/algo-scan/holdout_mp"); sys.path.insert(0, "~/Development/algo-scan/code")
import mp_eval as M, scan

OUT = Path("~/Development/algo-scan/levels")
HS = [1, 4, 12, 24, 72]
EVENTS = {"TOUCH": ("bounce", "through"), "BREAK": ("fade", "follow"), "FALSE": ("reverse", "follow")}
# base direction for the FIRST name of each event, in units of approach side s
BASE = {"TOUCH": 1, "BREAK": 1, "FALSE": 1}       # bounce = s, fade = s, reverse = s; second name = -s
SWING_K = 12


def load_all():
    D = {s: M.load(s) for s in M.PAIRS}
    scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        D[s] = scan.load(s)
    return D


def prior(vals, key, how):
    g = pd.Series(vals).groupby(key)
    a = getattr(g, how)()
    return a.shift(1).reindex(key).values


def levels(d):
    t = d["t"]; o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(t)
    ti = pd.DatetimeIndex(t)
    day = t.astype("datetime64[D]"); wk = ti.to_period("W-SUN").asi8; mo = ti.to_period("M").asi8
    pip = d["pipv"]
    L = {}
    pdh, pdl, pdc = prior(h, day, "max"), prior(l, day, "min"), prior(c, day, "last")
    L["PD_H"], L["PD_L"] = pdh, pdl
    L["PW_H"], L["PW_L"] = prior(h, wk, "max"), prior(l, wk, "min")
    L["PM_H"], L["PM_L"] = prior(h, mo, "max"), prior(l, mo, "min")
    P = (pdh + pdl + pdc) / 3
    L["PIV_P"], L["PIV_R1"], L["PIV_S1"] = P, 2 * P - pdl, 2 * P - pdh
    L["PIV_R2"], L["PIV_S2"] = P + (pdh - pdl), P - (pdh - pdl)
    first_d = np.r_[True, day[1:] != day[:-1]]
    dop = pd.Series(np.where(first_d, o, np.nan)).ffill().to_numpy(copy=True); dop[first_d] = np.nan
    L["D_OPEN"] = dop
    first_w = np.r_[True, wk[1:] != wk[:-1]]
    wop = pd.Series(np.where(first_w, o, np.nan)).ffill().to_numpy(copy=True); wop[first_w] = np.nan
    L["W_OPEN"] = wop
    cp = np.r_[np.nan, c[:-1]]
    for name, step in (("RN00", 100 * pip), ("RN50", 50 * pip)):
        L[f"{name}_UP"] = np.ceil(cp / step) * step
        L[f"{name}_DN"] = np.floor(cp / step) * step
    k = SWING_K
    hmax = pd.Series(h).rolling(2 * k + 1, center=True).max().values
    lmin = pd.Series(l).rolling(2 * k + 1, center=True).min().values
    swh = np.full(n, np.nan); swl = np.full(n, np.nan)
    ih = np.nonzero(h == hmax)[0]; il = np.nonzero(l == lmin)[0]
    ih = ih[ih + k + 1 < n]; il = il[il + k + 1 < n]
    swh[ih + k + 1] = h[ih]; swl[il + k + 1] = l[il]
    L["SW_H"] = pd.Series(swh).ffill().values; L["SW_L"] = pd.Series(swl).ffill().values
    return L, day, pdh - pdl


def events(d, lv, day, period, cost, acc, pair, tag):
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]; n = len(c)
    cp = np.r_[np.nan, c[:-1]]
    ok = ~np.isnan(lv) & ~np.isnan(cp) & (period >= 0)
    s = np.sign(cp - lv)
    touch = ok & (s != 0) & (l <= lv) & (lv <= h)
    cs = np.sign(c - lv)
    masks = {"TOUCH": touch, "BREAK": touch & (cs == -s), "FALSE": touch & (cs == s)}
    for ev, m in masks.items():
        idx = np.nonzero(m)[0]
        if len(idx) == 0:
            continue
        _, first = np.unique(day[idx], return_index=True)
        idx = idx[first]
        for H in HS:
            i = idx[idx + H < n]
            x = s[i] * (c[i + H] - o[i + 1]) / cost
            for dname, sign in zip(EVENTS[ev], (1, -1)):
                xx = sign * x
                for p in (0, 1):
                    sel = period[i] == p
                    v = xx[sel]
                    a = acc[(tag, ev, dname, H, p)]
                    a["n"] += len(v); a["s"] += v.sum(); a["q"] += (v * v).sum()
                    if p == 0 and len(v):
                        a["pairs_pos"] += int(v.mean() - 1 > 0); a["pairs"] += 1


def main():
    t0 = time.time()
    rng = np.random.default_rng(2026)
    D = load_all()
    acc = {"real": defaultdict(lambda: defaultdict(float)), "null": defaultdict(lambda: defaultdict(float))}
    for pair, d in D.items():
        yr = pd.DatetimeIndex(d["t"]).year.values
        period = np.where(yr < 2007, -1, np.where(yr <= 2016, 0, np.where(yr <= 2025, 1, -1)))
        spread = float(np.nanmedian(np.atleast_1d(d["spread"])))
        cost = (spread + float(d["commv"]) + 0.3) * d["pipv"]
        L, day, drng = levels(d)
        ud, inv = np.unique(day, return_inverse=True)
        for kind, lv in L.items():
            events(d, lv, day, period, cost, acc["real"], pair, kind)
            off = rng.uniform(-0.5, 0.5, len(ud))[inv] * drng
            events(d, lv + off, day, period, cost, acc["null"], pair, kind)
        print(f"{pair} done {time.time()-t0:.0f}s", flush=True)

    def table(a):
        rows = []
        for (kind, ev, dn, H, p), v in a.items():
            n = v["n"]
            if n < 2:
                continue
            m = v["s"] / n; sd = np.sqrt(max(v["q"] / n - m * m, 1e-12))
            rows.append(dict(level=kind, event=ev, dir=dn, H=H, period=p, n=int(n), edge_cost=m, net=m - 1,
                             t=(m - 1) / sd * np.sqrt(n), pairs_pos=v["pairs_pos"] / max(v["pairs"], 1)))
        f = pd.DataFrame(rows)
        w = f.pivot_table(index=["level", "event", "dir", "H"], columns="period",
                          values=["n", "edge_cost", "net", "t", "pairs_pos"])
        w.columns = [f"{a}_{'disc' if b == 0 else 'chk'}" for a, b in w.columns]
        return w.reset_index()
    R, N = table(acc["real"]), table(acc["null"])
    bar = float(np.nanpercentile(np.abs(N.edge_cost_disc), 99))
    bar_c = float(np.nanpercentile(np.abs(N.edge_cost_chk), 99))
    R["PASS"] = ((R.net_disc > 0) & (R.t_disc >= 3) & (R.n_disc >= 300) & (R.net_chk > 0)
                 & (R.edge_cost_disc > bar) & (R.pairs_pos_disc >= 0.6))
    R["CAND"] = ((R.edge_cost_disc >= 0.5) & (R.edge_cost_chk >= 0.5) & (R.edge_cost_disc > bar) & (R.edge_cost_chk > bar_c))
    R.to_csv(OUT / "level_map_real.csv", index=False); N.to_csv(OUT / "level_map_null.csv", index=False)
    pd.set_option("display.width", 250)
    cols = ["level", "event", "dir", "H", "n_disc", "edge_cost_disc", "t_disc", "pairs_pos_disc", "edge_cost_chk", "net_chk", "PASS", "CAND"]
    print(f"\ncells: {len(R)}   null 99th pct |edge/cost|: disc {bar:.3f}  chk {bar_c:.3f}")
    print(f"PASS: {int(R.PASS.sum())}   CANDIDATE: {int(R.CAND.sum())}")
    print("\nTop 25 real by discovery edge/cost:")
    print(R.sort_values("edge_cost_disc", ascending=False)[cols].head(25).round(3).to_string(index=False))
    print("\nTop 10 NULL by discovery edge/cost (what luck looks like):")
    print(N.sort_values("edge_cost_disc", ascending=False)[["level", "event", "dir", "H", "n_disc", "edge_cost_disc", "edge_cost_chk"]].head(10).round(3).to_string(index=False))
    print("\nBest real cell per level kind (disc edge/cost):")
    b = R.loc[R.groupby("level").edge_cost_disc.idxmax()]
    print(b[cols].round(3).to_string(index=False))
    if R.PASS.any() or R.CAND.any():
        print("\nPASS / CANDIDATE cells:")
        print(R[R.PASS | R.CAND][cols].round(3).to_string(index=False))
    print(f"\ndone {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
