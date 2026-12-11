"""Write <slug>/COMPARE.md and the base-run files for each strategy from variants/*/ outputs.
Every number in the generated file is read from a file under <slug>/variants/ (LEAN logs/statistics or our re-run)
or copied from the source outputs listed in SOURCES (path given next to each)."""
import glob, gzip, json, os, shutil
import pandas as pd

ROOT = "~/failed-edges/lean"
SRC_DIR = {"mr-weekly": "mr-weekly", "fade-0200": "scan-bracket", "session-breakout": "scan-bracket",
           "donchian": "scan-bracket", "continuation": "continuation", "ict": "ict"}
BASE = {"mr-weekly": "v1_h16_obs", "fade-0200": "mx2_sl1.5_obs", "continuation": "D_time_obs", "ict": "FVG_obs",
        "session-breakout": "h7_L24_buf0.25_fade_tp2.0_sl2.5_hold72_obs", "donchian": "L168_buf0.25_fade_obs"}
TITLE = {"mr-weekly": "Weekly ATR-z mean reversion", "fade-0200": "02:00 time-of-day fade",
         "continuation": "Prior-day / prior-week break continuation", "ict": "ICT FVG / IFVG / Sweep cells (H1)",
         "session-breakout": "Session breakout (scan.py brk)", "donchian": "Donchian all-hours breakout (scan.py brkall)"}
SOURCES = {
    "mr-weekly": [
        "`holdout_mp/mp_holdout.out`: HOLDOUT V1 16 pairs 2007-2025 (IC-table spread + 0.15 pip slip): trades 15169, mean R -0.046; "
        "V2: trades 12415, mean R -0.029. DESCRIPTIVE with Dukascopy raw spread (+0.15 slip): V1 15233 trades mean R -0.067, "
        "V2 12459 trades mean R -0.049.",
        "`CORRECTION_2026-11-06.md:25`: 3-pair candidate (GBPCAD EURCAD AUDCAD, seen data, IC 2026 spread, incl. 2026 bars) "
        "+0.067 R/trade.",
    ],
    "fade-0200": [
        "`AGENT_NOTES.md:46`: \"02:00 fade: +0.074R base, fails 2x costs\"; `AGENT_NOTES_CLAUDE.md:37`: \"with correct swap the fade "
        "is +0.047R/trade (small_account build_trades)\" (IC spread + comm + 0.3 pip, 2006-2026, scan.load incl. 2026 bars).",
    ],
    "continuation": [
        "`protocol_2026-11-08/continuation.out` (19 FX pairs; cost: broker h1f hourly median spread for 10 pairs, else Dukascopy "
        "hourly median + $7/lot): D time n 28791/27319 R/trade -0.044/-0.067; D 2R 29371/27802 -0.045/-0.065; "
        "W time 6290/5996 -0.059/-0.104; W 2R 6412/6117 -0.056/-0.092 (2007-16 / 2017-25).",
    ],
    "ict": [
        "`protocol_2026-11-08/ict.out` Track 1 (19 pairs, cost as continuation): FVG n 36599/36026 R/trade -0.061/-0.103; "
        "FVG_KZ 15524/16211 -0.066/-0.094; IFVG 37579/37109 -0.126/-0.171; IFVG_KZ 13246/13613 -0.077/-0.139; "
        "SWEEP 34436/32122 -0.123/-0.155; SWEEP_FVG 8570/8512 -0.050/-0.056 (2007-16 / 2017-25).",
    ],
    "session-breakout": [
        "`results/scan_brk.csv` (59k scan, 2006-2026 incl. XAUUSD, before the 2026-11-06 swap fix, ATR units not R): used only to pick "
        "the 5 configs; its numbers are not comparable and are not used as 'our sim' here.",
    ],
    "donchian": [
        "`results/scan_brkall.csv` (same caveats as the session scan: incl. XAUUSD and 2026, pre swap fix, ATR units): all 20 configs "
        "negative in fit except L96/L168 fade; not used as 'our sim' here.",
    ],
}


def f(x, d=3):
    try:
        return f"{float(x):+.{d}f}"
    except Exception:
        return "-"


def main():
    for slug in SRC_DIR:
        vcsv = f"{ROOT}/{slug}/variants.csv"
        if not os.path.exists(vcsv):
            continue
        V = pd.read_csv(vcsv)
        base = BASE[slug]
        bd = f"{ROOT}/{slug}/variants/{base}"
        # base-run files at the slug top level
        for src in glob.glob(f"{ROOT}/{SRC_DIR[slug]}/*.cs") + [f"{ROOT}/common/FeBase.cs"]:
            dst = f"{ROOT}/{slug}/{os.path.basename(src)}"
            if os.path.abspath(src) != os.path.abspath(dst):
                shutil.copy(src, dst)                 # build/FailedEdges.csproj compiles an explicit file list only
        for name in ("STATISTICS.txt", "config.json", "compare.json"):
            if os.path.exists(f"{bd}/{name}"):
                shutil.copy(f"{bd}/{name}", f"{ROOT}/{slug}/BASE_{name}")
        for s in glob.glob(f"{bd}/*-summary.json"):
            shutil.copy(s, f"{ROOT}/{slug}/BASE_summary.json")
        for t in glob.glob(f"{bd}/trades.csv*"):
            shutil.copy(t, f"{ROOT}/{slug}/BASE_{os.path.basename(t)}")
        L = []
        L.append(f"# {TITLE[slug]}: LEAN vs our simulator\n")
        L.append(f"Base run: `variants/{base}/` (also copied here as `BASE_*`). Algorithm source: "
                 f"`{SRC_DIR[slug]}/*.cs` + `common/FeBase.cs` (copies in this folder; rule citations in the header comment).\n")
        L.append("**Our sim** = the source simulator re-run by `tools/oursim.py` on the same bars, same rule, same cost level "
                 "(observed spread + $7/lot, swap as the source; no h1f, no 2026). Its trade list is `variants/<id>/ours.csv`. "
                 "LEAN numbers come from `variants/<id>/STATISTICS.txt` (LEAN's own block) and `variants/<id>/trades.csv` "
                 "(one row per closed trade, written by the algorithm). Net % and max DD in the R columns are closed-trade "
                 "equity compounded at the run's risk per trade, computed the same way for both engines (`tools/compare.py`).\n")
        L.append("## Source outputs (as originally reported)\n")
        for s in SOURCES[slug]:
            L.append(f"- {s}")
        L.append("")
        L.append("## All variants\n")
        L.append("| Variant | src | cost | LEAN trades | ours trades | matched | LEAN mean R | ours mean R | LEAN win | ours win | "
                 "LEAN net % (closed) | ours net % (closed) | LEAN max DD % | ours max DD % | LEAN Net Profit | LEAN Sharpe | LEAN Drawdown | LEAN stop R | ours stop R | non-stop dR |")
        L.append("|" + "---|" * 20)
        for _, r in V.iterrows():
            L.append("| " + " | ".join([
                str(r.vid), str(r.src), str(r.cost),
                str(int(r.lean_trades)) if pd.notna(r.get("lean_trades")) else "-",
                str(int(r.ours_trades)) if pd.notna(r.get("ours_trades")) else "-",
                f"{100 * r.match_share_of_lean:.1f}%" if pd.notna(r.get("match_share_of_lean")) else "-",
                f(r.get("lean_mean_R")), f(r.get("ours_mean_R")),
                f"{100 * r.lean_win:.1f}%" if pd.notna(r.get("lean_win")) else "-",
                f"{100 * r.ours_win:.1f}%" if pd.notna(r.get("ours_win")) else "-",
                f(r.get("lean_net_pct"), 1), f(r.get("ours_net_pct"), 1), f(r.get("lean_maxdd_pct"), 1), f(r.get("ours_maxdd_pct"), 1),
                str(r.get("LEAN Net Profit", "-")), str(r.get("LEAN Sharpe Ratio", "-")), str(r.get("LEAN Drawdown", "-")),
                f(r.get("match_stop_mean_R_lean")), f(r.get("match_stop_mean_R_ours")), f(r.get("match_nonstop_mean_dR"))]) + " |")
        L.append("")
        L.append("Variants without an 'ours' column are LEAN-only extensions (the source simulator has no such parameter).\n")
        # diagnosis: obs vs stopprice twin
        L.append("## Why the engines differ\n")
        pairs = []
        for _, r in V[V.vid.str.endswith("_obs")].iterrows():
            tw = V[V.vid == r.vid + "_stopprice"]
            if len(tw) and pd.notna(r.get("ours_mean_R")):
                pairs.append((r.vid, r.lean_mean_R, tw.iloc[0].lean_mean_R, r.ours_mean_R))
        if pairs:
            L.append("| Variant | LEAN default mean R | LEAN stopfill=price mean R | ours mean R |")
            L.append("|---|---|---|---|")
            for p in pairs:
                L.append(f"| {p[0]} | {f(p[1])} | {f(p[2])} | {f(p[3])} |")
            L.append("")
        L.append(open(f"{ROOT}/tools/why_common.md").read())
        L.append(open(f"{ROOT}/tools/why_{slug}.md").read() if os.path.exists(f"{ROOT}/tools/why_{slug}.md") else "")
        open(f"{ROOT}/{slug}/COMPARE.md", "w").write("\n".join(L) + "\n")
        print("wrote", slug)


if __name__ == "__main__":
    main()
