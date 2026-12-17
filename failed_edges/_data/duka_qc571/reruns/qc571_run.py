"""duka #8: QC #571 'Gold NY Session Trend Breakout' port. Battery on the stored trade lists + EXPLORATORY grid.

Part 1 (light): ~/duka/qc571_*.csv trade lists (written by sim_571.py --trades_out, RUNS.md #8).
  'net'/'gross' = fractional return on equity per trade at 571's native sizing (risk 3.2% of equity at the
  2.5-ATR stop, strategy_kit.FixedLeverage), so R = net / 0.032 and risk per R = 3.2%.
Part 2 (heavy, `grid`): copies of strategy_kit.py / kit_explore_571.py / kit_null_571.py logic on IC gold H1
  (~/vendor-F1-research/h1_XAUUSD.csv, 2016-2026, SEEN data for 571 per ~/duka/DATA_LEDGER.md): the 11 kit adapters,
  a stop x target grid (follow and fade), a cost-multiplier x target grid, session windows, and the random-entry null.
"""
import sys, time
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, "~/failed-edges/metrics"); sys.path.insert(0, "~/failed-edges/models3d")
from battery import run_battery, key_row, sharpe, pbo_cscv, percentile_of
from report import write_edge, write_variants
from lib3d import surface, describe_surface

FAM = "duka_qc571"
RISK = 0.032


def from_list(f):
    t = pd.read_csv(f, parse_dates=["entry", "exit"])
    return pd.DataFrame({"entry_time": t["entry"], "exit_time": t["exit"], "side": t["side"],
                         "r_net": t["net"] / RISK, "r_gross": t["gross"] / RISK})


def part1():
    rows = []
    for f in sorted(Path("~/duka").glob("qc571_*.csv")):
        t = from_list(f)
        m = run_battery(t, risk_pct=RISK, label=f.stem)
        rows.append(dict(variant=f.stem, source="existing (sim_571.py trade list)", **key_row(m)))
    return rows


def kit_runs():
    import strategy_kit as K
    h = K.load_h1("~/vendor-F1-research/h1_XAUUSD.csv", 0.01)
    d = K.daily_from(h)
    base_costs = dict(spread=0.30, comm_frac=8.0 / (100 * 2000) / 2, swap_long=-52.217 * 0.01, swap_short=36.0 * 0.01)
    start = K.pd.Timestamp("2016-01-01")

    class BracketP(K.Bracket571):
        def __init__(self, sl=2.5, tp=9.5):
            self.sl, self.tp = sl, tp

        def open(self, x, side, size):
            c, a = x.c[x.i], x.atr[x.i]
            return K.Position(side, c, x.t, size, c - side * a * self.sl, c + side * a * self.tp, [(c, size)],
                              dict(be=False, sc=False, tr=False))

    class CoreP(K.Core571):
        def __init__(self, fade=False, h0=7, h1=13):
            self.fade, self.h0, self.h1 = fade, h0, h1
            self.last_dom = -1

        def signal(self, x):
            t = x.t
            if not (self.h0 <= t.hour <= self.h1):
                return 0
            # reuse the native rule by faking the session hour check
            s = K.Core571.signal(self, _Shift(x, self.h0))
            return -s if self.fade else s

    class _Shift:
        """Wrap Ctx so Core571's 07-13 session test passes for a moved session (hour mapped into 7..13)."""
        def __init__(self, x, h0):
            self._x = x
            self.t = x.t if 7 <= x.t.hour <= 13 else x.t.replace(hour=10)

        def __getattr__(self, k):
            return getattr(self._x, k)

    def go(core, filters, ex, cm=1.0):
        c = K.Costs(spread=base_costs["spread"] * cm, comm_frac=base_costs["comm_frac"] * cm,
                    swap_long=base_costs["swap_long"] * cm if base_costs["swap_long"] < 0 else base_costs["swap_long"],
                    swap_short=base_costs["swap_short"] * cm if base_costs["swap_short"] < 0 else base_costs["swap_short"])
        if hasattr(core, "last_dom"):
            core.last_dom = -1
        tr, eq = K.run(h, d, core, K.FixedLeverage(), filters, ex, c, start=start)
        if tr is None or len(tr) == 0:
            return pd.DataFrame(columns=["entry_time", "exit_time", "r_net", "r_gross"])
        return pd.DataFrame({"entry_time": tr["entry"], "exit_time": tr["exit"], "side": tr["side"],
                             "r_net": tr["net"] / RISK, "r_gross": tr["gross"] / RISK})

    B = K.Bracket571
    runs = {}
    adapters = {
        "baseline (original)": ([], B()), "+ same-day close 16:00": ([], K.SameDayClose(B(), 16)),
        "+ same-day close, keep runners past BE": ([], K.SameDayClose(B(), 16, keep_if_be=True)),
        "+ no pyramid add": ([], K.NoAdd()), "+ long only": ([K.LongOnly()], B()),
        "+ trend strength": ([K.TrendStrength(0.03)], B()), "+ burst confirm": ([K.BurstConfirm(0.5)], B()),
        "+ pause": ([K.Pause(24)], B()), "+ no Friday": ([K.NoFriday()], B()),
        "+ vendor-style trail exit": ([], K.VendorTrail()),
        "+ vendor trail + same-day close": ([], K.SameDayClose(K.VendorTrail(), 16)),
    }
    t0 = time.time()
    for name, (flt, ex) in adapters.items():
        runs[("adapter", name)] = go(K.Core571(), flt, ex)
    print("adapters", time.time() - t0, flush=True)
    SLS, TPS = [1.5, 2.0, 2.5, 3.0, 4.0], [3, 5, 7, 9.5, 12, 15]
    for fade in (False, True):
        for sl in SLS:
            for tp in TPS:
                runs[("grid", fade, sl, tp)] = go(CoreP(fade), [], BracketP(sl, tp))
    print("grid", time.time() - t0, flush=True)
    for cm in [0, 0.5, 1, 1.5, 2, 3]:
        for tp in TPS:
            runs[("cost", cm, tp)] = go(CoreP(False), [], BracketP(2.5, tp), cm)
    for h0, h1 in [(7, 13), (3, 6), (8, 11), (12, 16)]:
        runs[("session", h0, h1)] = go(CoreP(False, h0, h1), [], B())
    print("cost+session", time.time() - t0, flush=True)
    ref = runs[("adapter", "baseline (original)")]
    ref_tr = pd.DataFrame({"entry": ref["entry_time"], "exit": ref["exit_time"], "side": ref["side"],
                           "net": ref["r_net"] * RISK})
    c = K.Costs(**base_costs)
    totals, p = K.random_null(h, d, ref_tr, K.FixedLeverage(), K.Bracket571, c, n_sims=200, start=start)
    print("null", time.time() - t0, p, flush=True)
    return runs, totals, p, SLS, TPS


def monthly(t):
    if len(t) == 0:
        return pd.Series(0.0, index=pd.period_range("2016-01", "2026-11", freq="M"))
    s = t.groupby(pd.to_datetime(t["exit_time"]).dt.to_period("M"))["r_net"].sum()
    return s.reindex(pd.period_range("2016-01", "2026-11", freq="M"), fill_value=0.0)


def main():
    rows = part1()
    runs, totals, p, SLS, TPS = kit_runs()
    pd.to_pickle((runs, totals, p), HERE / "qc571_runs.pkl")
    mats, srs = [], []
    for k, t in runs.items():
        if len(t) < 5:
            continue
        m = run_battery(t, risk_pct=RISK, label=str(k))
        rows.append(dict(variant=" | ".join(map(str, k)), source="existing (kit_explore_571)" if k[0] == "adapter" else "new (EXPLORATORY)", **key_row(m)))
        mo = monthly(t); mats.append(mo.to_numpy()); srs.append(sharpe(mo.to_numpy(), 1))
    n_trials = len(rows)
    M = np.array(mats).T
    pb = pbo_cscv(M, n_splits=10)["pbo"]
    write_variants(FAM, rows)
    base = runs[("adapter", "baseline (original)")]
    ref_total = float(np.prod(1 + base["r_net"] * RISK) - 1)
    m = run_battery(base, risk_pct=RISK, n_trials=n_trials, n_trials_source=f"{n_trials} variants run here (6 stored lists + 11 kit adapters + grids); ledger ~/duka/RUNS.md #8",
                    trial_sharpes=srs, grid_matrix=M, pbo_splits=10, scrambled_stat=totals, scrambled_value=ref_total,
                    scrambled_name="total net return vs 200 random-entry strategies, same exits (strategy_kit.random_null)",
                    label="QC571 baseline on IC gold H1 2016-2026 (seen)")
    g = run_battery(base.assign(r_net=base["r_gross"]), risk_pct=RISK, label="gross")
    write_edge(FAM, m, base, gross_metrics=g, header=f"# {FAM}: QC #571 port, IC gold H1 2016-2026 (EXPLORATORY, seen data)",
               extra={"null p (strategy_kit.random_null, 200 sims)": p, "R": "net equity return / 0.032 (native risk at 2.5 ATR stop)",
                      "PBO configs": M.shape[1]})
    # 3D
    for fade in (False, True):
        Z = np.array([[sharpe(monthly(runs[("grid", fade, sl, tp)]).to_numpy(), 12) for tp in TPS] for sl in SLS])
        sel = (SLS.index(2.5), TPS.index(9.5))
        lab = "fade" if fade else "follow"
        surface(FAM, f"sharpe_sl_x_tp_{lab}", TPS, SLS, Z, "target (ATR)", "stop (ATR)", "net Sharpe (ann.)",
                f"571 {lab}: {describe_surface(Z, sel, 'Sharpe')}", mark=(9.5, 2.5) if not fade else None,
                subtitle="IC gold H1 2016-2026, EXPLORATORY (seen)")
    CM = [0, 0.5, 1, 1.5, 2, 3]
    Zc = np.array([[runs[("cost", cm, tp)]["r_net"].mean() if len(runs[("cost", cm, tp)]) else np.nan for tp in TPS] for cm in CM])
    surface(FAM, "cost_x_tp_meanR", TPS, CM, Zc, "target (ATR)", "cost multiplier", "mean net R/trade",
            f"Cost barely matters; sign set by the target: {np.mean(Zc > 0)*100:.0f}% of cells > 0", mark=(9.5, 1))
    yrs = list(range(2016, 2027))
    Zy = np.array([[runs[("grid", False, 2.5, tp)].assign(y=lambda d: pd.to_datetime(d.exit_time).dt.year).groupby("y")["r_net"].sum().reindex([y]).fillna(0).iloc[0] for tp in TPS] for y in yrs])
    surface(FAM, "year_x_tp_netR", TPS, yrs, Zy, "target (ATR)", "year", "net R per year",
            f"Year dominates target: {np.mean(Zy > 0)*100:.0f}% of year x target cells > 0", mark=(9.5, 2020))
    print("PBO", pb, "null p", p, "n_trials", n_trials)


if __name__ == "__main__":
    main()
