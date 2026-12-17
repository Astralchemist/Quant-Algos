"""failed-edges fork A: compare our full-grid reruns (out/prior/*.npz) with the stored grids."""
import numpy as np, json
from pathlib import Path
A = Path("~/Development/algo-scan"); O = Path("~/failed-edges/reruns/mega_common/out/prior")
res = {}
for f in ("sweep_raw.npz", "sweep2_raw.npz", "grid_raw.npz"):
    if not (O / f).exists(): res[f] = "not rerun"; continue
    a = np.load(O / f)
    for tag, ref in (("mega_sweep", A / "mega_sweep" / f), ("protocol_prior", A / "protocol_2026-11-08/prior" / f)):
        b = np.load(ref)
        k = {(tuple(c), bool(n)): i for i, (c, n) in enumerate(zip(a["cfg"], a["null"]))}
        idx = np.array([k[(tuple(c), bool(n))] for c, n in zip(b["cfg"], b["null"])])
        real = ~b["null"].astype(bool)
        dmo = np.abs(a["MO"][idx].astype(float) - b["MO"].astype(float)); dnm = np.abs(a["NM"][idx] - b["NM"])
        res[f"{f} vs {tag}"] = dict(rows=int(len(idx)), max_abs_dMO_R_all=float(dmo.max()), max_abs_dNM_all=int(dnm.max()),
                                    max_abs_dMO_R_real=float(dmo[real].max()), max_abs_dNM_real=int(dnm[real].max()))
print(json.dumps(res, indent=1)); json.dump(res, open("~/failed-edges/reruns/mega_common/repro_compare.json", "w"), indent=1)
