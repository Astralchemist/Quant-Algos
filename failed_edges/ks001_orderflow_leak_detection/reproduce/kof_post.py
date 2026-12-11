"""Kalshi study 1 rerun (24h capture 2026-11-05/06, ~/kalshi/data, SEEN data; NOT data2): maker economics per trade.

Input: recs.csv dumped by the leaks2.py copy (taker-view markout in cents at 30/60/120/300 s for every trade with a
book snapshot within 30 s). Project definition (06-prereg/PREREGISTERED_yes_side.md, 03-findings): a passive maker
earns the 0.5c half tick and loses the taker-view markout, so maker P&L per contract at horizon h = 0.5 - markout_h (c).
Maker fee: none charged in the source; cost variants add a hypothetical maker fee k x 0.0175 p(1-p) (25% of taker).
R unit = 1 cent per contract; risk_pct = 0.0001 (stated). Only 24 h of data: monthly Sharpe/DSR/PBO are not meaningful
(reported as n/a); per-trade and hourly statistics are given instead.
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

HERE = Path(__file__).parent
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import run_battery, key_row, newey_west_t
from report import write_edge, write_variants
from lib3d import surface

FAM = "kalshi_orderflow_24h"
H = [30, 60, 120, 300]
FEEK = [0, 0.5, 1, 1.5, 2, 3]


def bucket(m):
    return pd.cut(m, [-1, 0.10, 0.35, 0.65, 0.90, 2], labels=["<0.10", "0.10-0.35", "0.35-0.65", "0.65-0.90", ">0.90"])


def main():
    r = pd.read_csv(HERE / "recs.csv")
    r["t"] = pd.to_datetime(r["ts"], unit="s")
    r["mb"] = bucket(r["m0"])
    r["city"] = r["tk"].str.split("-").str[0]
    r["fee"] = 0.0175 * r["m0"] * (1 - r["m0"]) * 100   # cents, hypothetical maker fee
    rows = []
    def mk(sel, h, feek=1.0):
        x = sel.dropna(subset=[f"mk{h}"])
        return pd.DataFrame({"entry_time": x["t"], "exit_time": x["t"] + pd.Timedelta(seconds=h), "pair": x["tk"],
                             "side": x["side"], "r_gross": 0.5 - x[f"mk{h}"], "cost_comm_r": 0 * x["fee"],
                             "r_net": 0.5 - x[f"mk{h}"]})
    filters = {"all": r, "yes_taker_only": r[r.side == "yes"], "no_taker_only": r[r.side == "no"]}
    for b in r["mb"].cat.categories:
        filters[f"mid_{b}"] = r[r.mb == b]
    for c in sorted(r.city.unique()):
        filters[f"city_{c}"] = r[r.city == c]
    filters["size_1-4"] = r[r.c < 5]; filters["size_5-99"] = r[(r.c >= 5) & (r.c < 100)]; filters["size_100+"] = r[r.c >= 100]
    filters["ex_extremes"] = r[(r.m0 >= 0.10) & (r.m0 <= 0.90)]
    for name, sel in filters.items():
        for h in H:
            t = mk(sel, h)
            if len(t) < 30:
                continue
            m = run_battery(t, risk_pct=0.0001, label=f"{name} h{h}")
            hourly = t.groupby(t["exit_time"].dt.floor("h"))["r_net"].sum()
            rows.append(dict(variant=f"{name}_h{h}", source="existing breakdown (leaks2.py)" if name in ("all", "yes_taker_only", "no_taker_only") or name.startswith(("mid_", "city_", "size_")) else "new (EXPLORATORY)",
                             filter=name, horizon_s=h, n=len(t), mean_maker_cents=t.r_net.mean(),
                             t_stat_trade=t.r_net.mean() / (t.r_net.std(ddof=1) / np.sqrt(len(t))),
                             hourly_nw_t=newey_west_t(hourly.values, 2)[0], **key_row(m)))
    V = pd.DataFrame(rows)
    write_variants(FAM, V)
    T = mk(r, 300)
    m = run_battery(T, risk_pct=0.0001, label="maker on every trade, 300 s markout, 24h seen data")
    m["notes"].append("24 h of data: Sharpe/PSR/DSR/PBO from monthly returns are not meaningful (1 month); see variants.csv t-stats")
    hourly = T.groupby(T["exit_time"].dt.floor("h"))["r_net"].sum()
    write_edge(FAM, m, None, header="# kalshi_orderflow_24h: passive maker economics (0.5c half tick - markout), 300 s, seen 24h",
               extra={"reproduction": "leaks2_repro.out vs ~/kalshi/data/final/leaks2.txt (MARKOUT table)",
                      "per-trade t": float(T.r_net.mean() / (T.r_net.std(ddof=1) / np.sqrt(len(T)))),
                      "hourly NW t (lag 2)": newey_west_t(hourly.values, 2)[0], "hours": len(hourly),
                      "R": "1 cent per contract", "maker fee": "0 (source); hypothetical 0.0175 p(1-p) in the cost surface"})
    # 3D
    cats = list(r["mb"].cat.categories)
    Z = np.array([[V[(V.filter == f"mid_{b}") & (V.horizon_s == h)].mean_maker_cents.iloc[0] if len(V[(V.filter == f"mid_{b}") & (V.horizon_s == h)]) else np.nan for b in cats] for h in H])
    surface(FAM, "horizon_x_midbucket_maker_cents", cats, H, Z, "mid-price bucket", "markout horizon (s)", "maker P&L (c/contract)",
            f"Maker edge ~0 to negative in the centre buckets; {np.mean(Z > 0)*100:.0f}% of cells > 0", x_is_cat=True,
            mark=("0.35-0.65", 300), subtitle="0.5c half tick minus taker-view markout; 24h seen data, no maker fee")
    Zf = np.array([[(0.5 - r[f"mk{h}"] - k * r["fee"]).mean() for h in H] for k in FEEK])
    surface(FAM, "fee_x_horizon_maker_cents", H, FEEK, Zf, "markout horizon (s)", "maker fee multiplier (x 0.0175 p(1-p))",
            "maker P&L (c/contract)", "Negative at every horizon even with zero maker fee" if np.nanmax(Zf[0]) <= 0 else
            "Positive only at zero fee", mark=(300, 0))
    hrs = sorted(r["hr"].unique())
    Zh = np.array([[(0.5 - r.loc[r.hr == hh, f"mk{h}"]).mean() for h in H] for hh in hrs])
    surface(FAM, "hour_x_horizon_maker_cents", H, hrs, Zh, "markout horizon (s)", "hour (UTC)", "maker P&L (c/contract)",
            f"Hour-of-day dominates: {np.mean(Zh > 0)*100:.0f}% of hour x horizon cells > 0 (single day: no replication)", mark=(300, 23))
    print(V[V.horizon_s == 300][["variant", "n", "mean_maker_cents", "t_stat_trade"]].to_string())


if __name__ == "__main__":
    main()
