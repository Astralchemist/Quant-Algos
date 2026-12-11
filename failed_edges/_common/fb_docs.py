"""Write reruns/<family>/VARIANTS.md from metrics/<family>/variants.csv (variant id, what changed, source)."""
import sys
from pathlib import Path
import pandas as pd

FE = Path("~/failed-edges")
for fam in sys.argv[1:]:
    f = FE / "metrics" / fam / "variants.csv"
    if not f.exists():
        print("missing", f); continue
    V = pd.read_csv(f, low_memory=False)
    pcols = [c for c in V.columns if c.startswith("p_")]
    lines = [f"# {fam}: variation catalogue", "",
             f"Source: `metrics/{fam}/variants.csv` ({len(V)} rows; one row per variant with the battery key columns).",
             f"existing = reproduces a variant that exists in the source runs; new = added here, EXPLORATORY (seen data).", "",
             "| Group (what changed) | source | n variants | example variant ids |", "|---|---|---:|---|"]
    for (w, s), g in V.groupby(["what_changed", "source"], sort=False):
        ex = ", ".join(map(str, g.variant_id.head(3)))
        lines.append(f"| {w} | {s} | {len(g)} | {ex}{' ...' if len(g) > 3 else ''} |")
    lines += ["", f"Totals: existing {int((V.source=='existing').sum())}, new {int((V.source=='new').sum())}, all {len(V)}.",
              f"Parameter columns in variants.csv: {', '.join(pcols) if pcols else '(encoded in variant_id)'}.", ""]
    if len(V) <= 400:
        lines += ["## Full list", "", "| variant_id | what changed | source |", "|---|---|---|"]
        lines += [f"| {r.variant_id} | {r.what_changed} | {r.source} |" for r in V.itertuples()]
    (FE / "reruns" / fam / "VARIANTS.md").write_text("\n".join(lines) + "\n")
    print("wrote", fam, len(V))
