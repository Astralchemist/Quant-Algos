"""duka #9/#10: Vendor-G1 burst breakout (prereg E1/E2 x X x P = 12, trail E3 = 6), Dukascopy XAUUSD ticks
2023-2024, + EXPLORATORY variants. Copies of gold_burst_eval.py / gold_trail_eval.py are imported for
load_ticks / ic_half_spread / pre_range / simulate (unchanged); sim2() below is the same loop with extra knobs
(direction, tp/sl/hold, trail, cost parts) and is checked against the copy's simulate() on every prereg variant.
R = $/lot / (SL x 100 oz + $8 commission)  [the loss at the stop].
"""
import sys, time, itertools, math
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).parent
sys.argv = ["x", "~/duka/raw", "~/duka/npz_gold", "~/vendor-F1-research",
            "~/myfxbook-algos/systems/Vendor-G1/trades.csv", "2023-01-01", "2024-12-31", "1", "250"]
sys.path.insert(0, str(HERE))
import gold_burst_eval as G
import gold_trail_eval as GT
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import run_battery, key_row, sharpe, pbo_cscv
from report import write_edge, write_variants
from lib3d import surface, describe_surface

FAM = "duka_Vendor-G1"
OZ, COMM = 100.0, 8.0


def sim2(t, mid, half, pre_hi, pre_lo, X, P, tp, sl, hold, trail=False, dirn=1, lat=250, smult=1.0):
    out = []
    days = pd.DatetimeIndex(t).normalize()
    starts = np.flatnonzero(np.r_[True, days[1:] != days[:-1]])
    ends = np.r_[starts[1:], len(t)]
    hdict = {k: v * smult for k, v in half.items()}
    for s, e in zip(starts, ends):
        day = days[s]
        if day < G.START or day > G.END or day.dayofweek > 3 or day not in pre_hi:
            continue
        hrs = pd.DatetimeIndex(t[s:e]).hour
        w = np.flatnonzero((hrs >= 8) & (hrs < 18)) + s
        if len(w) < 100:
            continue
        tw, mw = t[w], mid[w]
        h = hdict.get(10, 0.05 * smult)
        bid = mw - h
        k10 = np.searchsorted(tw, tw - np.timedelta64(10, "s"))
        burst = mw - mw[k10]
        for side in (1, -1):
            ext0 = pre_hi[day] if side > 0 else pre_lo[day]
            px = bid
            run = np.maximum.accumulate(np.r_[ext0, px[:-1]]) if side > 0 else np.minimum.accumulate(np.r_[ext0, px[:-1]])
            newext = (px > run) if side > 0 else (px < run)
            cond = newext & (burst * side >= X)
            if P > 0:
                raised = np.r_[False, (run[1:] != run[:-1])]
                last_raise = np.maximum.accumulate(np.where(raised, np.arange(len(run)), -1))
                since = np.where(last_raise >= 0, (tw - tw[np.clip(last_raise, 0, None)]).astype("timedelta64[s]").astype(float), 1e9)
                cond &= since >= P * 60
            hits = np.flatnonzero(cond)
            if not len(hits):
                continue
            i = hits[0]
            j = int(np.searchsorted(tw, tw[i] + np.timedelta64(lat, "ms")))
            if j >= len(tw):
                continue
            ts_ = side * dirn
            hh = hdict.get(int(pd.Timestamp(tw[j]).hour), h)
            entry = mw[j] + ts_ * hh
            k_end = int(np.searchsorted(tw, tw[j] + np.timedelta64(hold, "s")))
            path = (mw[j:k_end] - ts_ * hh - entry) * ts_ if k_end > j else np.array([0.0])
            if trail:
                res = GT.exit_e3(path, sl); xi = None
                peak_prev = np.maximum.accumulate(np.r_[0.0, path[:-1]])
                stop = np.full(len(path), -sl)
                stop = np.where(peak_prev >= 0.30, np.maximum(stop, 0.05), stop)
                stop = np.where(peak_prev >= 0.60, np.maximum(stop, peak_prev - 0.40), stop)
                hit = np.flatnonzero(path <= stop)
                xi = hit[0] if len(hit) else len(path) - 1
            else:
                a = np.flatnonzero(path <= -sl); b = np.flatnonzero(path >= tp)
                a = a[0] if len(a) else 1 << 30; b = b[0] if len(b) else 1 << 30
                if a == b == 1 << 30:
                    res, xi = path[-1], len(path) - 1
                else:
                    res, xi = (-sl, a) if a <= b else (tp, b)
            xi = int(min(xi, max(len(path) - 1, 0)))
            spread_cost = 2 * hh  # $/oz paid on entry + exit (half spread each side)
            mae = float(path[:xi + 1].min()) if len(path) else 0.0
            mfe = float(path[:xi + 1].max()) if len(path) else 0.0
            out.append((day, ts_, tw[j], tw[min(j + xi, len(tw) - 1)], res * OZ - COMM, (res + spread_cost) * OZ,
                        spread_cost * OZ, COMM, mae * OZ, mfe * OZ))
    return pd.DataFrame(out, columns=["day", "side", "entry_time", "exit_time", "usd", "gross_usd", "spread_usd",
                                      "comm_usd", "mae_usd", "mfe_usd"])


def to_trades(tr, sl):
    unit = sl * OZ + COMM
    return pd.DataFrame({"entry_time": tr["entry_time"], "exit_time": tr["exit_time"], "side": tr["side"],
                         "usd_per_lot": tr["usd"], "r_net": tr["usd"] / unit, "r_gross": tr["gross_usd"] / unit,
                         "cost_spread_r": tr["spread_usd"] / unit, "cost_comm_r": tr["comm_usd"] / unit,
                         "mae_r": tr["mae_usd"] / unit, "mfe_r": tr["mfe_usd"] / unit})


def main():
    t0 = time.time()
    t, mid = G.load_ticks()
    half = G.ic_half_spread()
    pre_hi, pre_lo = G.pre_range()
    print("loaded", len(t), f"{time.time()-t0:.0f}s", flush=True)
    log = []
    runs = {}
    # existing prereg: E1/E2 (12) normal + stress, E3 (6) normal + stress; check sim2 == copy simulate
    for (X, P, ek), (sm, lat) in itertools.product(itertools.product(G.XS, G.PS, ["E1", "E2", "E3"]), [(1.0, 250), (2.0, 1000)]):
        tp, sl, hold = (G.EXITS[ek] if ek != "E3" else GT.EXITS["E3"])
        trail = ek == "E3"
        tr = sim2(t, mid, half, pre_hi, pre_lo, X, P, tp, sl, hold, trail, 1, lat, sm)
        name = f"X{X}-P{P}-{ek}" + ("" if sm == 1 else "-stress")
        if sm == 1 and lat == 250:
            G.LATENCY_MS = 250
            ref = (G.simulate if not trail else GT.simulate)(t, mid, half, pre_hi, pre_lo, X, P, ek)
            log.append(f"{name}: copy n={len(ref)} net={ref['usd'].sum():.0f} | sim2 n={len(tr)} net={tr['usd'].sum():.0f}")
            print(log[-1], flush=True)
        runs[("existing", name, X, P, ek, sm, lat, 1)] = (tr, sl)
    # NEW (EXPLORATORY): burst size x hold grid (TP/SL as E1), fade direction, spread multipliers
    XN = [1.0, 1.5, 2.0, 2.5, 3.0, 4.0]
    HOLDS = [30, 60, 120, 300, 600, 1200]
    for X, hold in itertools.product(XN, HOLDS):
        for dirn in (1, -1):
            tr = sim2(t, mid, half, pre_hi, pre_lo, X, 0, 0.50, 2.50, hold, False, dirn)
            runs[("new", f"X{X}-H{hold}-{'follow' if dirn > 0 else 'fade'}", X, 0, f"H{hold}", 1.0, 250, dirn)] = (tr, 2.50)
    print("grid", f"{time.time()-t0:.0f}s", flush=True)
    for sm, X in itertools.product([0.0, 0.5, 1.5, 3.0], XN):
        tr = sim2(t, mid, half, pre_hi, pre_lo, X, 0, 0.50, 2.50, 60, False, 1, 250, sm)
        runs[("new", f"X{X}-H60-follow-spread{sm}", X, 0, "H60", sm, 250, 1)] = (tr, 2.50)
    (HERE / "hg_check.out").write_text("\n".join(log) + "\n")
    pd.to_pickle(runs, HERE / "hg_runs.pkl")
    # battery / variants
    rows, mats, srs = [], [], []
    months = pd.period_range("2023-01", "2024-12", freq="M")
    days = pd.date_range("2023-01-01", "2024-12-31", freq="D")
    for k, (tr, sl) in runs.items():
        if len(tr) < 5:
            continue
        T = to_trades(tr, sl)
        m = run_battery(T, risk_pct=0.01, label=k[1])
        rows.append(dict(variant=k[1], source=k[0] if k[0] == "existing" else "new (EXPLORATORY)", X=k[2], P=k[3], exit=k[4],
                         spread_mult=k[5], latency_ms=k[6], direction=k[7], net_usd_per_lot=float(tr["usd"].sum()), **key_row(m)))
        d = T.groupby(T["exit_time"].dt.normalize())["r_net"].sum().reindex(days, fill_value=0).to_numpy()
        mats.append(d); srs.append(sharpe(d, 1))
    V = pd.DataFrame(rows)
    write_variants(FAM, V)
    M = np.array(mats).T
    tr, sl = runs[("existing", "X2.0-P0-E1", 2.0, 0, "E1", 1.0, 250, 1)]
    T = to_trades(tr, sl)
    n_trials = len(rows)
    m = run_battery(T, risk_pct=0.01, n_trials=n_trials,
                    n_trials_source=f"{n_trials} variants run here incl. 18 prereg x 2 cost runs; ledger ~/duka/RUNS.md #9-#10",
                    trial_sharpes=srs, grid_matrix=M, pbo_splits=16, pbo_max_combos=2000, label="X2.0-P0-E1 prereg, 2023-2024 holdout")
    g = run_battery(T.assign(r_net=T["r_gross"]), risk_pct=0.01, label="gross")
    write_edge(FAM, m, T, gross_metrics=g, header="# duka_Vendor-G1: burst breakout X2.0-P0-E1 (middle prereg cell), 2023-2024 holdout (FAIL in source)",
               extra={"reproduction": "see reruns/duka_Vendor-G1/hg_check.out vs ~/duka/gold_holdout.out, gold_trail.out",
                      "R": "$/lot / (SL 2.5 x 100 oz + $8)", "risk": "1% per trade (stated; the source sizes to 3% DD)",
                      "PBO periods": "daily, S=16, 2000 combos sampled"})
    # 3D
    def mean_r(k):
        tr, sl = runs[k]; return to_trades(tr, sl)["r_net"].mean() if len(tr) else np.nan
    def sh(k):
        tr, sl = runs[k]
        if len(tr) < 5: return np.nan
        T = to_trades(tr, sl)
        return sharpe(T.groupby(T["exit_time"].dt.to_period("M"))["r_net"].sum().reindex(months, fill_value=0).to_numpy(), 12)
    for dirn, lab in ((1, "follow"), (-1, "fade")):
        Z = np.array([[sh(("new", f"X{X}-H{h}-{lab}", X, 0, f"H{h}", 1.0, 250, dirn)) for X in XN] for h in HOLDS])
        surface(FAM, f"sharpe_burst_x_hold_{lab}", XN, HOLDS, Z, "burst size X ($/oz in 10 s)", "time stop (s)", "net Sharpe (ann.)",
                f"Gold burst {lab}: {describe_surface(Z, (HOLDS.index(60), XN.index(2.0)), 'Sharpe')}", mark=(2.0, 60) if dirn > 0 else None,
                subtitle="TP 0.50 / SL 2.50 $/oz; 2023-2024; EXPLORATORY beyond the prereg cells")
    SM = [0.0, 0.5, 1.0, 1.5, 3.0]
    Zc = np.array([[mean_r(("new", f"X{X}-H60-follow-spread{s}", X, 0, "H60", s, 250, 1)) if s != 1.0 else
                    mean_r(("new", f"X{X}-H60-follow", X, 0, "H60", 1.0, 250, 1)) for X in XN] for s in SM])
    surface(FAM, "spread_x_burst_meanR", XN, SM, Zc, "burst size X", "spread multiplier", "mean net R/trade",
            f"Below zero even at zero spread on {np.mean(Zc[0] <= 0)*100:.0f}% of burst sizes", mark=(2.0, 1.0))
    yrs = ["2023H1", "2023H2", "2024H1", "2024H2"]
    Zy = np.full((4, len(XN)), np.nan)
    for j, X in enumerate(XN):
        tr, sl = runs[("new", f"X{X}-H60-follow", X, 0, "H60", 1.0, 250, 1)]
        if len(tr):
            T = to_trades(tr, sl)
            hy = T["exit_time"].dt.year.astype(str) + np.where(T["exit_time"].dt.month <= 6, "H1", "H2")
            Zy[:, j] = T.groupby(hy)["r_net"].sum().reindex(yrs).values
    surface(FAM, "halfyear_x_burst_netR", XN, yrs, Zy, "burst size X", "half-year", "net R",
            f"Negative in {np.mean(Zy[np.isfinite(Zy)] < 0)*100:.0f}% of half-year x burst cells", mark=(2.0, "2023H1"), y_is_cat=True)
    print("done", f"{time.time()-t0:.0f}s", "n_trials", n_trials, flush=True)


if __name__ == "__main__":
    main()
