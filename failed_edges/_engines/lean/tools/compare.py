"""Compare one LEAN run (trades.csv + STATISTICS.txt) with our simulator's trade list for the same rule/period.
usage: compare.py <lean-run-dir> <oursim.csv> [risk=0.002] [json=out.json]
Metrics on both trade lists, in R and as a closed-trade equity at a fixed fraction risk per trade (compounded, trades
ordered by exit): trades, net %, mean R, win rate, max DD (% of the closed-trade equity peak) and in R.
Matching: trades with the same pair and entry bar (hour). Reports matched share and the mean |dR| on matched trades.
"""
import json, sys
import numpy as np, pandas as pd


def metrics(R, exit_order, risk):
    R = np.asarray(R, float)[np.argsort(np.asarray(exit_order), kind="stable")]
    eq = np.cumprod(1 + risk * R)
    peak = np.maximum.accumulate(np.r_[1.0, eq])[1:]
    cum = np.cumsum(R); pk = np.maximum.accumulate(np.r_[0.0, cum])[1:]
    return dict(trades=int(len(R)), net_pct=float(100 * (eq[-1] - 1)) if len(R) else 0.0,
                mean_R=float(R.mean()) if len(R) else float("nan"), sum_R=float(R.sum()),
                win=float((R > 0).mean()) if len(R) else float("nan"),
                maxdd_pct=float(100 * ((peak - eq) / peak).max()) if len(R) else 0.0,
                maxdd_R=float((pk - cum).max()) if len(R) else 0.0)


def lean_stats(path):
    """every STATISTICS line: the value is the last whitespace-separated token, the key is the rest"""
    st = {}
    for line in open(path):
        line = line.strip()
        if " " in line:
            k, v = line.rsplit(" ", 1)
            st[k] = v
    return st


def main():
    run, ours = sys.argv[1], sys.argv[2]
    kw = dict(a.split("=", 1) for a in sys.argv[3:])
    risk = float(kw.get("risk", 0.002))
    L = pd.read_csv(f"{run}/trades.csv")
    O = pd.read_csv(ours)
    L["entry"] = pd.to_datetime(L.entry_bar_time); O["entry"] = pd.to_datetime(O.entry)
    lm = metrics(L.R.values, pd.to_datetime(L.exit_time).values, risk)
    om = metrics(O.R.values, pd.to_datetime(O.exit).values, risk)
    M = L.merge(O, on=["sym", "entry"], suffixes=("_lean", "_ours"))
    same_side = (M.side_lean == M.side_ours).mean() if "side_ours" in M and len(M) else float("nan")
    match = dict(matched=int(len(M)), share_of_lean=float(len(M) / max(len(L), 1)),
                 share_of_ours=float(len(M) / max(len(O), 1)), same_side=float(same_side),
                 mean_abs_dR=float((M.R_lean - M.R_ours).abs().mean()) if len(M) else float("nan"),
                 mean_dR=float((M.R_lean - M.R_ours).mean()) if len(M) else float("nan"),
                 corr_R=float(np.corrcoef(M.R_lean, M.R_ours)[0, 1]) if len(M) > 2 else float("nan"),
                 lean_reasons=L.reason.value_counts().to_dict())
    if len(M):
        # stop exits: LEAN fills a triggered stop at min(stop, bar close) (FillModel.cs:378); measure the extra loss
        st = M[M.reason == "stop"]
        match["stop_trades_matched"] = int(len(st))
        match["stop_mean_R_lean"] = float(st.R_lean.mean()) if len(st) else float("nan")
        match["stop_mean_R_ours"] = float(st.R_ours.mean()) if len(st) else float("nan")
        nst = M[M.reason != "stop"]
        match["nonstop_mean_dR"] = float((nst.R_lean - nst.R_ours).mean()) if len(nst) else float("nan")
    res = dict(risk=risk, lean=lm, ours=om, match=match, lean_statistics=lean_stats(f"{run}/STATISTICS.txt"))
    if "json" in kw:
        json.dump(res, open(kw["json"], "w"), indent=1, default=str)
    print(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
