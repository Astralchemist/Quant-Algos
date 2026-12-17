"""failed-edges fork A: battery + 3D for mega_combo, exits_regime, pockets, portfolio, grid_costs.

Usage: SURR=1 python misc_analysis.py combo|exits|pockets|portfolio|gridcosts
Inputs are the dumps written by the COPIED source scripts (reruns/<family>/), which are first compared with the
stored source outputs (CSV / .out). Everything EXPLORATORY (seen data) except the reproduction itself.
"""
import os, sys, json, math, time, pickle
from pathlib import Path
import numpy as np, pandas as pd
os.environ.setdefault("SURR", "1")
FE = Path("~/failed-edges")
sys.path.insert(0, str(FE / "metrics")); sys.path.insert(0, str(FE / "models3d")); sys.path.insert(0, str(FE / "reruns/mega_common"))
from battery import run_battery, key_row, var_hist, cvar_hist, pbo_cscv  # noqa
from report import write_edge, write_variants  # noqa
from lib3d import surface  # noqa

def cost_title(Z, CM, what="net"):
    """Data-driven title for a cost-multiplier surface (rows = cost multipliers)."""
    Z = np.asarray(Z, float); pos = np.nanmean(Z > 0) * 100
    allneg = [k for k, row in zip(CM, Z) if np.all(row[np.isfinite(row)] <= 0)]
    k0 = min(allneg) if allneg else None
    return (f"{what} > 0 on {pos:.0f}% of cells; every cell <= 0 from {k0}x cost up" if k0 is not None
            else f"{what} > 0 on {pos:.0f}% of cells; some cell stays positive at every cost level")


def share_title(Z, what):
    Z = np.asarray(Z, float)
    return f"{what} > 0 in {np.nanmean(Z > 0)*100:.0f}% of cells (min {np.nanmin(Z):.3g}, max {np.nanmax(Z):.3g})"


AS = Path("~/Development/algo-scan")
what = sys.argv[1]
t0 = time.time()
months = pd.period_range("2007-01", periods=228, freq="M")


def mser(daily):
    return daily.groupby(daily.index.to_period("M")).sum()


if what == "combo":
    D = FE / "reruns/mega_combo"
    sys.path.insert(0, str(D))
    rep = {}
    for c in ("base", "stress"):
        a = pd.read_csv(D / f"combo_{c}.csv", index_col=0); b = pd.read_csv(AS / f"mega_sweep/combo_{c}.csv", index_col=0)
        rep[c] = float(np.nanmax(np.abs(a.values - b.values)))
    streams = {c: pd.read_pickle(D / f"combo_streams_{c}.pkl") for c in ("base", "stress")}
    rows = []
    RISK = 0.005   # source: "pct columns at 0.5% risk per R"
    sel_name = "+ drawdown brake (full stack)"
    for c, rr in streams.items():
        for name, s in rr.items():
            s = s[s.index >= "2011-01-01"]
            mo = mser(s); mo.index = mo.index.to_timestamp()
            m = run_battery(periods=mo, periods_unit="R", risk_pct=RISK, label=f"{name} ({c} cost)")
            m["daily_var95_pct"] = var_hist(s.values * RISK) * 100; m["daily_cvar95_pct"] = cvar_hist(s.values * RISK) * 100
            m["worst_day_pct"] = float(s.min() * RISK * 100)
            rows.append(dict(variant_id=f"E_{c}_{name}".replace(" ", "_"), source="existing", cost=c, stream=name, **key_row(m),
                             mean_monthly_R=m["mean_monthly_R"]))
            if c == "base" and name == sel_name:
                msel, ssel = m, s
            if c == "stress" and name == sel_name:
                mstress = m
    # NEW: cost multiplier x overlay stack (needs the streams at other cost levels)
    import mega_combo as MC
    import mr_engine as E
    CM = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
    names = list(streams["base"].keys())
    Zc = np.full((len(CM), len(names)), np.nan)
    D_ = {s: MC.M.load(s) for s in MC.M.PAIRS}
    MC.scan.DATA = Path("~/Development/algo-scan/data")
    for s in ("GBPCAD", "EURCAD", "AUDCAD"):
        d = MC.scan.load(s); d["sym"] = s; MC.scan.prep_rolls(d); D_[s] = d
    f = pd.read_csv("~/duka/night_conditions_full.csv", parse_dates=["night"])
    f = f[f.sym.isin(["GBPCAD", "EURAUD", "USDCAD", "AUDCAD"]) & f.pips.notna()]
    for i, k in enumerate(CM):
        T = pd.concat([E.trades(D_[s], k, 0.15 * k, k) for s in D_], ignore_index=True)
        T = T[(T.entry >= MC.Y0) & (T.entry < MC.Y1)]
        cur = E.mtm_curve(D_, T); mr = cur.groupby(cur.index.normalize()).last().diff().fillna(0)
        ff = f.copy(); ff["R"] = (ff.pips - 1.3 * k) / 45.0
        fd = ff.groupby(ff.night.dt.normalize()).R.sum(); fd = fd[(fd.index >= MC.Y0) & (fd.index < MC.Y1)]
        raw = {"weekly_MR": mr, "night_fade": fd}
        vt = {kk: MC.vol_target(v) for kk, v in raw.items()}; ef = {kk: MC.equity_filter(v) for kk, v in vt.items()}
        rr = {"weekly_MR alone": mr, "night_fade alone": fd, "combo equal-risk": MC.combine(raw, "equal"),
              "combo inverse-vol": MC.combine(raw, "invvol"), "+ vol targeting": MC.combine(vt, "invvol"),
              "+ equity-curve filter": MC.combine(ef, "invvol"), "+ drawdown brake (full stack)": MC.dd_brake(MC.combine(ef, "invvol")),
              "dd brake only (on inv-vol)": MC.dd_brake(MC.combine(raw, "invvol"))}
        for j, nm in enumerate(names):
            x = rr[nm]; x = x[x.index >= MC.Y0]
            Zc[i, j] = x.sum() / ((x.index[-1] - x.index[0]).days / 365.25)
            if k not in (1.0,):
                mo = mser(x); mo.index = mo.index.to_timestamp()
                m = run_battery(periods=mo, risk_pct=RISK, label=f"{nm} cost x{k}")
                rows.append(dict(variant_id=f"C{i}_{nm}".replace(" ", "_"), source="new", cost=f"x{k} (MR spread/comm/swap x k, slip 0.15k; fade 1.3k pips)",
                                 stream=nm, **key_row(m), mean_monthly_R=m["mean_monthly_R"]))
        print("cost", k, time.time() - t0, flush=True)
    # NEW: overlay parameter variants on base streams
    raw = {"weekly_MR": streams["base"]["weekly_MR alone"], "night_fade": streams["base"]["night_fade alone"]}
    Wv = [60, 120, 250]; BR = [(4, 8), (8, 16), (16, 32)]
    Zo = np.full((len(BR), len(Wv)), np.nan)
    for a_, w in enumerate(Wv):
        vt = {kk: MC.vol_target(v, w) for kk, v in raw.items()}; ef = {kk: MC.equity_filter(v, w) for kk, v in vt.items()}
        comb = MC.combine(ef, "invvol")
        for b_, (l1, l2) in enumerate(BR):
            out, eq, peak = [], 0.0, 0.0
            for v in comb.values:
                dd = peak - eq; kk = 1.0 if dd < l1 else 0.5 if dd < l2 else 0.25
                r = v * kk; out.append(r); eq += r; peak = max(peak, eq)
            x = pd.Series(out, index=comb.index); x = x[x.index >= MC.Y0]
            Zo[b_, a_] = x.sum() / ((x.index[-1] - x.index[0]).days / 365.25)
            mo = mser(x); mo.index = mo.index.to_timestamp()
            m = run_battery(periods=mo, risk_pct=RISK, label=f"full stack window {w} brake {l1}/{l2}")
            rows.append(dict(variant_id=f"O_w{w}_b{l1}", source="new", cost="base", stream=f"full stack, overlay window {w}d, brake {l1}R/{l2}R",
                             **key_row(m), mean_monthly_R=m["mean_monthly_R"]))
    V = pd.DataFrame(rows); write_variants("mega_combo", V)
    msel["dsr_note"] = "no grid of trial Sharpes; n_trials = rows run here"
    from battery import deflated_sharpe
    mo = mser(ssel); msel["dsr"], msel["dsr_sr0_monthly"] = deflated_sharpe(mo.values * RISK, len(V), None)
    msel["dsr_n_trials"] = len(V); msel["repro_max_abs_diff_vs_stored_combo_csv"] = rep
    write_edge("mega_combo", msel, None, header="# mega_combo: weekly MR (19 pairs) + night fade, full overlay stack, BASE cost (EXPLORATORY)",
               extra={"selected": sel_name + " (source's final row)", "unit": "daily stream R, 0.5% equity per R (source)",
                      "stored": "~/Development/algo-scan/mega_sweep/combo_base.csv / combo_stress.csv", "stress_cost_sharpe": mstress["sharpe_ann_monthly"]})
    surface("mega_combo", "surface_cost", list(range(len(names))), CM, Zc, "stream / overlay (index)", "cost multiplier", "net R per year",
            "Combo streams: " + cost_title(Zc, CM, "net R/yr"), mark=(names.index(sel_name), 1.0),
            subtitle=" | ".join(f"{i}:{n}" for i, n in enumerate(names)), x_is_cat=False)
    surface("mega_combo", "surface_overlay", Wv, [f"{a}/{b}" for a, b in BR], Zo, "overlay window (days)", "dd brake (R)", "net R per year",
            "Overlay parameters: " + share_title(Zo, "net R/yr"), mark=(120, "8/16"), y_is_cat=True,
            subtitle="full stack, base cost, 2011-2025; EXPLORATORY")
    yrs = list(range(2011, 2026)); Zy = np.full((len(yrs), len(names)), np.nan)
    for j, nm in enumerate(names):
        x = streams["base"][nm]; yy = x.groupby(x.index.year).sum()
        for i, y in enumerate(yrs): Zy[i, j] = yy.get(y, np.nan)
    surface("mega_combo", "surface_time", list(range(len(names))), yrs, Zy, "stream / overlay (index)", "year", "net R per year",
            "Year x stream: " + share_title(Zy, "net R"), mark=(names.index(sel_name), 2018),
            subtitle=" | ".join(f"{i}:{n}" for i, n in enumerate(names)))
    print("combo done", rep, time.time() - t0)

elif what == "exits":
    D = FE / "reruns/mega_combo"
    rep = {}
    for c in ("base", "stress"):
        a = pd.read_csv(D / f"exits_{c}.csv").sort_values(["exit", "gate"]).reset_index(drop=True)
        b = pd.read_csv(AS / f"mega_sweep/exits_{c}.csv").sort_values(["exit", "gate"]).reset_index(drop=True)
        num = a.select_dtypes("number").columns
        rep[c] = float(np.nanmax(np.abs(a[num].values - b[num].values)))
    rows = []; best = None
    store = {}
    for c in ("base", "stress"):
        A = pd.read_pickle(D / f"exits_trades_{c}.pkl")
        for (xn, gn), g in A.groupby(["exit", "gate"]):
            T = pd.DataFrame(dict(pair=g.sym.values, exit_time=pd.to_datetime(g.entry.values), r_net=g.R.values)).sort_values("exit_time")
            m = run_battery(T, risk_pct=0.01, start="2011-01-01", end="2025-12-31", label=f"{xn} / {gn} / {c}")
            pick = T[T.exit_time < "2019-01-01"]; mo = pick.groupby(pick.exit_time.dt.to_period("M")).r_net.sum()
            psh = mo.mean() / mo.std()
            rows.append(dict(variant_id=f"E_{c}_{xn[:2]}_{gn[:2]}", source="existing", cost=c, exit=xn, gate=gn, pick_mo_sharpe=psh, **key_row(m)))
            store[(c, xn, gn)] = (T, m)
    V = pd.DataFrame(rows)
    b0 = V[V.cost == "base"].sort_values("pick_mo_sharpe", ascending=False).iloc[0]
    T, m = store[("base", b0.exit, b0.gate)]
    allsr = []
    for k, (T_, _) in store.items():
        mo_ = T_.groupby(T_.exit_time.dt.to_period("M")).r_net.sum(); allsr.append(mo_.mean() / mo_.std())
    m = run_battery(T, risk_pct=0.01, start="2011-01-01", end="2025-12-31", n_trials=len(V), trial_sharpes=allsr,
                    n_trials_source=f"{len(V)} exit x gate x cost rows (exits_regime.py)", label=f"weekly MR 19 pairs, {b0.exit} / {b0.gate}")
    Mx = np.array([store[k][0].groupby(store[k][0].exit_time.dt.to_period("M")).r_net.sum().reindex(pd.period_range("2011-01", "2025-12", freq="M"), fill_value=0).values
                   for k in store if k[0] == "base"]).T
    pb = pbo_cscv(Mx, 16); m["pbo"] = pb["pbo"]; m["pbo_n_configs"] = Mx.shape[1]; m["pbo_splits"] = 16; m["pbo_n_combos"] = pb["n_combos"]
    m["notes"].append("exit_time = ENTRY time: exits_regime.py keeps only entry timestamps (source books by entry)")
    m["repro_max_abs_diff_vs_stored_csv"] = rep
    write_variants("mega_combo/exits_regime", V)
    write_edge("mega_combo/exits_regime", m, T, header="# exits_regime: weekly MR 19 pairs, best pick-period exit x gate, base cost (EXPLORATORY)",
               extra={"selection": "highest pick-period (2011-18) monthly Sharpe at base cost (source sort order)", "stored": "mega_sweep/exits_base.csv"})
    ex = sorted(V.exit.unique()); gt = sorted(V.gate.unique())
    Z = np.full((len(gt), len(ex)), np.nan)
    for _, r in V[V.cost == "base"].iterrows(): Z[gt.index(r.gate), ex.index(r.exit)] = r.sharpe_ann_monthly
    surface("mega_combo_exits", "surface_sharpe", [e[:2] for e in ex], [g[:2] for g in gt], Z, "exit (X0-X4)", "gate (G0-G3)", "net Sharpe (ann.)",
            "Exit x gate: " + share_title(Z, "net Sharpe"), mark=(b0.exit[:2], b0.gate[:2]), x_is_cat=True, y_is_cat=True,
            subtitle="weekly MR 19 pairs, base cost, 2011-2025; " + "; ".join(ex) + "; EXPLORATORY")
    print("exits done", rep, time.time() - t0)

elif what in ("pockets", "portfolio"):
    D = FE / "reruns/protocol_pockets_portfolio"
    if what == "portfolio":
        S_ = pickle.load(open(D / "portfolio_series.pkl", "rb"))
        rows = []; sel = None
        for (mode, K, tag), p in S_.items():
            ser = pd.Series(p / 100.0, index=months.to_timestamp())
            chk = ser[ser.index >= "2017-01-01"]
            m = run_battery(periods=chk, periods_unit="pct", risk_pct=1.0, nw_lag=3, label=f"portfolio {mode} K={K} {tag} CHECK 2017-25")
            rows.append(dict(variant_id=f"E_{mode}_K{K}_{tag}", source="existing", cost=mode, K=K, group=tag, **key_row(m),
                             cagr_check=m["cagr_pct"]))
            if (mode, K, tag) == ("data", 20, "real"):
                sel = m
            if (mode, K, tag) == ("gross", 20, "real"):
                selg = m
        V = pd.DataFrame(rows); write_variants("protocol_pockets_portfolio/portfolio", V)
        write_edge("protocol_pockets_portfolio/portfolio", sel, None,
                   header="# Pre-registered portfolio K=20 (real), DATA cost, CHECK 2017-25 (10% vol target on discovery) - FAIL in source",
                   extra={"stored": "protocol_2026-11-08/portfolio.out", "unit": "monthly % of capital (source scaling: discovery vol 10%/yr)"},
                   gross_metrics=selg)
        modes = ["gross", "data", "prior"]; Ks = [20, 50]
        Z = np.full((len(modes), len(Ks)), np.nan)
        for _, r in V[V.group == "real"].iterrows(): Z[modes.index(r.cost), Ks.index(r.K)] = r.cagr_check
        surface("protocol_pockets_portfolio", "surface_portfolio_cost", Ks, modes, Z, "K configs", "cost mode", "CHECK CAGR %",
                "Pre-registered portfolio: " + share_title(Z, "check CAGR %"), mark=(20, "data"), y_is_cat=True,
                subtitle="pre-registered portfolio (portfolio.py), check 2017-25")
    else:
        S_ = pickle.load(open(D / "pockets_series.pkl", "rb"))
        rows = []
        for mode, d in S_.items():
            for nm in ("real_sw", "real_on", "null_sw"):
                ser = pd.Series(d[nm], index=months.to_timestamp()); chk = ser[ser.index >= "2017-01-01"]
                m = run_battery(periods=chk, periods_unit="R", risk_pct=0.01, label=f"pockets {mode} {nm}")
                rows.append(dict(variant_id=f"E_{mode}_{nm}", source="existing", cost=mode, series=nm, **key_row(m), mean_monthly_R=m["mean_monthly_R"]))
                if (mode, nm) == ("data", "real_sw"): sel = m
        # NEW: switch window W in {3,6,12,24,36} x cost mode, share of configs positive on check (S)
        import audit as A
        Ws = [3, 6, 12, 24, 36]; modes = ["gross", "data", "prior"]
        Zs = np.full((len(modes), len(Ws)), np.nan)
        chkm = A.yr >= 2017
        for i, mode in enumerate(modes):
            MO = np.vstack([A.load(mode, f)[0][~A.load(mode, f)[3]] for f in A.FAMS])
            cs = np.cumsum(np.pad(MO, ((0, 0), (1, 0))), 1)
            for j, W in enumerate(Ws):
                trail = cs[:, W:-1] - cs[:, :-W - 1]
                on = np.zeros_like(MO, bool); on[:, W:] = trail > 0
                Sw = np.where(on, MO, 0.0)
                Zs[i, j] = float((Sw[:, chkm].sum(1) > 0).mean())
                ser = pd.Series(Sw.mean(0), index=months.to_timestamp()); chk = ser[ser.index >= "2017-01-01"]
                m = run_battery(periods=chk, periods_unit="R", risk_pct=0.01, label=f"pockets W={W} {mode}")
                rows.append(dict(variant_id=f"N_{mode}_W{W}", source="new" if W != 12 else "existing(recomputed)", cost=mode, series=f"real switched W={W}",
                                 share_configs_positive_check=Zs[i, j], **key_row(m), mean_monthly_R=m["mean_monthly_R"]))
            del MO, cs
            print(mode, time.time() - t0, flush=True)
        V = pd.DataFrame(rows); write_variants("protocol_pockets_portfolio/pockets", V)
        write_edge("protocol_pockets_portfolio/pockets", sel, None,
                   header="# Pre-registered pockets: mean over 163,206 real configs of the 12-month-switched monthly R, DATA cost, CHECK 2017-25 - FAIL in source",
                   extra={"stored": "protocol_2026-11-08/pockets.out", "note": "an average of all configs is a descriptive aggregate, not a tradable book"})
        surface("protocol_pockets_portfolio", "surface_pockets", Ws, modes, Zs, "switch window W (months)", "cost mode", "share of configs positive on check",
                "Pockets switch: share of configs positive on check ranges " + f"{np.nanmin(Zs):.3f}-{np.nanmax(Zs):.3f} across W and cost", mark=(12, "data"), y_is_cat=True,
                subtitle="pockets rule: trade a config only if its trailing W months were positive; 163,206 real configs; W=12 pre-registered, others NEW")
    print(what, "done", time.time() - t0)

elif what == "gridcosts":
    D = FE / "reruns/mega_grid"
    a = pd.read_pickle(D / "grid_costs.pkl"); b = pd.read_pickle(AS / "mega_sweep/grid_costs.pkl")
    k = ["cfg", "cost", "null"]
    a["cfg"] = a.cfg.astype(str); b["cfg"] = b.cfg.astype(str)
    mm = a.merge(b, on=k, suffixes=("", "_s"))
    rep = dict(n=len(mm), max_abs_d_mean=float(np.nanmax(np.abs(mm.d_mean - mm.d_mean_s))), max_abs_c_mean=float(np.nanmax(np.abs(mm.c_mean - mm.c_mean_s))))
    a["variant_id"] = ["E_gc_%05d" % i for i in range(len(a))]; a["source"] = "existing"
    write_variants("mega_grid/grid_costs", a)
    (FE / "metrics/mega_grid/grid_costs").mkdir(parents=True, exist_ok=True)
    s = a[~a.null].groupby("cost").agg(median_disc=("d_mean", "median"), median_chk=("c_mean", "median"),
                                       pct_both_pos=("d_mean", lambda x: np.nan)).reset_index()
    for i, r in s.iterrows():
        g = a[(~a.null) & (a.cost == r.cost)]; s.loc[i, "pct_both_pos"] = 100 * ((g.d_mean > 0) & (g.c_mean > 0)).mean()
    (FE / "metrics/mega_grid/grid_costs/metrics.md").write_text("# grid_costs.py rerun (grid family at zero / realistic / worst cost)\n\n"
        f"Reproduction vs stored mega_sweep/grid_costs.pkl: {rep}\n\n" + s.to_string(index=False) + "\n\nPer-config rows: variants.csv (EXPLORATORY).\n")
    (FE / "metrics/mega_grid/grid_costs/metrics.json").write_text(json.dumps(dict(repro=rep, summary=s.to_dict("records")), indent=1, default=float))
    print("gridcosts", rep)
