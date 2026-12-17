from pathlib import Path
C="~/failed-edges/reruns/mega_common"
def sub(f, a, b):
    p=Path(C)/f; s=p.read_text()
    assert a in s, (f,a)
    p.write_text(s.replace(a,b))
sub("mp_eval.py",'HERE = Path(__file__).parent','HERE = Path("~/Development/algo-scan/holdout_mp")  # failed-edges copy: data dir of the original')
sub("mp_eval.py",'sys.path.insert(0, str(HERE.parent / "code"))','sys.path.insert(0, str(Path(__file__).parent))  # failed-edges copy: use copied scan/mr_engine')
sub("scan.py",'fw = np.load(DATA / f"h1f_{sym}.npz")','raise RuntimeError("failed-edges: h1f_* (2026 forward/holdout) is SEALED; set SURR=1")')
sub("sweep.py",'sys.path.insert(0, str(MP)); sys.path.insert(0, str(MP.parent / "code"))','sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy')
sub("sweep.py",'OUT = Path("~/Development/algo-scan/protocol_2026-11-08") / COSTMODE','OUT = Path(os.environ.get("FE_OUT", "~/failed-edges/reruns/mega_common/out")) / COSTMODE  # failed-edges copy')
sub("sweep.py",'OUT.mkdir(exist_ok=True)','OUT.mkdir(parents=True, exist_ok=True)')
for f in ["sweep2.py","families.py","score.py","score_any.py","edge_map.py"]:
    sub(f,'sys.path.insert(0, "~/Development/algo-scan/protocol_2026-11-08")','sys.path.insert(0, "~/failed-edges/reruns/mega_common")  # failed-edges copy')
for f in ["sweep.py","sweep2.py","families.py"]:
    sub(f,'Pool(6)','Pool(int(__import__("os").environ.get("HEAVY_WORKERS", 1)))')
print("ok")
