"""Edge map: raw forward move after each signal, in units of the WORST-CASE round-trip cost.

H1, 19 FX pairs, 2007-2025. Signal decided on bar k-1 close, entry at bar k open (mid), exit at the
close of bar k+H-1 (mid). Non-overlapping events per pair (next event only after the previous exits).
edge_cost = mean(directional move) / mean(worst-case round-trip cost incl. swap for the nights held).
  > 1 means the raw move pays the worst-case cost with something left over.
Discovery 2007-16, check 2017-25. Null: same events, random direction.
FROZEN pass rule: edge_cost > 1 in discovery AND > 1 in check AND discovery t > 3
  AND positive in at least 3 of the 4 crisis windows (GFC, 2015, COVID, 2022) AND beats null 99th pct.
"""
import sys, itertools
import numpy as np, pandas as pd
from numba import njit
sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy
import sweep as S

H = [1, 4, 12, 24, 72, 168]
WIN = [("2008-09-01", "2009-04-01"), ("2015-01-15", "2015-10-01"), ("2020-02-15", "2020-07-01"),
       ("2022-01-01", "2023-01-01")]


@njit
def events(sig, h, n0):
    n = len(sig); out = np.empty(n, np.int64); m = 0; k = max(n0, 1)
    while k < n - h:
        if sig[k - 1] != 0:
            out[m] = k; m += 1; k += h
        else:
            k += 1
    return out[:m]


def signals(p):
    c = pd.Series(p["c"]); o = p["o"]; t = p["t"]
    hi = pd.Series(p["h"]); lo = pd.Series(p["l"])
    out = {}
    for L in (24, 72, 168, 504):
        z = ((c - c.rolling(L).mean()) / c.rolling(L).std()).values
        for e in (1.5, 2.0, 2.5, 3.0):
            out[f"zfade L{L} z{e}"] = np.where(z >= e, -1, np.where(z <= -e, 1, 0))
    for N in (24, 120, 480):
        up = (c >= hi.rolling(N).max().shift(1)).values; dn = (c <= lo.rolling(N).min().shift(1)).values
        out[f"breakout N{N}"] = np.where(up, 1, np.where(dn, -1, 0))
    d = c.diff(); u = d.clip(lower=0).ewm(alpha=1 / 14).mean(); v = (-d.clip(upper=0)).ewm(alpha=1 / 14).mean()
    rsi = (100 - 100 / (1 + u / v)).values
    for a in (20, 25, 30):
        out[f"rsi fade {a}/{100-a}"] = np.where(rsi <= a, 1, np.where(rsi >= 100 - a, -1, 0))
    r24, r168, r720 = c.diff(24).values, c.diff(168).values, c.diff(720).values
    agree = (np.sign(r24) == np.sign(r168)) & (np.sign(r168) == np.sign(r720))
    out["trend agree 24/168/720"] = np.where(agree, np.sign(r24), 0).astype(int)
    out["trend 720 only"] = np.sign(np.nan_to_num(r720)).astype(int)
    atr = pd.Series(p["atr"])
    sq = (atr < atr.rolling(480).quantile(0.2)).shift(1).fillna(False).values
    br = out["breakout N24"]
    out["squeeze breakout"] = np.where(sq, br, 0)
    hr = pd.DatetimeIndex(t).hour.values; dw = pd.DatetimeIndex(t).dayofweek.values
    prev = np.nan_to_num(np.sign(c.diff().values))
    for hh in (0, 2, 7, 8, 10, 14, 16, 20, 22):
        m = hr == hh
        out[f"hour{hh:02d} follow last bar"] = np.where(m, prev, 0).astype(int)
        out[f"hour{hh:02d} long"] = np.where(m, 1, 0)
    for dd in range(5):
        out[f"dow{dd} long at 00h"] = np.where((dw == dd) & (hr == 0), 1, 0)
    carry = 1 if p["swc_l"] > p["swc_s"] else -1
    out["carry (positive swap side)"] = np.where(hr == 0, carry, 0)
    ret_d = c.diff(24).values
    out["prior day reversal"] = np.where(hr == 0, -np.sign(np.nan_to_num(ret_d)), 0).astype(int)
    out["prior day follow"] = np.where(hr == 0, np.sign(np.nan_to_num(ret_d)), 0).astype(int)
    return {k: np.nan_to_num(v).astype(np.int64) for k, v in out.items()}


def main():
    S.LOOK = [168]
    P = S.prep()
    import mp_eval as M, scan
    rng = np.random.default_rng(99)
    yrs = np.arange(2007, 2026)
    rows = []
    for s, p in P.items():
        d = None
        p["t"] = np.array(pd.to_datetime((p["mon"] * 0).astype("int64")))  # placeholder
    # reload timestamps (prep does not keep t)
    for s in P:
        try:
            d = M.load(s)
        except Exception:
            scan.DATA = scan.Path("~/Development/algo-scan/data"); d = scan.load(s)
        P[s]["t"] = d["t"]; P[s]["swc_l"] = d["swap_lv"]; P[s]["swc_s"] = d["swap_sv"]
    acc = {}
    for s, p in P.items():
        t = p["t"]; yr = t.astype("datetime64[Y]").astype(int) + 1970
        o, c, cost, swc, day = p["o"], p["c"], p["cost"], p["swc"], p["day"]
        nightcum = np.r_[0, np.cumsum(np.diff(day) != 0)]
        for name, sig in signals(p).items():
            for h in H:
                ev = events(sig, h, p["start"])
                if len(ev) == 0: continue
                cst = cost[ev] + swc * (nightcum[ev + h - 1] - nightcum[ev])
                mv = (c[ev + h - 1] - o[ev]) * sig[ev - 1] / cst      # move in units of its own cost
                cst = np.ones(len(ev))
                rs = rng.choice([-1, 1], len(ev))
                mvn = (c[ev + h - 1] - o[ev]) * rs / (cost[ev] + swc * (nightcum[ev + h - 1] - nightcum[ev]))
                key = (name, h)
                a = acc.setdefault(key, dict(mv=[], cst=[], yr=[], t=[], mvn=[]))
                a["mv"].append(mv); a["cst"].append(cst); a["yr"].append(yr[ev]); a["t"].append(t[ev]); a["mvn"].append(mvn)
        print("pair", s, flush=True)
    for (name, h), a in acc.items():
        mv, cst, yr, t, mvn = (np.concatenate(a[k]) for k in ("mv", "cst", "yr", "t", "mvn"))
        dsc, chk = yr <= 2016, yr >= 2017
        def ec(x, m): return x[m].mean() / cst[m].mean() if m.sum() > 20 else np.nan
        tstat = mv[dsc].mean() / (mv[dsc].std() / np.sqrt(dsc.sum())) if dsc.sum() > 20 else np.nan
        crisis = sum(((t >= np.datetime64(a0)) & (t < np.datetime64(b0)) & True).any() and
                     (mv[(t >= np.datetime64(a0)) & (t < np.datetime64(b0))] - cst[(t >= np.datetime64(a0)) & (t < np.datetime64(b0))]).sum() > 0
                     for a0, b0 in WIN)
        rows.append(dict(signal=name, H=h, per_year=len(mv) / 19, disc_edge_cost=ec(mv, dsc), chk_edge_cost=ec(mv, chk),
                         null_edge_cost=ec(mvn, np.ones(len(mvn), bool)), disc_t=tstat, crisis_pos=crisis,
                         net_R_per_trade_chk=((mv[chk] - cst[chk]) / cst[chk].mean()).mean() if chk.sum() else np.nan))
    f = pd.DataFrame(rows)
    q99 = np.nanquantile(np.abs(f.null_edge_cost), 0.99)
    f["pass"] = (f.disc_edge_cost > 1) & (f.chk_edge_cost > 1) & (f.disc_t > 3) & (f.crisis_pos >= 3) & (f.disc_edge_cost > q99)
    f.to_pickle(S.OUT / "edge_map.pkl")
    pd.set_option("display.width", 220); pd.set_option("display.max_rows", 200)
    print(f"\n{len(f)} signal x horizon cells. null |edge/cost| 99th pct = {q99:.2f}. PASS = {f['pass'].sum()}")
    print("\nTop 40 by discovery edge/cost (edge/cost 1.0 = raw move exactly pays worst-case cost):")
    print(f.sort_values("disc_edge_cost", ascending=False).head(40).round(2).to_string(index=False))
    print("\nEdge vs frequency frontier (best check edge/cost within each frequency band, cells with disc>1):")
    f["band"] = pd.cut(f.per_year, [0, 50, 100, 250, 500, 1000, 1e9], labels=["<50", "50-100", "100-250", "250-500", "500-1000", "1000+"])
    g = f[f.disc_edge_cost > 1]
    print(g.sort_values("chk_edge_cost", ascending=False).groupby("band", observed=True).head(3)[
        ["band", "signal", "H", "per_year", "disc_edge_cost", "chk_edge_cost", "disc_t", "crisis_pos"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
