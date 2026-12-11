"""Battery + variants + 3D for duka #5: volume caution filter on the night fade ('A shared'), 3 main pairs.

Input: ~/duka/night_conditions_full.csv (read-only; per-night 'pips' = result after IC spread, before the
flat 1.3-pip commission+swap cost that holdout_eval.py subtracts; rel_volume per night).
Flags: flags() imported from the local copy of holdout_eval.py (identical logic; repro check: holdout_repro.out
V0-V10 rows identical to ~/duka/holdout.out).
R = net pips / 45 (the rule's 45-pip stop). Half-size nights count 0.5 x.
Times: entry = night 23:00; exit = 04:00 next day (rule's flat time; the true exit is earlier when TP/SL hit,
so holding/exposure are UPPER BOUNDS).
Sizing for % metrics: risk per R = 3% / |max DD in R| over the scored window (the source's criterion-6 sizing).
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
sys.path.insert(0, str(Path(__file__).parent))
from battery import run_battery, key_row, sharpe, pbo_cscv, percentile_of
from report import write_edge, write_variants
from lib3d import surface, describe_surface
from holdout_eval import flags, VARIANTS

FAM = "duka_night_fade_caution"
COST = 1.3
SL = 45.0
MAIN = ["GBPCAD", "EURAUD", "USDCAD"]
f = pd.read_csv("~/duka/night_conditions_full.csv", parse_dates=["night"]).sort_values(["sym", "night"])
f = f[f["sym"].isin(MAIN)]
full = {s: g.reset_index(drop=True) for s, g in f.groupby("sym")}

ONS = [1.3, 1.5, 1.7, 2.0, 2.3, 2.6, 3.0]
NDS = [0, 1, 2, 3, 4]
COSTM = [0, 0.5, 1, 1.5, 2, 3]


def trades_for(on, nd, mode, invert=False, cost=COST, lo="2011-01-01", hi="2019-12-31"):
    parts = []
    for s, g in full.items():
        fl = flags(g["rel_volume"].values, on, nd)
        if invert:
            fl = ~fl
        m = ((g["night"] >= lo) & (g["night"] <= hi) & g["pips"].notna()).values
        size = np.where(fl, 0.0 if mode == "skip" else 0.5, 1.0)
        gg = g[m].copy()
        gg["size"] = size[m]
        gg = gg[gg["size"] > 0]
        parts.append(gg)
    t = pd.concat(parts)
    out = pd.DataFrame({
        "entry_time": t["night"] + pd.Timedelta(hours=23),
        "exit_time": t["night"] + pd.Timedelta(days=1, hours=4),
        "pair": t["sym"], "size": t["size"],
        "pips_after_spread": t["pips"],
        "r_gross": t["size"] * t["pips"] / SL,
        "cost_comm_r": t["size"] * cost / SL,
    })
    out["r_net"] = out["r_gross"] - out["cost_comm_r"]
    return out.sort_values("exit_time").reset_index(drop=True)


def monthly(t, lo, hi):
    s = t.groupby(t["exit_time"].dt.to_period("M"))["r_net"].sum()
    return s.reindex(pd.period_range(lo[:7], "2020-01" if hi.startswith("2019") else "2026-01", freq="M"), fill_value=0.0)


def bat(t, label, **kw):
    mdd = (t["r_net"].cumsum() - t["r_net"].cumsum().cummax().clip(lower=0)).min()
    risk = 0.03 / abs(mdd) if mdd < 0 else 0.01
    return run_battery(t, risk_pct=risk, label=label, cost_unit_pips=COST, **kw), risk


def main():
    configs = []  # (id, on, nd, mode, invert, source)
    for vid, (on, nd, mode) in VARIANTS.items():
        configs.append((vid, on, nd, mode, False, "existing (prereg)"))
    for on in ONS:
        for nd in NDS:
            for mode in ("skip", "half"):
                configs.append((f"N_on{on}_nd{nd}_{mode}", on, nd, mode, False, "new (EXPLORATORY)"))
            configs.append((f"N_on{on}_nd{nd}_invert", on, nd, "skip", True, "new (EXPLORATORY)"))
    n_trials = len(configs) * 2  # each config scored on the holdout window and on 2011-2025
    windows = {"holdout_2011_2019": ("2011-01-01", "2019-12-31"), "all_2011_2025": ("2011-01-01", "2025-12-31")}
    rows, mats, srs = [], {w: [] for w in windows}, []
    for cid, on, nd, mode, inv, src in configs:
        for w, (lo, hi) in windows.items():
            t = trades_for(on, nd, mode, inv, lo=lo, hi=hi)
            mo = monthly(t, lo, hi)
            mats[w].append(mo.to_numpy())
            m, risk = bat(t, cid)
            rows.append(dict(variant=cid, window=w, on=on, n_down=nd, mode=mode, invert=inv, source=src,
                             net_pips=float((t["size"] * (t["pips_after_spread"] - COST)).sum()), **key_row(m)))
            if w == "holdout_2011_2019":
                srs.append(sharpe(mo.to_numpy() * 0.01, 12) / np.sqrt(12))
    V = pd.DataFrame(rows)
    # PBO across all configs, per window
    pbo = {w: pbo_cscv(np.array(mats[w]).T, n_splits=12)["pbo"] for w in windows}
    V["pbo_family_window"] = V["window"].map(pbo)
    write_variants(FAM, V)
    srs = np.array([x for x in srs if np.isfinite(x)])
    # circular-shift null for V2 net (as holdout_eval: 2000 shifts per pair, seed 7 order differs -> own seed)
    def net_with_flags(fl_by, mode):
        tot = 0.0
        for s, g in full.items():
            m = ((g["night"] >= "2011-01-01") & (g["night"] <= "2019-12-31")).values
            gg = g[m]; fl = fl_by[s]
            size = np.where(fl, 0.0 if mode == "skip" else 0.5, 1.0) * gg["pips"].notna().values
            tot += (size * (gg["pips"].fillna(0).values - COST)).sum()
        return tot
    rng = np.random.default_rng(11)
    on, nd, mode = VARIANTS["V2"]
    base_fl = {s: flags(g["rel_volume"].values, on, nd)[((g["night"] >= "2011-01-01") & (g["night"] <= "2019-12-31")).values] for s, g in full.items()}
    real = net_with_flags(base_fl, mode)
    null = [net_with_flags({s: np.roll(v, rng.integers(len(v))) for s, v in base_fl.items()}, mode) for _ in range(2000)]
    # main: V2 (best prereg variant on the holdout by net pips; still FAIL) and V0 baseline
    for vid, sub in (("V2", ""), ("V0", "/V0_baseline")):
        on, nd, mode = VARIANTS[vid]
        t = trades_for(on, nd, mode)
        tg = t.assign(r_net=t["r_gross"])
        m, risk = bat(t, f"{vid} holdout 2011-2019 (prereg)", n_trials=n_trials,
                      n_trials_source=f"{len(configs)} configs (11 prereg V0-V10 + {len(configs)-11} new) x 2 windows; ledger: ~/duka/RUNS.md #4-#5",
                      trial_sharpes=srs, grid_matrix=np.array(mats["holdout_2011_2019"]).T, pbo_splits=12,
                      scrambled_stat=null if vid == "V2" else None, scrambled_value=real if vid == "V2" else None,
                      scrambled_name="net pips vs 2000 circular shifts of the caution flags (as holdout_eval.py)")
        g, _ = bat(tg, f"{vid} GROSS of the 1.3-pip cost (still net of IC spread)")
        write_edge(FAM + sub, m, t, gross_metrics=g, header=f"# {FAM}{sub}: {vid} on the 2011-2019 holdout (prereg; FAIL per ~/duka/holdout.out)",
                   extra={"source": "~/duka/night_conditions_full.csv; flags from holdout_eval.py copy",
                          "reproduced": "holdout_repro.out V0-V10 rows identical to ~/duka/holdout.out (tolerance 0 pips)",
                          "risk per R": f"{risk:.5f} (3% / |maxDD R|, criterion-6 sizing)",
                          "R": "net pips / 45-pip stop", "times": "exit_time = 04:00 flat time (upper bound)"})
    # 3D
    H = V[(V.window == "holdout_2011_2019")]
    sk = H[(H["mode"] == "skip") & (~H["invert"]) & H.variant.str.startswith("N_")]
    Z = sk.pivot_table(index="n_down", columns="on", values="sharpe_ann_monthly").reindex(index=NDS, columns=ONS)
    v0 = H[H.variant == "V0"]["sharpe_ann_monthly"].iloc[0]
    sel = (NDS.index(0), ONS.index(2.3))
    surface(FAM, "sharpe_on_x_ndown", ONS, NDS, Z.values, "caution ON threshold (rel_volume)", "falls needed to switch OFF",
            "net Sharpe (ann.)", f"Filter adds nothing robust: {describe_surface(Z.values, sel, 'Sharpe')}",
            mark=(2.3, 0), subtitle=f"holdout 2011-19, skip mode; V0 (no filter) Sharpe {v0:.2f}; EXPLORATORY grid")
    Zc = np.full((len(COSTM), len(ONS)), np.nan)
    for j, on in enumerate(ONS):
        t = trades_for(on, 0, "skip")
        for i, k in enumerate(COSTM):
            Zc[i, j] = (t["r_gross"] - k * t["cost_comm_r"]).mean()
    be = [np.nan]
    surface(FAM, "cost_x_on_meanR", ONS, COSTM, Zc, "caution ON threshold (n_down 0, skip)", "cost multiplier (x 1.3 pip)",
            "mean net R/trade", "Positive only below ~1x the 1.3-pip cost; every threshold crosses zero at about the same cost",
            mark=(2.3, 1), subtitle="holdout 2011-2019; spread stays inside the price path (IC 2026 profile)")
    yrs = list(range(2011, 2026))
    Zy = np.full((len(yrs), len(ONS)), np.nan)
    for j, on in enumerate(ONS):
        t = trades_for(on, 0, "skip", lo="2011-01-01", hi="2025-12-31")
        s = t.groupby(t["exit_time"].dt.year)["r_net"].sum()
        Zy[:, j] = s.reindex(yrs).values
    surface(FAM, "year_x_on_netR", ONS, yrs, Zy, "caution ON threshold (n_down 0, skip)", "year", "net R per year",
            f"Years flip sign together across thresholds ({np.mean(Zy > 0)*100:.0f}% of cells > 0): regime, not filter",
            mark=(2.3, 2015), subtitle="2011-2019 holdout + 2020-2025 seen (EXPLORATORY)")
    print(V[V.window == "holdout_2011_2019"].sort_values("sharpe_ann_monthly").tail(5)[["variant", "net_pips", "sharpe_ann_monthly"]])
    print("PBO", pbo, "V2 real", real, "null pct", percentile_of(real, null), "n configs", len(configs))


if __name__ == "__main__":
    main()
