"""EXPLORATORY (seen data 2016-2026): each adapter alone on the 571 core, IC gold H1, IC costs."""
import sys
sys.path.insert(0, ".")
import strategy_kit as K

h = K.load_h1(sys.argv[1], 0.01)
d = K.daily_from(h)
costs = K.Costs(spread=0.30, comm_frac=8.0 / (100 * 2000) / 2, swap_long=-52.217 * 0.01, swap_short=36.0 * 0.01)
FL, B = K.FixedLeverage(), K.Bracket571
variants = {
    "baseline (original)": ([], B()),
    "+ same-day close 16:00": ([], K.SameDayClose(B(), 16)),
    "+ same-day close, keep runners past BE": ([], K.SameDayClose(B(), 16, keep_if_be=True)),
    "+ no pyramid add": ([], K.NoAdd()),
    "+ long only": ([K.LongOnly()], B()),
    "+ trend strength (>=3% from EMA200, EMA50 rising)": ([K.TrendStrength(0.03)], B()),
    "+ burst confirm (bar moves >=0.5 ATR)": ([K.BurstConfirm(0.5)], B()),
    "+ pause (extreme held >=24 bars)": ([K.Pause(24)], B()),
    "+ no Friday": ([K.NoFriday()], B()),
    "+ vendor-style trail exit": ([], K.VendorTrail()),
    "+ vendor trail + same-day close": ([], K.SameDayClose(K.VendorTrail(), 16)),
}
print(f"{'variant':52s} {'tr':>4s} {'/mo':>5s} {'win':>4s} {'hold h':>6s} {'CAGR':>6s} {'DD':>6s} {'CAGR@3%DD':>9s} {'worst yr@3%':>11s} {'+yrs':>5s}")
for name, (filters, ex) in variants.items():
    tr, eq = K.run(h, d, K.Core571(), FL, filters, ex, costs, start=K.pd.Timestamp("2016-01-01"))
    r = K.report(tr, eq.loc["2016":], name)
    if not r.get("trades"):
        print(f"{name:52s} no trades"); continue
    print(f"{name:52s} {r['trades']:4d} {r['per_month']:5.2f} {r['win']:4.2f} {r['hold_h']:6.1f} {r['cagr']:6.2f} {r['max_dd']:6.2f} "
          f"{r['cagr_at_3dd']:9.2f} {r['worst_year_at_3dd']:11.2f} {r['pos_years']:>5s}")
