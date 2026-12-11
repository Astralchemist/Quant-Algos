"""Kalshi study 3 (forecast vs market, pre-registered, REJECTED): rerun + battery + EXPLORATORY variants.

Uses compare.py COPIED here (H patched to ~/kalshi/forecast, read-only inputs: fcst/, cli/, candles/;
never ~/kalshi/data2). Reproduction target: ~/kalshi/04-raw-outputs/forecast_vs_market_20261109_1317.txt
(HOLDOUT n=10654 mean -2.62c, DISCOVERY n=7580 -3.24c, null 95th -1.84c).
R definition: P&L per contract / price paid (the stake is the whole risk of a 1-contract binary).
Equity: each contract stakes 0.1% of equity (risk_pct = 0.001) - stated sizing, not from the source.
Entry time = decision timestamp; exit time = 23:59 local standard time of the event date (settlement day).
Gross = payout - price; cost = Kalshi taker fee 0.07 p (1-p) (fees-rounded-up variant reported separately).
"""
import sys, math, datetime as dt, collections, random
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
import compare as C
from battery import run_battery, key_row, sharpe, pbo_cscv, percentile_of
from report import write_edge, write_variants
from lib3d import surface, describe_surface

FAM = "kalshi_forecast"
RISK = 0.001


def decisions_ts(E):
    R = []
    for e in E:
        s, D = e["s"], e["D"]
        for lead, day, hour in ((2, D - dt.timedelta(days=1), 12), (1, D, 8)):
            f = C.FC[(s, lead)].get(D); c = C.calib(s, lead, D)
            if f is None or c is None:
                continue
            tz = dt.timezone(dt.timedelta(hours=-C.OFF[s]))
            ts = int(dt.datetime(day.year, day.month, day.day, hour, tzinfo=tz).timestamp())
            qs = [C.quotes_at(b, ts) for b in e["buckets"]]
            if all(a is None and b is None for a, b in qs):
                continue
            exit_utc = dt.datetime(D.year, D.month, D.day, 23, 59, tzinfo=tz).astimezone(dt.timezone.utc).replace(tzinfo=None)
            R.append(dict(e=e, lead=lead, f=f, m=c[0], sd=c[1], qs=qs,
                          ts=dt.datetime.fromtimestamp(ts, dt.timezone.utc).replace(tzinfo=None), exit=exit_utc))
    return R


def trades(R, edge=0.05, sdk=1.0, feek=1.0, sides=("yes", "no"), leads=(1, 2), fsub=None, pmin=0.03, pmax=0.97):
    out = []
    for i, r in enumerate(R):
        if r["lead"] not in leads:
            continue
        f = r["f"] if fsub is None else fsub[i]
        if f is None:
            continue
        mu = f + r["m"]; sd = r["sd"] * sdk
        for b, (bid, ask) in zip(r["e"]["buckets"], r["qs"]):
            p = C.bucket_p(b, mu, sd)
            if "yes" in sides and ask is not None and pmin <= ask <= pmax and p - ask - C.fee(ask) >= edge:
                win = 1.0 if b["win"] else 0.0
                out.append((r["ts"], r["exit"], r["e"]["ev"], r["e"]["hold"], r["lead"], "yes", ask, win - ask, C.fee(ask) * feek, r["e"]["s"]))
            if "no" in sides and bid is not None and pmin <= bid <= pmax:
                na = 1 - bid
                if (1 - p) - na - C.fee(na) >= edge:
                    win = 0.0 if b["win"] else 1.0
                    out.append((r["ts"], r["exit"], r["e"]["ev"], r["e"]["hold"], r["lead"], "no", na, win - na, C.fee(na) * feek, r["e"]["s"]))
    t = pd.DataFrame(out, columns=["entry_time", "exit_time", "event", "holdout", "lead", "side", "price", "gross_usd", "fee_usd", "city"])
    t["net_usd"] = t["gross_usd"] - t["fee_usd"]
    t["r_net"] = t["net_usd"] / t["price"]
    t["r_gross"] = t["gross_usd"] / t["price"]
    t["cost_comm_r"] = t["fee_usd"] / t["price"]
    return t.sort_values("exit_time").reset_index(drop=True)


def main():
    E, stats = C.load_events()
    R = decisions_ts(E)
    T = trades(R)
    lines = [f"events {len(E)}, decisions {len(R)}, trades {len(T)}"]
    for name, hold in (("DISCOVERY", False), ("HOLDOUT", True)):
        x = T[T.holdout == hold]
        lines.append(f"{name} n={len(x)} mean P&L {x.net_usd.mean()*100:+.2f}c/contract")
    # null (as compare.py: shuffled-date forecast, 200 draws, same seed and draw order)
    rng = random.Random(C.SEED); nullm = []
    for _ in range(C.NNULL):
        fsub = []
        for r in R:
            fc = C.FC[(r["e"]["s"], r["lead"])]; D = r["e"]["D"]
            cands = [D + dt.timedelta(days=k) for k in range(-30, 31) if k != 0 and (D + dt.timedelta(days=k)) in fc]
            fsub.append(fc[rng.choice(cands)] if cands else None)
        tn = trades(R, fsub=fsub)
        tn = tn[tn.holdout]
        nullm.append(tn.net_usd.mean() if len(tn) else 0.0)
    lines.append(f"NULL holdout median {np.median(nullm)*100:+.2f}c 95th {np.percentile(nullm,95)*100:+.2f}c")
    (HERE / "forecast_repro.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    H = T[T.holdout]
    # variants
    EDGES = [0.0, 0.02, 0.05, 0.08, 0.12, 0.2]
    SDK = [0.8, 1.0, 1.2, 1.5, 2.0]
    FEEK = [0, 0.5, 1, 1.5, 2, 3]
    rows, mats, srs = [], [], []
    days = pd.period_range("2025-09", "2026-11", freq="M")
    dmat_idx = pd.date_range("2025-09-01", "2026-11-08", freq="D")
    def daily(t):
        s = t.groupby(t["exit_time"].dt.normalize())["r_net"].sum()
        return s.reindex(dmat_idx, fill_value=0.0).to_numpy()
    grid = {}
    for e in EDGES:
        for k in SDK:
            for leads in ((1, 2), (1,), (2,)):
                for sides in (("yes", "no"), ("yes",), ("no",)):
                    t = trades(R, e, k, 1.0, sides, leads)
                    if len(t) < 30:
                        continue
                    grid[(e, k, leads, sides)] = t
                    th = t[t.holdout]
                    m = run_battery(th, risk_pct=RISK, label="")
                    src = "existing (prereg)" if (e, k, leads, sides) == (0.05, 1.0, (1, 2), ("yes", "no")) else "new (EXPLORATORY)"
                    rows.append(dict(variant=f"edge{e}_sd{k}_lead{''.join(map(str,leads))}_{'+'.join(sides)}", source=src,
                                     edge=e, sd_scale=k, leads=str(leads), sides="+".join(sides),
                                     holdout_mean_c=th.net_usd.mean() * 100, discovery_mean_c=t[~t.holdout].net_usd.mean() * 100, **key_row(m)))
                    mats.append(daily(t)); srs.append(sharpe(daily(t), 1))
    n_trials = len(rows)
    write_variants(FAM, rows)
    M = np.array(mats).T
    real_null = percentile_of(H.net_usd.mean(), nullm)
    m = run_battery(H, risk_pct=RISK, n_trials=n_trials,
                    n_trials_source=f"{n_trials} variants run here (1 prereg rule + edge x sd x lead x side grid); prereg: ~/kalshi/forecast/PREREGISTERED_forecast_vs_market.md",
                    trial_sharpes=srs, grid_matrix=M, pbo_splits=16, pbo_max_combos=2000, scrambled_stat=nullm,
                    scrambled_value=H.net_usd.mean(), scrambled_name="holdout mean $/contract vs 200 shuffled-date forecasts (compare.py null)",
                    label="prereg rule, HOLDOUT 2026-04-01..2026-11-07")
    g = run_battery(H.assign(r_net=H.r_gross), risk_pct=RISK, label="gross of taker fee")
    write_edge(FAM, m, H, gross_metrics=g, header="# kalshi_forecast: pre-registered forecast-vs-market rule, HOLDOUT (REJECTED in source)",
               extra={"reproduction": (HERE / "forecast_repro.out").read_text().replace("\n", "; "),
                      "source headline": "HOLDOUT n=10654 -2.62c; DISCOVERY n=7580 -3.24c; null 95th -1.84c (04-raw-outputs/forecast_vs_market_20261109_1317.txt)",
                      "R": "P&L per contract / price paid; 0.1% equity per contract", "PBO periods": "daily, S=16, 2000 of 12870 combos sampled"})
    # discovery battery too
    md = run_battery(T[~T.holdout], risk_pct=RISK, label="prereg rule, DISCOVERY")
    write_edge(FAM + "/discovery", md, None, header="# kalshi_forecast: DISCOVERY 2025-09..2026-03")
    # 3D: edge x sd -> holdout mean c ; fee mult x edge ; month x edge
    Z = np.array([[grid[(e, k, (1, 2), ("yes", "no"))].query("holdout").net_usd.mean() * 100 if (e, k, (1, 2), ("yes", "no")) in grid else np.nan for e in EDGES] for k in SDK])
    surface(FAM, "edge_x_sd_holdout_cents", EDGES, SDK, Z, "required edge (p - ask - fee)", "model sd scale", "holdout mean P&L (c/contract)",
            f"Negative everywhere: {describe_surface(Z, (SDK.index(1.0), EDGES.index(0.05)), 'P&L')}", mark=(0.05, 1.0),
            subtitle="EXPLORATORY around the frozen rule (edge 0.05, sd x1)")
    Zf = np.full((len(FEEK), len(EDGES)), np.nan)
    for j, e in enumerate(EDGES):
        t = grid.get((e, 1.0, (1, 2), ("yes", "no")))
        if t is None:
            continue
        th = t[t.holdout]
        for i, fk in enumerate(FEEK):
            Zf[i, j] = (th.gross_usd - fk * th.fee_usd).mean() * 100
    surface(FAM, "fee_x_edge_holdout_cents", EDGES, FEEK, Zf, "required edge", "fee multiplier", "holdout mean P&L (c/contract)",
            f"Loses even at zero fee: gross {Zf[0, EDGES.index(0.05)]:+.2f}c at the frozen edge", mark=(0.05, 1))
    mon = [str(p) for p in days]
    Zm = np.full((len(days), len(EDGES)), np.nan)
    for j, e in enumerate(EDGES):
        t = grid.get((e, 1.0, (1, 2), ("yes", "no")))
        if t is None:
            continue
        s = t.groupby(t.exit_time.dt.to_period("M"))["net_usd"].sum()
        Zm[:, j] = s.reindex(days).values
    surface(FAM, "month_x_edge_net_usd", EDGES, mon, Zm, "required edge", "month", "net $ (1 contract/signal)",
            f"Negative in {np.mean(Zm[np.isfinite(Zm)] < 0)*100:.0f}% of month x edge cells", mark=(0.05, "2026-04"), y_is_cat=True)
    print("n_trials", n_trials, "null pct", real_null)


if __name__ == "__main__":
    main()
