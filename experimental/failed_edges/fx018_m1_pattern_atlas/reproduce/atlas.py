"""Pattern atlas, see PLAN.md (fixed before running). EXPLORATORY discovery with
validation and test gates. Output: atlas.out, atlas_keys.csv"""
from __future__ import annotations

import sys
import numpy as np
import pandas as pd
from numba import njit

PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
H = [5, 15, 60, 240]
SPLITS = {"disc": (2011, 2018), "val": (2019, 2022), "test": (2023, 2025)}
D0 = np.datetime64("2011-01-01")
NDAYS = int((np.datetime64("2026-01-01") - D0).astype(int))
SPEC = "~/.mt5wine/drive_c/Program Files/MetaTrader 5 IC Markets Global/MQL5/Files/tick_specs.csv"
PROFILE = pd.read_pickle("~/Development/algo-scan/data/fx_spread_by_minute.pkl")
SPECS = pd.read_csv(SPEC).set_index("symbol")
PIP = 1e-4
SESS = {"all": None, "asia": (1, 9), "london": (10, 14), "ny": (15, 19)}

MAXK = 6000
DAY = np.zeros((MAXK, NDAYS), np.float32)        # pooled net pips per day
STAT = np.zeros((MAXK, 3, 3))                   # split x (n, gross, cost)
PERPAIR = {}                                     # key -> {sym: disc net sum}
KEYS = {}


def kid(key):
    if key not in KEYS:
        KEYS[key] = len(KEYS)
    return KEYS[key]


@njit(cache=True)
def thin(idx, jx):
    out = np.empty(len(idx), np.int64); m = 0; last = -1
    for q in range(len(idx)):
        i = idx[q]
        if i > last:
            out[m] = i; m += 1; last = jx[i]
    return out[:m]


def load(sym):
    z = np.load(f"~/duka/npz/duka_{sym}.npz")
    t = z["t"]
    k = t >= D0
    d = {"t": t[k]}
    for f in "ohlc":
        d[f] = ((z[f"bid_{f}"][k] + z[f"ask_{f}"][k]) / 2).astype(np.float64)
    tm = d["t"].astype("datetime64[m]").astype(np.int64)
    d["mod"] = tm % 1440
    d["day"] = (d["t"].astype("datetime64[D]") - D0).astype(np.int64)
    d["year"] = d["t"].astype("datetime64[Y]").astype(np.int64) + 1970
    d["dow"] = (d["t"].astype("datetime64[D]").astype(np.int64) + 3) % 7
    d["hour"] = d["mod"] // 60
    prof = PROFILE[sym].reindex(range(1440)).ffill().bfill().values / PIP
    d["spr"] = prof[d["mod"]]
    s = SPECS.loc[sym]
    d["comm"] = 7.0 / (s["tick_value"] / s["tick_size"] * PIP)
    c1 = np.r_[0.0, np.diff(d["c"])] / PIP
    d["sig1"] = pd.Series(c1).rolling(1440, min_periods=600).std().shift(1).values
    d["tm"] = tm
    return d


def forward(d, h):
    n = len(d["t"])
    jx = np.searchsorted(d["tm"], d["tm"] + h)
    jx = np.minimum(jx, n - 1)
    i1 = np.minimum(np.arange(n) + 1, n - 1)
    ok = (d["tm"][jx] - d["tm"] <= h + 10) & (d["day"][jx] == d["day"]) & (jx > np.arange(n) + 1)
    gross = (d["o"][jx] - d["o"][i1]) / PIP
    cost = (d["spr"][i1] + d["spr"][jx]) / 2 + d["comm"] + 0.3
    return jx, ok, gross, cost


def record(key, d, ev, sign, F, sym, pooled=True):
    """ev: candidate indices (sorted); sign: +1/-1 per candidate (direction of 'follow')."""
    jx, ok, gross, cost = F
    keep = ok[ev]
    ev, sign = ev[keep], sign[keep]
    if len(ev) == 0:
        return
    sel = thin(ev, jx)
    pos = np.searchsorted(ev, sel)
    s = sign[pos]
    g = s * gross[sel]; c = cost[sel]
    day, yr = d["day"][sel], d["year"][sel]
    for dirn, name in ((1, "follow"), (-1, "fade")):
        k = kid(key + (name,) if pooled else key + (name, sym))
        net = dirn * g - c
        np.add.at(DAY[k], day, net.astype(np.float32))
        for si, (a, b) in enumerate(SPLITS.values()):
            m = (yr >= a) & (yr <= b)
            STAT[k, si] += (m.sum(), (dirn * g[m]).sum(), c[m].sum())
        if pooled:
            m = (yr >= 2011) & (yr <= 2018)
            PERPAIR.setdefault(k, {})[sym] = float(net[m].sum())


def sess_mask(d, s):
    if SESS[s] is None:
        return np.ones(len(d["t"]), bool)
    a, b = SESS[s]
    return (d["hour"] >= a) & (d["hour"] <= b)


def run_pair(sym, d, tri=None):
    n = len(d["t"])
    for h in H:
        F = forward(d, h)
        # SEASON: per pair, 15-min slots, "follow" = long
        slots = np.flatnonzero((d["mod"] % 15 == 0) & (d["dow"] <= 4))
        for sl in range(0, 1440, 15):
            ev = slots[d["mod"][slots] == sl]
            record(("SEASON", sl, h), d, ev, np.ones(len(ev), np.int64), F, sym, pooled=False)
        # MOVE
        for L in (5, 15, 60, 240):
            r = np.r_[np.full(L, np.nan), (d["c"][L:] - d["c"][:-L]) / PIP]
            z = r / (d["sig1"] * np.sqrt(L))
            for k in (2, 3, 4):
                hit = np.abs(z) >= k
                cross = hit & ~np.r_[False, hit[:-1]]
                for s in SESS:
                    ev = np.flatnonzero(cross & sess_mask(d, s))
                    record(("MOVE", L, k, s, h), d, ev, np.sign(z[ev]).astype(np.int64), F, sym)
        # BREAK
        for N in (4, 8, 24):
            w = N * 60
            hh = pd.Series(d["h"]).rolling(w).max().shift(1).values
            ll = pd.Series(d["l"]).rolling(w).min().shift(1).values
            up = (d["c"] > hh) & ~np.r_[False, (d["c"] > hh)[:-1]]
            dn = (d["c"] < ll) & ~np.r_[False, (d["c"] < ll)[:-1]]
            for s in SESS:
                sm = sess_mask(d, s)
                ev = np.flatnonzero((up | dn) & sm)
                record(("BREAK", N, s, h), d, ev, np.where(up[ev], 1, -1), F, sym)
        # VOLX
        r15 = (pd.Series(d["h"]).rolling(15).max() - pd.Series(d["l"]).rolling(15).min()).values
        base = pd.Series(r15).rolling(1440, min_periods=600).mean().shift(15).values
        mv15 = np.r_[np.full(15, 0.0), d["c"][15:] - d["c"][:-15]]
        for k in (2, 3, 4):
            hit = r15 >= k * base
            cross = hit & ~np.r_[False, hit[:-1]]
            ev = np.flatnonzero(cross & (mv15 != 0))
            record(("VOLX", k, h), d, ev, np.sign(mv15[ev]).astype(np.int64), F, sym)
        # GAP (week open)
        gi = np.flatnonzero(np.r_[False, np.diff(d["tm"]) > 24 * 60])
        gap = (d["o"][gi] - d["c"][gi - 1]) / PIP / (d["sig1"][gi - 1] * np.sqrt(60))
        for k in (1, 2, 3):
            m = np.abs(gap) >= k
            record(("GAP", k, h), d, gi[m], np.sign(gap[m]).astype(np.int64), F, sym)
        # TRI (EURAUD only; follow = in direction of the deviation)
        if tri is not None:
            for k in (2, 3, 4):
                hit = np.abs(tri) >= k
                cross = hit & ~np.r_[False, hit[:-1]]
                ev = np.flatnonzero(cross)
                record(("TRI", k, h), d, ev, np.sign(tri[ev]).astype(np.int64), F, sym)
        print(sym, h, "keys", len(KEYS), file=sys.stderr, flush=True)


def tri_series(d_ea):
    o = {}
    for s in ("EURCAD", "AUDCAD"):
        z = np.load(f"~/duka/npz/duka_{s}.npz")
        t = z["t"]; k = t >= D0
        o[s] = pd.Series(((z["bid_c"][k] + z["ask_c"][k]) / 2), index=t[k])
    ea = pd.Series(d_ea["c"], index=d_ea["t"])
    syn = (o["EURCAD"] / o["AUDCAD"]).reindex(ea.index).ffill(limit=2)
    dev = (np.log(ea) - np.log(syn)) * 1e4
    z = (dev - dev.rolling(1440, min_periods=600).mean().shift(1)) / dev.rolling(1440, min_periods=600).std().shift(1)
    return z.values


def tstat(k, si):
    a, b = list(SPLITS.values())[si]
    lo = int((np.datetime64(f"{a}-01-01") - D0).astype(int)); hi = int((np.datetime64(f"{b+1}-01-01") - D0).astype(int))
    x = DAY[k, lo:hi]; x = x[x != 0]
    if len(x) < 20:
        return 0.0
    return float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if x.std() > 0 else 0.0


def main():
    for sym in PAIRS:
        d = load(sym)
        tri = tri_series(d) if sym == "EURAUD" else None
        run_pair(sym, d, tri)
        del d
    rows = []
    for key, k in KEYS.items():
        r = dict(key=" ".join(map(str, key)), fam=key[0])
        for si, sp in enumerate(SPLITS):
            n, g, c = STAT[k, si]
            r[f"{sp}_n"] = int(n); r[f"{sp}_gross"] = g / max(n, 1); r[f"{sp}_cost"] = c / max(n, 1)
            r[f"{sp}_net"] = (g - c) / max(n, 1); r[f"{sp}_t"] = tstat(k, si)
        pp = PERPAIR.get(k)
        r["pairs_pos"] = sum(v > 0 for v in pp.values()) if pp else -1
        rows.append(r)
    df = pd.DataFrame(rows)
    df.to_csv("atlas_keys.csv", index=False)
    # FAILED-EDGES PATCH: keep the per-day pooled net pips per key (period-level returns for PBO/DSR)
    np.savez_compressed("atlas_day.npz", DAY=DAY[:len(KEYS)], keys=np.array([" ".join(map(str, k)) for k in KEYS]))
    pooled = df.pairs_pos >= 0
    g1 = (df.disc_net > 0) & (df.disc_t >= 3) & (df.disc_n >= 200) & (~pooled | (df.pairs_pos >= 3))
    g2 = g1 & (df.val_net > 0) & (df.val_t >= 1.5)
    g3 = g2 & (df.test_net > 0) & (df.test_t >= 1.0)
    print(f"tests {len(df)}  expected false at t>=3: ~{0.00135*len(df):.0f}")
    print(f"discovery pass {g1.sum()}  validation pass {g2.sum()}  test pass {g3.sum()}")
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    cols = ["key", "disc_n", "disc_gross", "disc_cost", "disc_net", "disc_t", "pairs_pos",
            "val_n", "val_net", "val_t", "test_n", "test_net", "test_t"]
    print("\nDISCOVERY PASSES (net pips per trade):")
    print(df[g1].sort_values("disc_t", ascending=False)[cols].round(2).to_string(index=False))
    print("\nGROSS EDGE vs COST, discovery, best pattern per family x horizon (by gross t):")
    df["h"] = df.key.str.extract(r" (\d+) (?:follow|fade)")[0].astype(float)
    df["gross_t"] = df.disc_gross / np.maximum(df.disc_cost, 1e-9)
    for (f, h), g in df[df.disc_n >= 200].groupby(["fam", "h"]):
        b = g.sort_values("disc_gross", ascending=False).iloc[0]
        print(f"  {f:6s} h={int(h):3d}: best gross {b.disc_gross:+6.2f} pips vs cost {b.disc_cost:4.2f}  "
              f"({b.key}; n={b.disc_n}, net t {b.disc_t:+.1f})  share of patterns with gross>cost "
              f"{100*(g.disc_gross > g.disc_cost).mean():.1f}%")


if __name__ == "__main__":
    main()
