"""Write RUN.md and VARIANTS.md for fork-C families from the run logs and variants.csv files."""
import hashlib, re, datetime
from pathlib import Path
import pandas as pd

R = Path("~/failed-edges/reruns"); MET = Path("~/failed-edges/metrics")
AS = "~/Development/algo-scan"
P = f"{AS}/protocol_2026-11-08"
FAM = {
    "trend_xasset": dict(orig=[f"{P}/trend.py", f"{P}/crypto_daily.py (not rerun; its pickle crypto_daily.pkl is read)"],
                         runs=[("trend.py", "trend_repro.out", "reproduction of the frozen run (paths patched: crypto_daily.pkl absolute)"),
                               ("trend_variants.py", "trend_variants.log", "battery + variants + 3D")],
                         var=[MET / "trend_xasset/variants.csv"],
                         dims="lookback set {21-63-252*, 21, 63, 126, 252, 63-252, 10-21-63, 21-63-126-252} x vol window {20, 60*, 120} x rebalance {W*, D, M} x sizing {10% vol target*, fixed 1x notional} x universe {all*, FX, GOLD, CRYPTO} x direction {trend*, flip} x cost multiplier {0, 0.5, 1*, 1.5, 2, 3} (spread and the 0.05% crypto fee PRIOR scale; funding is a cash flow and does not)"),
    "crypto_carry": dict(orig=[f"{P}/carry.py", f"{P}/carry_daily.py (not rerun; carry_daily.pkl is read)"],
                         runs=[("carry.py", "carry_repro.out", "reproduction (pickle path patched)"), ("carry_variants.py", "carry_variants.log", "battery A/B + variants + 3D")],
                         var=[MET / "crypto_carry/variants.csv"],
                         dims="switch window {0 = rule A*, 1, 3, 7 = rule B*, 14, 30 days} x funding threshold {-0.0001, 0*, 0.0001, 0.0003 per day} x capital per notional {1.0, 1.5*, 2.0} x hedge rebalance {M*, W} x direction {long spot/short perp*, reverse} x fee multiplier {0*, 0.5, 1*, 1.5, 2, 3}; plus 11 per-coin rule-A rows (existing in carry_clean.out)"),
    "fx_carry": dict(orig=[f"{P}/fxcarry_indextrend.py"],
                     runs=[("fxcarry_indextrend.py", "fxc_repro.out", "reproduction (H1 and H2 together)"), ("fxc_variants.py", "fxc_variants.log", "battery + variants + 3D for H1 FX carry and H2 index trend")],
                     var=[MET / "fx_carry/variants.csv"],
                     dims="rate lag {1, 2*, 3 months} x rate-gap threshold {0, 0.25*, 0.5, 1.0 % p.a.} x vol window {20, 60*, 120} x rebalance {W*, M} x sizing {vol target*, fixed 1x} x direction {carry*, anti} x spread multiplier {0, 0.5, 1*, 1.5, 2, 3}"),
    "index_trend": dict(orig=[f"{P}/fxcarry_indextrend.py"], runs=[("(shared with fx_carry)", "../fx_carry/fxc_variants.log", "see reruns/fx_carry")],
                        var=[MET / "index_trend/variants.csv"],
                        dims="lookback set (8, as trend_xasset) x vol window {20, 60*, 120} x rebalance {W*, D, M} x sizing {vol target*, fixed 1x} x universe {all*, INDEX, COMMODITY} x direction {trend*, flip} x cost multiplier {0..3}"),
    "leadlag": dict(orig=[f"{P}/leadlag.py"], runs=[("leadlag_variants.py", "leadlag_variants.log", "battery H1/H2 + variants + 3D (defs from the copied leadlag.py)")],
                    var=[MET / "leadlag/H1/variants.csv", MET / "leadlag/H2/variants.csv"],
                    dims="per hypothesis: signal series {Brent*/WTI for H1, Nasdaq*/SP500 for H2} x signal look-back {1*, 2, 5, 10, 20 days} x holding {1*, 2, 5, 10 days, overlapping} x magnitude threshold {0*, 0.5, 1.0 x 250d sd} x direction {prereg*, reversed} x spread multiplier {0..3}; plus 5 per-pair rows (existing)"),
    "ict": dict(orig=[f"{P}/ict.py"], runs=[("ict_variants.py", "ict_variants.log", "reproduction table (REPRODUCTION.md) + battery per cell + variants + 3D")],
                var=[MET / "ict/variants.csv"],
                dims="cell {FVG, FVG_KZ, IFVG, IFVG_KZ, SWEEP, SWEEP_FVG}* x target {1, 1.5, 2*, 3 R, none} x max hold {12, 24, 48*, 96 H1 bars} x break-even at +1R {off*, on} x trailing 1R {off*, on} x direction {orig*, reverse}; base config x cost multiplier {0..3}, x session (4 server-hour blocks), x ATR/price tercile, x pair; M5 track-2 cells (existing, exploratory in the source)"),
    "continuation": dict(orig=[f"{P}/continuation.py"], runs=[("cont_variants.py", "cont_variants.log", "reproduction table + battery + variants + 3D")],
                         var=[MET / "continuation/variants.csv"],
                         dims="class {FX*, GOLD, CRYPTO} x period {D*, W*} x target {time*, 1, 1.5, 2*, 3 R} x hold multiplier {0.5, 1*, 2} x stop beyond level {0.25, 0.5*, 1.0 ATR} x break-even {off*, +1R} x direction {orig*, reverse}; base cells x cost multiplier {0..3}; FX base cells x pair"),
    "intraday_confluence": dict(orig=[f"{P}/intraday.py"], runs=[("intraday_variants.py", "intraday_variants.log", "reproduction table + battery + variants + 3D")],
                                var=[MET / "intraday_confluence/variants.csv"],
                                dims="cell C1-C4* x target {1, 1.5, 2*, 3 R, end-of-day} x break-even {off*, +1R} x stop buffer {0.1, 0.25*, 0.5, 1.0 daily ATR} x retest tolerance {0.05, 0.1*, 0.25} (C1, C3 only) x direction {orig*, reverse}; groups JUDGED*/GOLD/CRYPTO/CRYPTO_fee10/FX and both twins (existing); base x cost {0..3}, x entry-hour block, x instrument"),
    "level_map": dict(orig=[f"{AS}/levels/level_map.py"], runs=[("level_variants.py", "level_variants.log", "reproduction of 570 cells + 4 new horizons + battery + 3D")],
                      var=[MET / "level_map/variants.csv"],
                      dims="level kind (19) x event {TOUCH, BREAK, FALSE} x direction (2) x horizon {1*, 2, 4*, 8, 12*, 24*, 48, 72*, 120 h} x cost multiplier {0..3}; 570 existing cells = the starred horizons at 1x"),
    "htf_zones": dict(orig=[f"{P}/htf.py", f"{P}/htf_stack.py"], runs=[("htf_grid.py", None, "copies the 23-cell table from htf.out; no rerun")],
                      var=[MET / "htf_zones/variants.csv"], dims="23 timeframe x zone-type cells, all existing; no new variants"),
    "month_end": dict(orig=[f"{AS}/month_end_2026-11-09/power.py"], runs=[], var=[], dims="none (power-only study, see NOTE.md)"),
    "gotobi": dict(orig=[f"{AS}/gotobi_2026-11-09/power.py"], runs=[], var=[], dims="none (power-only study, see NOTE.md)"),
}


def sha(p):
    p = p.split(" ")[0]
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


for fam, cfg in FAM.items():
    d = R / fam
    d.mkdir(exist_ok=True)
    if d.is_symlink():
        d = R / fam  # index_trend -> fx_carry symlink: write into a separate file name
    lines = [f"# {fam}: run record (fork C, written {datetime.date.today()})", "", "Originals (read-only) and sha256:", ""]
    for o in cfg["orig"]:
        lines.append(f"- `{o}`  sha256 `{sha(o)}`")
    lines += ["", "Interpreter: `~/failed-edges/.venv/bin/python` (Python 3.14.4, numpy 2.5.4, pandas 3.1.1, numba 0.68.1),",
              "launched as `PYTHONWARNINGS=ignore tools/heavy.py --log <log> -- .venv/bin/python <script>` from this directory (nice 10, 1 slot).", ""]
    lines += ["| Script | Log/output | What | Wall time |", "|---|---|---|---|"]
    for Vendor-F1, log, what in cfg["runs"]:
        wall = "n/a"
        if log:
            lp = (R / fam / log)
            if lp.exists():
                m = re.findall(r"wall=([\d.]+)s", lp.read_text(errors="ignore"))
                wall = f"{float(m[-1]):.0f} s" if m else "n/a"
        lines.append(f"| `{Vendor-F1}` | `{log}` | {what} | {wall} |")
    lines += ["", "All variants other than the pre-registered rule(s) are EXPLORATORY (seen data)."]
    name = "RUN.md" if not (R / fam).is_symlink() else "RUN_index_trend.md"
    (R / fam / name).write_text("\n".join(lines) + "\n")
    vl = [f"# {fam}: variant catalogue", "", f"Dimensions (* = pre-registered / source value): {cfg['dims']}.", ""]
    tot = 0
    for vp in cfg["var"]:
        if not vp.exists():
            vl.append(f"- `{vp}`: not produced"); continue
        V = pd.read_csv(vp)
        tot += len(V)
        cnt = V["source"].astype(str).str.startswith("existing").value_counts()
        vl.append(f"- `{vp.relative_to(MET.parent)}`: {len(V)} variants ({int(cnt.get(True, 0))} existing, {int(cnt.get(False, 0))} new). "
                  "Each row: `variant` id, the parameters that changed (columns), `source`, and the battery key columns.")
        ex = V[V["source"].astype(str).str.startswith("existing")]
        vl += ["", "Existing variants reproduced from the source run:", "", "| variant id | source |", "|---|---|"]
        vl += [f"| {r.variant} | {r.source} |" for r in ex.itertuples()]
        vl += ["", "New variants: every other row of the CSV (id encodes what changed). EXPLORATORY (seen data).", ""]
    vl.append(f"Total variant rows: {tot}.")
    name = "VARIANTS.md" if not (R / fam).is_symlink() else "VARIANTS_index_trend.md"
    (R / fam / name).write_text("\n".join(vl) + "\n")
    print(fam, tot)
