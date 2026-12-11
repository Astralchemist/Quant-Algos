"""duka #12 gold burst v2 (Octa ticks 2016-07..2022) and #14 silver burst fade (Octa XAGUSD 2016-07..2026-10):
the Octa tick exports (~/.mt5wine/.../Octa Markets MetaTrader 5/MQL5/Files/{gold_bin,xag_bin}) NO LONGER EXIST
on the research server (checked 2026-11-12), so no rerun / trade list is possible. Everything here is COPIED from the stored
outputs ~/duka/gold_v2.out and ~/duka/silver.out (per-variant trades, net $/lot, $/trade, per-year $/lot,
normal and stress runs). Only yearly P&L exists, so the battery is reduced to yearly statistics.
"""
import ast, re, sys, json
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import sharpe, pbo_cscv, newey_west_t, to_jsonable, pct_positive, max_drawdown
from report import write_variants
from lib3d import surface

ROOT = Path("~/failed-edges")


def parse(path, name_re):
    rows, mode = [], None
    for line in open(path, errors="ignore"):
        if "spread x1.0" in line:
            mode = "normal"
        elif "spread x2.0" in line:
            mode = "stress"
        m = re.match(name_re, line)
        if m and mode:
            yr = ast.literal_eval(line[line.index("{"):line.index("}") + 1])
            nums = line[:line.index("{")].split()
            rows.append(dict(variant=nums[0], cost=mode, line=line.strip(), yearly=yr))
    return rows


def family(fam, path, name_re, cols, sizes, title_word):
    rows = parse(path, name_re)
    out = []
    for r in rows:
        toks = r["line"][:r["line"].index("{")].split()
        d = dict(zip(cols, toks))
        y = pd.Series(r["yearly"], dtype=float)
        d.update(variant=r["variant"], cost_run=r["cost"], source="existing (prereg, stored output)",
                 yearly_usd_per_lot=json.dumps({int(k): float(v) for k, v in r["yearly"].items()}),
                 pos_years=int((y > 0).sum()), n_years=len(y), sharpe_annual_from_yearly=sharpe(y.values, 1),
                 nw_t_yearly=newey_west_t(y.values, 1)[0], max_dd_usd_per_lot=max_drawdown(np.cumsum(y.values)))
        out.append(d)
    V = pd.DataFrame(out)
    write_variants(fam, V)
    normal = V[V.cost_run == "normal"]
    Y = np.array([list(json.loads(s).values()) for s in normal.yearly_usd_per_lot]).T
    pb = pbo_cscv(Y, n_splits=min(len(Y) - (len(Y) % 2), 10))
    best = normal.assign(pt=normal["per_trade"].astype(float)).sort_values("pt").iloc[-1]
    m = dict(label=f"{fam}: best stored variant by $/trade, normal costs = {best.variant}",
             n_trades=int(best.trades), net_usd_per_lot=float(best.net), usd_per_trade=float(best.per_trade),
             win_rate=best.win, pos_years=f"{best.pos_years}/{best.n_years}",
             sharpe_annual_from_yearly=best.sharpe_annual_from_yearly, max_dd_usd_per_lot=best.max_dd_usd_per_lot,
             dsr=None, dsr_note="not computable: no monthly or trade-level returns survive (tick data deleted)",
             pbo_yearly=pb["pbo"], pbo_splits=pb["n_combos"], n_variants=len(normal), n_trials_ledger=sizes,
             source=str(path))
    d = ROOT / "metrics" / fam
    (d / "metrics.json").write_text(json.dumps({"net": to_jsonable(m)}, indent=1))
    md = [f"# {fam}: stored-output battery (reduced; tick data deleted)", "", "| Metric | Value |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in to_jsonable(m).items()]
    md += ["", "Every number is copied or computed from " + str(path) + " (normal-cost table). The Octa tick exports",
           "are gone from the research server, so trade lists, monthly returns, MAE/MFE, DSR and cost breakdown cannot be produced."]
    (d / "metrics.md").write_text("\n".join(md) + "\n")
    return V


def g(V, var, col):
    x = V[V.variant == var]
    return float(x[col].iloc[0]) if len(x) else np.nan


def main():
    # gold burst v2: X{2.0,3.0} x E{4..7}
    cols = ["variant", "trades", "per_mo", "win", "net", "per_trade", "p_holm", "pos_y", "worst_yr_pct", "hold_min"]
    V = family("duka_gold_burst_v2", "~/duka/gold_v2.out", r"^X\d\.\d-E\d\s", cols, 8, "gold v2")
    XS, ES = ["2.0", "3.0"], ["E4", "E5", "E6", "E7"]
    for cost in ("normal", "stress"):
        pass
    N = V[V.cost_run == "normal"]; S = V[V.cost_run == "stress"]
    Z = np.array([[g(N, f"X{x}-{e}", "per_trade") for e in ES] for x in XS])
    surface("duka_gold_burst_v2", "usd_per_trade_X_x_exit", ES, [float(x) for x in XS], Z, "exit (E4-E7)", "burst X ($/oz)",
            "net $/lot per trade", "Every prereg cell loses $37-$53 per trade: no plateau, no cell near zero", x_is_cat=True,
            subtitle="copied from ~/duka/gold_v2.out (Octa 2016-07..2022), tick data deleted")
    Zc = np.array([[g(N, f"X2.0-{e}", "per_trade") for e in ES], [g(S, f"X2.0-{e}", "per_trade") for e in ES]])
    surface("duka_gold_burst_v2", "cost_x_exit_usd_per_trade", ES, [1.0, 2.0], Zc, "exit", "spread multiplier (x2 = stress, 1000 ms)",
            "net $/lot per trade", "Negative at both cost levels; doubling spread barely moves it (signal, not cost)", x_is_cat=True)
    yrs = list(range(2016, 2023))
    Zy = np.array([[json.loads(N[N.variant == f"X2.0-{e}"].yearly_usd_per_lot.iloc[0]).get(str(y), np.nan) for e in ES] for y in yrs])
    surface("duka_gold_burst_v2", "year_x_exit_usd", ES, yrs, Zy, "exit", "year", "net $/lot", "Every year negative for X2.0 (0/7 positive years in every exit)", x_is_cat=True)
    # silver fade: X{0.12,0.20} x H{30,60,120}
    cols = ["variant", "first", "trades", "per_mo", "win", "net", "per_trade", "bp_per_trade", "p_holm", "pos_y", "worst_yr_pct"]
    V = family("duka_silver_fade", "~/duka/silver.out", r"^X0\.\d+%-H\d+s\s", cols, 6, "silver")
    N = V[V.cost_run == "normal"]; S = V[V.cost_run == "stress"]
    XS, HS = ["0.12%", "0.20%"], ["H30s", "H60s", "H120s"]
    Z = np.array([[g(N, f"X{x}-{h}", "per_trade") for h in HS] for x in XS])
    surface("duka_silver_fade", "usd_per_trade_X_x_hold", [30, 60, 120], [0.12, 0.20], Z, "hold (s)", "burst X (% of price)",
            "net $/lot per trade", "Fading silver bursts loses in all 6 cells; longer holds lose less, none reaches zero")
    Zc = np.array([[g(N, f"X0.20%-{h}", "per_trade") for h in HS], [g(S, f"X0.20%-{h}", "per_trade") for h in HS]])
    surface("duka_silver_fade", "cost_x_hold_usd_per_trade", [30, 60, 120], [1.0, 2.0], Zc, "hold (s)", "spread multiplier",
            "net $/lot per trade", "Stress costs double the loss; normal costs already negative")
    yrs = list(range(2016, 2027))
    Zy = np.array([[json.loads(N[N.variant == f"X0.20%-{h}"].yearly_usd_per_lot.iloc[0]).get(str(y), np.nan) for h in HS] for y in yrs])
    surface("duka_silver_fade", "year_x_hold_usd", [30, 60, 120], yrs, Zy, "hold (s)", "year", "net $/lot",
            "Negative in nearly every year; 2026 the only clearly positive year")


if __name__ == "__main__":
    main()
