"""HTF zones (htf.py run #54, htf_stack.py run #55): the source measures a HOLD PROBABILITY per zone vs random twins,
not trade returns, so the P&L battery does not apply.  This script copies the 23-cell 'reported, not judged' table
from protocol_2026-11-08/htf.out (no rerun), writes metrics/htf_zones/variants.csv and a tf x zone-type surface."""
import re, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "~/failed-edges/reruns")
from _c_common import *  # noqa
from lib3d import surface

SRC = Path("~/Development/algo-scan/protocol_2026-11-08/htf.out")
lines = SRC.read_text().splitlines()
i = next(k for k, s in enumerate(lines) if s.strip().startswith("tf ") and "held_twin" in s)
rows = []
for s in lines[i + 1:]:
    p = s.split()
    if len(p) != 11 or p[0] not in ("D", "W", "M", "Y"):
        break
    tf, tp = p[0], p[1]
    v = [float(x) if x != "NaN" else np.nan for x in p[2:]]
    rows.append(dict(variant=f"{tf}_{tp}", tf=tf, zone=tp, n=int(v[0]), held=v[1], held_twin=v[2], d=v[3], t=v[4], d_h1=v[5],
                     d_h2=v[6], react=v[7], react_twin=v[8],
                     source="existing (prereg hypothesis)" if (tf, tp) in [("M", "SR"), ("W", "SR"), ("M", "OB"), ("W", "OB")] else "existing (reported)"))
V = pd.DataFrame(rows)
(ROOT / "metrics/htf_zones").mkdir(parents=True, exist_ok=True)
V.to_csv(ROOT / "metrics/htf_zones/variants.csv", index=False)
tfs = ["D", "W", "M", "Y"]; zs = ["FVG", "SR", "SD", "OB", "LIQ_EQ", "LIQ_PREV"]
Z = np.array([[V[(V.tf == tf) & (V.zone == z)].d.iloc[0] if len(V[(V.tf == tf) & (V.zone == z)]) and V[(V.tf == tf) & (V.zone == z)].n.iloc[0] >= 100 else np.nan
               for z in zs] for tf in tfs])
surface("htf_zones", "surface_tf_x_zone_heldminus_twin", zs, tfs, Z * 100, "zone type", "timeframe",
        "held real - held twin (pct points)", "HTF zones hold no more often than random twins: every cell within +-1.5 pts, liquidity levels worse",
        mark=("SR", "M"), x_is_cat=True, y_is_cat=True,
        subtitle="Copied from protocol_2026-11-08/htf.out (run #54); cells with n < 100 blank. Not P&L.")
print(V.to_string())
