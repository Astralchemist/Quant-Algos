"""failed-edges fork A: write reruns/<family>/VARIANTS.md and RUN.md from the run artefacts."""
import re, json, hashlib, datetime
from pathlib import Path
import pandas as pd

FE = Path("~/failed-edges"); R = FE / "reruns"; MC = R / "mega_common"
SHA = dict(l.split()[::-1] for l in (MC / "ORIGINAL_SHA256.txt").read_text().splitlines())
AS = "~/Development/algo-scan/"


def walls(logfile):
    if not Path(logfile).exists():
        return []
    return re.findall(r"\[heavy\.py\] slots=(\d+) rc=(-?\d+) wall=([\d.]+)s cmd=(.*)", Path(logfile).read_text())


def run_md(fam, items, extra=""):
    lines = [f"# {fam}: run log (failed-edges fork A)", "",
             "All commands run on the research server under `tools/heavy.py` (nice -n 10, global 3-slot CPU cap), from "
             "`~/failed-edges/reruns/mega_common/` unless stated. Copies of the source scripts live in `reruns/mega_common/` "
             "(shared by the mega-sweep families) or in this folder; only paths, Pool size (HEAVY_WORKERS) and dump lines were changed, "
             "and `scan.py` was made to raise if a sealed `h1f_*` file is ever requested (SURR=1 everywhere).", "",
             "| Date (UTC) | Original script | sha256 of original | Command | Wall time | Log |", "|---|---|---|---|---|---|"]
    for date, orig, cmd, log in items:
        w = walls(log)
        wt = "; ".join(f"{float(x[2]):.0f}s (slots {x[0]}, rc {x[1]})" for x in w) or "see log"
        lines.append(f"| {date} | `{orig}` | `{SHA.get(orig, 'n/a (new script)')[:16]}...` | `{cmd}` | {wt} | `{Path(log).relative_to(FE) if str(log).startswith(str(FE)) else log}` |")
    lines += ["", extra]
    (R / fam / "RUN.md").write_text("\n".join(lines) + "\n")


D = "2026-11-12"
GRID_EXIST = {
    "mega_zscore": ("sweep.py grid: L {24,48,96,168,336,504,720} x ez {1,1.5,2,2.5,3,3.5} x xz {0,0.5,1} x sl {2,3.5,5} x hold {24,72,168} "
                    "x BE {0,0.5,1} x TP {0,1,2} x gate {none, ER<median, ATR<p80} x dir {fade, follow} = 61,236 configs, each with a random-direction twin; "
                    "3 cost modes (prior worst-case = mega_sweep/sweep_raw.npz, data = observed spread, gross = 0) from protocol_2026-11-08/{data,gross}"),
    "mega_zscore_sweep2": ("sweep2.py grid: L {48,168,504,720} x ez {2,2.5,3,3.5} x xz {0,0.5} x sl {2,3.5,5} x hold {72,168} x BE {0,0.5,1} x TP {0,1,2} "
                           "x partial TP {0,0.5,1} x trail {0,0.5,1} x gate x dir = 93,312 configs + twins; 3 cost modes"),
    "mega_grid": ("families.py grid: RSI {30/70,25/75,20/80} x step {0.5,1,1.5} x legs {3,5,8} x TPB {0.3,0.5,1} x stop {3,5,8} x gate x hold {72,240} "
                  "= 1,458 configs + twins; 3 cost modes; grid_costs.py adds a 'realistic' cost level (zero/real/worst)"),
}
NEWDESC = {"C": "cost multiplier {0,0.5,1,1.5,2,3} x main parameter, others at the selected config",
           "O": "one-factor-at-a-time around the selected config (finer/wider grids, direction flip, entry limit/stop, z-exit off, session, ATR regime)",
           "P": "per-pair split of the selected config", "W": "vol-targeted sizing of the selected config",
           "L": "Latin-hypercube sample of the extended space (with random-direction twin each)"}
for fam in ("mega_zscore", "mega_zscore_sweep2", "mega_grid"):
    nv = R / fam / "new_variants.csv"
    lines = [f"# {fam}: variant catalogue", "", "## Existing (source grid)", "", GRID_EXIST[fam], "",
             f"Rows: `metrics/{fam}/variants.csv` (one row per REAL config, source=existing, with twin delta and gross/data-cost mean R). "
             "Null twins are not trials.", ""]
    if nv.exists():
        v = pd.read_csv(nv)
        lines += ["## New (EXPLORATORY, seen data)", "", f"Total new variants run: **{len(v)}** (each LHS/OFAT/per-pair row also ran its random-direction twin). "
                  f"File: `reruns/{fam}/new_variants.csv` (monthly series in `new_variants_MO.npz`, gitignored).", "",
                  "| Group | Count | What changed |", "|---|---|---|"]
        for g, n in v.variant_id.str[0].value_counts().sort_index().items():
            lines.append(f"| {g}* | {n} | {NEWDESC.get(g, '')} |")
        lines += ["", "LHS space (mega_zscore*): L in {12,...,1000} (13 values), ez U[0.75,4], xz U[0,1.5], sl U[1,8] ATR, hold U{6..500} h, "
                  "BE off/U[0.3,1.5]R, TP off/U[0.5,4]R, gate {0,1,2}, dir {fade,follow}, entry {next open, limit 0-0.5 ATR, stop 0-0.5 ATR}, "
                  "session {all, 4 x 6h}, ATR/price quintile {all, 1..5}; sweep2 adds partial TP off/U[0.25,2.05]R and trail off/U[0.25,2.05]R. "
                  "Grid LHS: RSI lo U[10,40], step U[0.2,3], legs 1-12, TPB U[0.05,2], stop U[1.5,20], gate, hold 12-600 h, fade/follow alternating. "
                  "Full space is continuous (infinite); the LHS is the stated sample.", "",
                  "| variant_id | what |", "|---|---|"]
        for _, r in v[~v.variant_id.str.startswith("L")].iterrows():
            lines.append(f"| {r.variant_id} | {r.what} |")
    (R / fam / "VARIANTS.md").write_text("\n".join(lines) + "\n")
    run_md(fam, [
        (D, "protocol_2026-11-08/sweep.py" if fam == "mega_zscore" else ("protocol_2026-11-08/sweep2.py" if fam == "mega_zscore_sweep2" else "protocol_2026-11-08/families.py"),
         {"mega_zscore": "SURR=1 COSTMODE=prior python3 sweep.py", "mega_zscore_sweep2": "SURR=1 COSTMODE=prior python3 sweep2.py",
          "mega_grid": "SURR=1 COSTMODE=prior python3 families.py grid"}[fam],
         MC / {"mega_zscore": "out_sweep_prior.log", "mega_zscore_sweep2": "out_sweep2_prior.log", "mega_grid": "out_grid_prior.log"}[fam]),
        (D, "protocol_2026-11-08/score.py" if fam == "mega_zscore" else "protocol_2026-11-08/score_any.py",
         "SURR=1 COSTMODE=prior python3 score.py / score_any.py (on our rerun)", MC / "heavy_score.log"),
        (D, "(new) extend_variants.py", f".venv/bin/python extend_variants.py {fam} 10000", R / fam / "extend.log"),
        (D, "(new) grid_analysis.py", f".venv/bin/python grid_analysis.py {fam}", R / fam / "analysis.log"),
    ] + ([(D, "mega_sweep/grid_costs.py", "python3 grid_costs.py (in reruns/mega_grid)", R / "mega_grid/heavy.log")] if fam == "mega_grid" else []),
        extra="Reproduction: `reruns/mega_common/repro_compare.json` (full grid vs stored), `analysis_summary.json` (selected config monthly vector vs stored, "
              "booked by ENTRY month as the source does).")

# other families
run_md("mega_edge_map", [(D, "mega_sweep/edge_map.py", ".venv/bin/python edge_dump.py (imports the copied edge_map.py; adds event dump + NEW cells)", R / "mega_edge_map/edge_dump.log")])
run_md("mega_grid_search_r1", [(D, "protocol_2026-11-08/search.py", ".venv/bin/python search_r1.py (candidate re-sim, 2007-2025; holdout never loaded)", R / "mega_grid_search_r1/search_r1.log")])
run_md("mega_combo", [(D, "mega_sweep/mega_combo.py", "python3 mega_combo.py (in reruns/mega_combo)", R / "mega_combo/heavy.log"),
                      (D, "mega_sweep/exits_regime.py", "python3 exits_regime.py (in reruns/mega_combo)", R / "mega_combo/heavy.log"),
                      (D, "(new) misc_analysis.py", ".venv/bin/python misc_analysis.py combo / exits", MC / "misc_combo.log")])
run_md("protocol_pockets_portfolio", [(D, "protocol_2026-11-08/portfolio.py", "python3 portfolio.py (copy; audit.py copy reads stored protocol raws)", R / "protocol_pockets_portfolio/heavy.log"),
                                      (D, "protocol_2026-11-08/pockets.py", "python3 pockets.py (copy)", R / "protocol_pockets_portfolio/heavy.log"),
                                      (D, "(new) misc_analysis.py", ".venv/bin/python misc_analysis.py portfolio / pockets", MC / "misc_pockets.log")])
print("docs written")
