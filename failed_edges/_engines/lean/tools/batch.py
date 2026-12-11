"""Run a list of LEAN variants (and our simulator at the same rule and cost) and roll the results up.

usage: batch.py <slug> <specfile.py> [only=vid1,vid2] [jobs=3]
The spec file defines ALGO (C# class) and VARIANTS: a list of dicts
    vid   : variant id (directory name)
    cost  : zero | obs | x2           (see COST below)
    lean  : {param: value}            algorithm parameters (GetParameter)
    ours  : (strategy, {k: v}) | None  arguments for tools/oursim.py
    src   : "existing" | "extension"  where the variant comes from
    note  : free text
Outputs: <slug>/variants/<vid>/ (LEAN files, ours.csv, compare.json) and <slug>/variants.csv.
Every LEAN job: one pinned core out of 3-5, nice 10 (tools/run_lean.sh).
"""
import fcntl, json, os, queue, runpy, subprocess, sys, threading, time
import pandas as pd

ROOT = "~/failed-edges/lean"
# cost levels: zero = mid fills, no commission, no swap; obs = observed spread (protocol "data" mode) + $7/lot PRIOR +
# swap as the source; x2 = 2x the observed spread + 0.5 pip slippage per side + $7/lot + swap as the source
COST = {
    "zero": dict(mode="zero", lean={"comm-usd-side": "0", "swap": "off"}, ours={"spread_mult": "0", "comm_mult": "0", "swap": "0"}),
    "obs": dict(mode="obs", lean={}, ours={}),
    "x2": dict(mode="x2", lean={"slip-pips": "0.5"}, ours={"spread_mult": "2", "slip": "0.5"}),
}
LOCKDIR = f"{ROOT}/.cores"


def acquire_core():
    """global across batch processes: at most one LEAN job per core 3, 4, 5 (flock on .cores/<core>.lock)"""
    os.makedirs(LOCKDIR, exist_ok=True)
    while True:
        for c in (3, 4, 5):
            fh = open(f"{LOCKDIR}/{c}.lock", "w")
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return c, fh
            except BlockingIOError:
                fh.close()
        time.sleep(2)
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", NUMBA_CACHE_DIR=f"{ROOT}/.numba_cache")


def run_one(slug, algo, v):
    d = f"{ROOT}/{slug}/variants/{v['vid']}"
    os.makedirs(d, exist_ok=True)
    cost = COST[v.get("cost", "obs")]
    params = {**v["lean"], **cost["lean"]}
    st = f"{d}/STATISTICS.txt"
    if not (os.path.exists(st) and "Total Orders" in open(st).read()):
        core, fh = acquire_core()
        try:
            subprocess.run([f"{ROOT}/tools/run_lean.sh", d, v.get("algo", algo), cost["mode"], str(core)] +
                           [f"{k}={x}" for k, x in params.items()], check=False)
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN); fh.close()
    res = {"vid": v["vid"], "src": v.get("src", ""), "cost": v.get("cost", "obs"), "note": v.get("note", ""),
           "params": json.dumps(v["lean"], sort_keys=True)}
    if v.get("ours"):
        strat, kw = v["ours"]
        kw = {**kw, **cost["ours"]}
        oc = f"{d}/ours.csv"
        if not os.path.exists(oc):
            subprocess.run(["taskset", "-c", "3-5", "nice", "-n", "10", "python3", f"{ROOT}/tools/oursim.py", strat, oc] +
                           [f"{k}={x}" for k, x in kw.items()], env=ENV, check=False,
                           stdout=open(f"{d}/ours.log", "w"), stderr=subprocess.STDOUT)
        if os.path.exists(oc) and os.path.exists(f"{d}/trades.csv"):
            subprocess.run(["python3", f"{ROOT}/tools/compare.py", d, oc, f"risk={params.get('risk', '0.002')}",
                            f"json={d}/compare.json"], stdout=subprocess.DEVNULL, check=False)
    print(f"done {slug}/{v['vid']}", flush=True)
    return res


def rollup(slug, variants):
    rows = []
    for v in variants:
        d = f"{ROOT}/{slug}/variants/{v['vid']}"
        r = {"vid": v["vid"], "src": v.get("src", ""), "cost": v.get("cost", "obs"), "params": json.dumps(v["lean"], sort_keys=True),
             "ours_args": json.dumps(v["ours"][1], sort_keys=True) if v.get("ours") else ""}
        if os.path.exists(f"{d}/compare.json"):
            c = json.load(open(f"{d}/compare.json"))
            for side in ("lean", "ours"):
                for k, x in c[side].items():
                    r[f"{side}_{k}"] = x
            for k in ("matched", "share_of_lean", "share_of_ours", "same_side", "mean_dR", "corr_R", "stop_mean_R_lean",
                      "stop_mean_R_ours", "nonstop_mean_dR"):
                r[f"match_{k}"] = c["match"].get(k)
        st = f"{d}/STATISTICS.txt"
        if os.path.exists(st):
            for line in open(st):
                line = line.strip()
                if " " in line:
                    k, x = line.rsplit(" ", 1)
                    r[f"LEAN {k}"] = x
        rows.append(r)
    pd.DataFrame(rows).to_csv(f"{ROOT}/{slug}/variants.csv", index=False)


def main():
    slug, spec = sys.argv[1], sys.argv[2]
    kw = dict(a.split("=", 1) for a in sys.argv[3:])
    S = runpy.run_path(spec)
    variants = S["VARIANTS"]
    todo = [v for v in variants if "only" not in kw or v["vid"] in kw["only"].split(",")]
    jobs = int(kw.get("jobs", 3))
    q = queue.Queue()
    for v in todo:
        q.put(v)

    def worker():
        while True:
            try:
                v = q.get_nowait()
            except queue.Empty:
                return
            try:
                run_one(slug, S["ALGO"], v)
            except Exception as e:                     # keep the batch going; the error is recorded
                print(f"FAILED {v['vid']}: {e}", flush=True)

    ts = [threading.Thread(target=worker) for _ in range(jobs)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    rollup(slug, variants)


if __name__ == "__main__":
    main()
