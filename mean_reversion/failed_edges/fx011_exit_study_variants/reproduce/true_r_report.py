"""Re-run the weekly MR candidate in true stop-R with daily drawdown and prop odds.
EXPLORATORY: 2006-2026 for GBPCAD/EURCAD/AUDCAD is seen data."""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import scan, mr_engine as E

PAIRS = ["GBPCAD", "EURCAD", "AUDCAD"]
D = {}
for s in PAIRS:
    d = scan.load(s); d["sym"] = s; D[s] = d
for label, cm, sl, sw in [("BASE costs", 1, 0.15, 1), ("STRESS 2x cost, 0.5 slip, 2x swap", 2, 0.5, 2)]:
    T = pd.concat([E.trades(D[s], cm, sl, sw) for s in PAIRS], ignore_index=True)
    T = T[T.entry >= "2011-01-01"]          # all three pairs present from 2011
    curve = E.mtm_curve(D, T)
    curve = curve[curve.index >= "2011-01-01"]
    E.summary(T, curve, f"3 pairs {label}, 2011-2026")
    if cm == 1:
        T.to_csv("~/failed-edges/reruns/weekly_mr_base/out/true_r_trades.csv", index=False)
        print("\nprop challenge (10% target, 10% max loss, 5% daily on MTM equity), start every week 2011-2026")
        for risk in (0.005, 0.01, 0.02, 0.03):
            for days in (30, 60, 365):
                p = E.prop_sim(curve, risk, days)
                print(f"  risk {100*risk:.1f}% {days:3d}d: pass {100*p['pass_']:5.1f}%  fail {100*p['fail']:5.1f}%  "
                      f"unfinished {100*p['open_']:5.1f}%  median days to pass {p['med_days_to_pass']}")
