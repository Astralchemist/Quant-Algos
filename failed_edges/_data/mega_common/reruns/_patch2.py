from pathlib import Path
R = Path("~/failed-edges/reruns")
MC = '"~/failed-edges/reruns/mega_common"'
def sub(f, a, b):
    p = R / f; s = p.read_text(); assert a in s, (f, a); p.write_text(s.replace(a, b, 1))
pp = "protocol_pockets_portfolio/"
sub(pp+"audit.py", 'sys.path.insert(0, str(Path(__file__).resolve().parent))', f'sys.path.insert(0, {MC}); sys.path.insert(1, str(Path(__file__).resolve().parent))  # failed-edges copy')
sub(pp+"audit.py", 'H = Path(__file__).resolve().parent', 'H = Path("~/Development/algo-scan/protocol_2026-11-08")  # failed-edges copy: read stored raws (read-only)')
sub(pp+"audit.py", 'pd.DataFrame(rows).to_csv(H / "audit_summary.csv", index=False)', 'pd.DataFrame(rows).to_csv(Path(__file__).resolve().parent / "audit_summary.csv", index=False)  # failed-edges copy')
sub(pp+"portfolio.py", 'import numpy as np, audit as A', 'import numpy as np, audit as A\nimport pickle; DUMP = {}  # failed-edges: dump portfolio monthly series')
sub(pp+"portfolio.py", 's = stats(b["p"]); res[(K, tag)] = s', 's = stats(b["p"]); res[(K, tag)] = s; DUMP[(mode, K, tag)] = b["p"]; pickle.dump(DUMP, open("portfolio_series.pkl", "wb"))')
sub(pp+"pockets.py", 'import numpy as np, audit as A', 'import numpy as np, audit as A\nimport pickle; DUMP = {}  # failed-edges: dump mean switched series')
sub(pp+"pockets.py", '    r, n = measure(R), measure(N)', '    r, n = measure(R), measure(N)\n    DUMP[mode] = dict(real_sw=switched(R)[0].mean(0), real_on=R.mean(0), null_sw=switched(N)[0].mean(0)); pickle.dump(DUMP, open("pockets_series.pkl", "wb"))')
for f in ("mega_combo/mega_combo.py", "mega_combo/exits_regime.py"):
    sub(f, 'sys.path.insert(0, str(MP)); sys.path.insert(0, str(MP.parent / "code"))', f'sys.path.insert(0, {MC})  # failed-edges copy')
sub("mega_combo/mega_combo.py", 'tab.to_csv(f"~/Development/algo-scan/mega_sweep/combo_', 'tab.to_csv(f"~/failed-edges/reruns/mega_combo/combo_')
sub("mega_combo/mega_combo.py", '    corr = pd.DataFrame(raw).fillna(0).corr().iloc[0, 1]', '    pd.to_pickle(rows, f"~/failed-edges/reruns/mega_combo/combo_streams_{\'stress\' if stress else \'base\'}.pkl")  # failed-edges dump\n    corr = pd.DataFrame(raw).fillna(0).corr().iloc[0, 1]')
sub("mega_combo/exits_regime.py", 't.to_csv(f"~/Development/algo-scan/mega_sweep/exits_', 't.to_csv(f"~/failed-edges/reruns/mega_combo/exits_')
sub("mega_combo/exits_regime.py", '    A = pd.concat(rows)', '    A = pd.concat(rows)\n    A.to_pickle(f"~/failed-edges/reruns/mega_combo/exits_trades_{\'stress\' if stress else \'base\'}.pkl")  # failed-edges dump')
sub("mega_grid/grid_costs.py", 'D = "~/Development/algo-scan/mega_sweep"; sys.path.insert(0, D)', 'D = "~/failed-edges/reruns/mega_grid"; sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy')
sub("mega_grid/grid_costs.py", 'Pool(6)', 'Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1)))')
print("ok")
