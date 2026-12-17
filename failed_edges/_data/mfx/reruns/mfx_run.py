"""Metric battery on MyFxBook vendor trade lists (pull #1 systems/<slug>/trades.csv and pull #2 full histories).

Read-only on ~/myfxbook-algos. Parser copied to this dir (parse_myfxbook.py, sha256 in RUN.md).

R definition (stated): R_acct = trade profit (account ccy, as traded incl. the vendor's lot scaling)
divided by the median |profit| of the system's losing trades. Variant R_lot uses profit/lots instead
(removes lot scaling, i.e. martingale / compounding). Risk per R for % metrics: 1% of equity (no stop is
published, so the vendor's real risk per trade is unknown).
Costs: vendor P&L is already net of the vendor's spread/commission/swap; gross is not separable.
Cost-add variants (EXPLORATORY): subtract k extra pips per trade, k in {0,0.5,1,1.5,2,3}, converted with the
system's median $/lot/pip (per symbol).
DSR trials: pull #1 screened 11 leaderboard systems (`~/myfxbook-algos/candidates.csv`, 11 rows, METHOD.md),
pull #2 screened 53 (`pull2/screen.csv`, 53 rows); n_trials = 11 + 53 = 64 public systems looked at, plus the
6 cost-add variants x per-lot/account variants run here per system (12) -> 76.
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
sys.path.insert(0, str(Path(__file__).parent))
from battery import run_battery, key_row
from report import write_edge, write_variants
from lib3d import surface
import parse_myfxbook as P

SRC = Path("~/myfxbook-algos")
N_TRIALS = 64 + 12
COSTS = [0, 0.5, 1, 1.5, 2, 3]


def load_pull1(slug):
    t = pd.read_csv(SRC / "systems" / slug / "trades.csv")
    return t


def load_pull2(slug):
    rows = P.trades(SRC / "pull2" / slug)
    return pd.DataFrame(rows)


def prep(t):
    t = t.copy()
    t["entry_time"] = pd.to_datetime(t["open_server"])
    t["exit_time"] = pd.to_datetime(t["close_server"])
    for c in ["lots", "pips", "profit"]:
        t[c] = pd.to_numeric(t[c], errors="coerce")
    if t["profit"].isna().all() and t["pips"].notna().any():
        # profit column hidden by the vendor: fall back to pips per trade, 1 unit per position (stated in metrics.md)
        t["profit"] = t["pips"]; t["lots"] = 1.0; t["r_basis"] = "pips"
    t = t.dropna(subset=["profit", "exit_time", "entry_time"])
    t = t[t["lots"].fillna(0) > 0] if t["lots"].notna().any() else t
    return t.sort_values("exit_time").reset_index(drop=True)


def rdef(t, per_lot):
    p = t["profit"] / t["lots"] if per_lot else t["profit"]
    loss = -p[p < 0]
    unit = float(loss.median()) if len(loss) else float(p.abs().median())
    return p / unit, unit


def main():
    systems = []
    for d in sorted((SRC / "systems").iterdir()):
        if (d / "trades.csv").exists():
            systems.append(("p1", d.name))
    for d in ["Vendor-T1", "Vendor-G1-M30", "Vendor-F1-EURAUD", "Vendor-G3", "Vendor-C1",
              "Vendor-F3", "Vendor-C2"]:
        systems.append(("p2", d))
    summary = []
    for src, slug in systems:
        try:
            raw = load_pull1(slug) if src == "p1" else load_pull2(slug)
            t = prep(raw)
        except Exception as e:
            summary.append(dict(system=slug, source=src, error=str(e)[:200])); continue
        name = f"mfx_{slug}" if src == "p1" else f"mfx_p2_{slug}"
        if len(t) < 10 or t["profit"].abs().sum() == 0:
            summary.append(dict(system=name, source=src, n=len(t), error="too few trades / profit hidden")); continue
        r, unit = rdef(t, per_lot=False)
        tr = pd.DataFrame({"entry_time": t["entry_time"], "exit_time": t["exit_time"], "pair": t["symbol"],
                           "side": t["side"], "lots": t["lots"], "pips": t["pips"], "profit": t["profit"],
                           "r_net": r})
        m = run_battery(tr, risk_pct=0.01, n_trials=N_TRIALS,
                        n_trials_source="64 public systems screened (candidates.csv 11 + pull2/screen.csv 53) + 12 variants run here",
                        label=f"{slug} vendor trades (R = profit / median losing trade, account ccy)")
        rows = []
        mm = {}
        for per_lot in (False, True):
            rr, u = rdef(t, per_lot)
            p = t["profit"] / t["lots"] if per_lot else t["profit"]
            # $ per pip per (lot or position) by symbol, from trades with |pips| >= 1
            ok = t["pips"].abs() >= 1
            dpp = (p[ok] / t["pips"][ok]).groupby(t["symbol"][ok]).median()
            for k in COSTS:
                cpp = t["symbol"].map(dpp).fillna(dpp.median() if len(dpp) else 0).abs()
                rk = rr - k * cpp / u
                tk = tr.assign(r_net=rk.values)
                mk = run_battery(tk, risk_pct=0.01, n_trials=N_TRIALS, n_trials_source="as main",
                                 label=f"{slug} per_lot={per_lot} extra cost {k} pips")
                row = dict(variant=f"{'lot' if per_lot else 'acct'}_c{k}", source="new (EXPLORATORY)" if k or per_lot else "existing (vendor trades as traded)",
                           r_def="profit/lots" if per_lot else "profit", extra_cost_pips=k, **key_row(mk))
                rows.append(row); mm[(per_lot, k)] = mk
        write_variants(name, rows)
        extra = {"source file": str(SRC / ("systems/" + slug + "/trades.csv" if src == "p1" else "pull2/" + slug + "/hist")),
                 "R unit (median losing trade, account ccy)": unit,
                 "label": "vendor's live/claimed trades; costs inside vendor P&L, gross not separable"}
        write_edge(name, m, tr, header=f"# {name}: vendor trade battery (NET of vendor costs)", extra=extra)
        # 3D: extra cost x holding bucket x mean R
        hrs = (t["exit_time"] - t["entry_time"]).dt.total_seconds() / 3600
        qs = np.unique(np.quantile(hrs, [0, .2, .4, .6, .8, 1.0]))
        if len(qs) >= 3:
            b = np.clip(np.searchsorted(qs, hrs, side="right") - 1, 0, len(qs) - 2)
            labels = [f"{qs[i]:.1f}-{qs[i+1]:.1f}h" for i in range(len(qs) - 1)]
            ok = t["pips"].abs() >= 1
            dpp = (t["profit"][ok] / t["pips"][ok]).groupby(t["symbol"][ok]).median()
            cpp = t["symbol"].map(dpp).fillna(dpp.median() if len(dpp) else 0).abs()
            Z = np.full((len(COSTS), len(labels)), np.nan)
            for i, k in enumerate(COSTS):
                rk = r - k * cpp / unit
                for j in range(len(labels)):
                    s = rk[b == j]
                    if len(s):
                        Z[i, j] = s.mean()
            pos = np.mean(Z[0] > 0) if np.isfinite(Z[0]).any() else 0
            be = None
            mean0 = r.mean(); slope = (cpp / unit).mean()
            be = mean0 / slope if slope > 0 else float("nan")
            title = (f"{slug}: mean R {mean0:+.3f}/trade as traded; breaks even at +{be:.1f} extra pips"
                     if mean0 > 0 else f"{slug}: negative even at the vendor's own cost")
            surface(name, "cost_x_holding_meanR", labels, COSTS, Z, "holding-time bucket (quintiles)", "extra cost (pips/trade)",
                    "mean net R/trade", title, zero_plane=True, x_is_cat=True,
                    subtitle="EXPLORATORY: vendor trades re-costed; holding is observed, not a parameter")
        summary.append(dict(system=name, source=src, n=m["n_trades"], expectancy_R=m["expectancy_R"],
                            sharpe=m["sharpe_ann_monthly"], dsr=m.get("dsr"), max_dd_R=m["max_dd_R"],
                            r_unit=unit, first=m["period_start"], last=m["period_end"]))
    pd.DataFrame(summary).to_csv(Path(__file__).parent / "summary.csv", index=False)
    print(pd.DataFrame(summary).to_string())


if __name__ == "__main__":
    main()
