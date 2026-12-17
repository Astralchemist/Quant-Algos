"""Does the 571 core beat random entries with the same exits on gold 2016-2026? (seen data, null check)"""
import sys
sys.path.insert(0, ".")
import strategy_kit as K

h = K.load_h1(sys.argv[1], 0.01)
d = K.daily_from(h)
costs = K.Costs(spread=0.30, comm_frac=8.0 / (100 * 2000) / 2, swap_long=-52.217 * 0.01, swap_short=36.0 * 0.01)
start = K.pd.Timestamp("2016-01-01")
tr, eq = K.run(h, d, K.Core571(), K.FixedLeverage(), [], K.Bracket571(), costs, start=start)
ref = (1 + tr["net"]).prod() - 1
totals, p = K.random_null(h, d, tr, K.FixedLeverage(), K.Bracket571, costs, n_sims=int(sys.argv[2]), start=start)
print(f"571 total net 2016-2026: {100*ref:+.1f}% on {len(tr)} trades ({(tr.side>0).mean():.0%} long)")
print(f"random entries, same exits/session/long share: median {100*K.np.median(totals):+.1f}%, "
      f"p90 {100*K.np.percentile(totals,90):+.1f}%, p95 {100*K.np.percentile(totals,95):+.1f}% | p = {p:.3f}")
