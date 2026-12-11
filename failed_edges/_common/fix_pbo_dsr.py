"""Post-fix for weekly_mr_base / weekly_mr_holdout16: PBO and DSR must use only variants a trader could have
CHOSEN at the real cost level.  Cost-multiplier variants (x0, x0.5, x1.5, x2, x3, stress, Dukascopy spread) are
sensitivity rows, not strategy choices; including the zero-cost rows made the IS-best always the x0 row and
gave PBO = 0.000 and an inflated SR variance.  This script recomputes, on the base-cost subset:
  - PBO (CSCV, S=16) and the SR variance used by DSR,
  - per-variant DSR in variants.csv (n_trials unchanged: every variant run still counts as a trial),
  - pbo / dsr / dsr_sr0 fields of metrics.json and metrics.md (originals kept as *_allvariants_incl_costs).
usage: python fix_pbo_dsr.py <family> <npz> <risk>
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "~/failed-edges/metrics")
import battery as B  # noqa: E402
from report import metrics_md  # noqa: E402

fam, npz, risk = sys.argv[1], sys.argv[2], float(sys.argv[3])
FE = Path("~/failed-edges")
V = pd.read_csv(FE / f"metrics/{fam}/variants.csv", low_memory=False)
z = np.load(npz, allow_pickle=True); M = z["M"]; ids = list(z["ids"])
assert ids == list(V.variant_id), "variant order mismatch"
cost = V.get("p_cost", pd.Series([np.nan] * len(V))).astype(object).where(lambda x: x.notna(), "nan").map(str)
base = cost.isin(["nan", "1", "1.0", "None", "base"]) & ~V.variant_id.str.contains("dukaspread|stress")
Mb = M[:, base.to_numpy()]
srs = np.array([B.sharpe(Mb[:, j], 1) for j in range(Mb.shape[1])]); sv = float(np.nanvar(srs, ddof=1))
n_trials = int(V.dsr_n_trials.iloc[0])
if "dsr_allvariants_incl_costs" not in V:
    V["dsr_allvariants_incl_costs"] = V["dsr"]
V["dsr"] = [B.deflated_sharpe(M[:, j] * risk, n_trials, sv)[0] for j in range(M.shape[1])]
V["in_base_cost_set"] = base
V.to_csv(FE / f"metrics/{fam}/variants.csv", index=False)
pbo = B.pbo_cscv(Mb, n_splits=16)
print(f"{fam}: base-cost variants {base.sum()} of {len(V)}; PBO {pbo['pbo']:.3f}; SR var {sv:.5f}")
targets = [FE / f"metrics/{fam}"] + [p for p in (FE / f"metrics/{fam}").iterdir() if p.is_dir()]
for d in targets:
    f = d / "metrics.json"
    if not f.exists():
        continue
    J = json.loads(f.read_text()); m = J["net"]
    tr = pd.read_csv(d / "trades.csv", parse_dates=["exit_time"])
    mo = B.monthly_from_daily(B.daily_returns(tr.exit_time, tr.r_net * risk, m["period_start"], m["period_end"] + " 23:59"))
    dsr, sr0 = B.deflated_sharpe(mo.to_numpy(), n_trials, sv)
    for k in ("pbo", "dsr", "dsr_sr0_monthly", "dsr_sr_variance_source", "pbo_n_configs", "pbo_n_combos", "pbo_logit_median"):
        if k in m and k + "_allvariants_incl_costs" not in m:
            m[k + "_allvariants_incl_costs"] = m[k]
    m.update(pbo=pbo["pbo"], pbo_n_configs=int(Mb.shape[1]), pbo_n_combos=pbo["n_combos"], pbo_logit_median=pbo["logit_median"],
             dsr=dsr, dsr_sr0_monthly=sr0,
             dsr_sr_variance_source=f"variance of monthly SR across the {int(base.sum())} base-cost variants (fix_pbo_dsr.py)")
    m["notes"] = [n for n in m.get("notes", []) if "fix_pbo_dsr" not in n] + ["PBO/DSR recomputed on base-cost variants only (fix_pbo_dsr.py); the *_allvariants_incl_costs fields mixed in cost-multiplier rows."]
    J["net"] = B.to_jsonable(m)
    f.write_text(json.dumps(J, indent=1, default=str))
    md = metrics_md(J["net"], (d / "metrics.md").read_text().splitlines()[0], J.get("provenance"))
    if "gross" in J:
        md += "\n" + metrics_md(J["gross"], "## GROSS (zero cost)")
    (d / "metrics.md").write_text(md)
    print(d, "DSR", dsr, "PBO", pbo["pbo"])
