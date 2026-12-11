"""Convert algo-scan H1 mid bars (+ per-bar spread) into LEAN native forex quote bars.

READ-ONLY inputs (never h1f_*, never XAUUSD, never kalshi):
  ~/Development/algo-scan/holdout_mp/h1_<16 pairs>.npz   spread used: duka_spread (observed Dukascopy ask-bid)
  ~/Development/algo-scan/data/h1_<5 FX pairs>.npz        spread used: spread (IC 2026 median by minute; no
                                                           observed series exists for these files)
This mirrors the protocol "data" cost mode: duka_spread if present else spread
(protocol_2026-11-08/sweep.py:113-114, continuation.py:30, ict.py:44-46).

Output: ~/failed-edges/lean/data/<mode>/forex/oanda/hour/<sym>.zip  (<sym>.csv inside)
  line: yyyyMMdd HH:mm,bidO,bidH,bidL,bidC,0,askO,askH,askL,askC,0
  bid = mid - s/2, ask = mid + s/2 with s = spread_pips * pip * mult  (one spread per bar for all four prices)
  mode obs: mult 1;  zero: mult 0;  x2: mult 2 (the +0.5 pip/side slippage is applied in the algorithm)
Timestamps: IC server time (NY+7) written as-is; LEAN data time zone for oanda forex is UTC and the algorithms
run in UTC, so Time.Hour == server hour. Bars that do not start on the hour are floored to the hour and listed
in meta/<sym>_offhour.txt so the algorithms can apply scan.py's `minute % 60 == 0` entry rule.
Also writes meta/<sym>.csv: pip, comm_pips, swap_long, swap_short (MT5 sign, pips), source, spread field.
"""
import os, sys, io, zipfile
from pathlib import Path
import numpy as np

AS = Path("~/Development/algo-scan")
OUT = Path("~/failed-edges/lean/data")
HOLD = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "NZDUSD", "EURGBP", "EURJPY", "GBPJPY", "AUDJPY",
        "EURCHF", "AUDNZD", "GBPAUD", "NZDCAD", "EURNZD", "GBPCHF"]
SEEN = ["GBPCAD", "EURAUD", "USDCAD", "EURCAD", "AUDCAD"]
MODES = {"obs": 1.0, "zero": 0.0, "x2": 2.0}


def src(sym):
    p = AS / ("holdout_mp" if sym in HOLD else "data") / f"h1_{sym}.npz"
    assert p.name.startswith("h1_") and "h1f_" not in str(p) and "XAU" not in sym
    return p


def main():
    (OUT / "meta").mkdir(parents=True, exist_ok=True)
    for sym in HOLD + SEEN:
        z = np.load(src(sym))
        t = z["t"].astype("datetime64[m]")
        keep = t < np.datetime64("2026-01-01")            # belt and braces: nothing from 2026
        t = t[keep]
        o, h, l, c = (np.asarray(z[k], float)[keep] for k in "ohlc")
        field = "duka_spread" if "duka_spread" in z.files else "spread"
        sp = np.asarray(z[field], float)[keep]
        pip = float(np.ravel(z["pip"])[0])
        off = (t.astype(np.int64) % 60) != 0
        th = t.astype("datetime64[h]")
        assert len(np.unique(th)) == len(th), sym
        with open(OUT / "meta" / f"{sym}.csv", "w") as f:
            f.write("pip,comm_pips,swap_long,swap_short,source,spread_field\n")
            f.write(f"{pip},{float(np.ravel(z['comm'])[0])},{float(np.ravel(z['swap_long'])[0])},"
                    f"{float(np.ravel(z['swap_short'])[0])},{src(sym)},{field}\n")
        with open(OUT / "meta" / f"{sym}_offhour.txt", "w") as f:
            for x in th[off]:
                f.write(str(x).replace("T", " ")[:13] + ":00\n")
        # successor table: entry rules in scan.py test the ENTRY bar's own timestamp (minute array). LEAN decides at
        # the close of the previous bar, so it needs the next bar's start; only exceptions to "t + 1h, on the hour"
        # are listed.
        with open(OUT / "meta" / f"{sym}_next.csv", "w") as f:
            f.write("t,next_t,next_offhour\n")
            for i in range(len(th) - 1):
                if th[i + 1] - th[i] != np.timedelta64(1, "h") or off[i + 1]:
                    f.write(f"{str(th[i]).replace('T', ' ')}:00,{str(th[i + 1]).replace('T', ' ')}:00,{int(off[i + 1])}\n")
        if os.environ.get("META_ONLY"):
            continue
        stamp = [str(x).replace("-", "").replace("T", " ")[:11] + ":00" for x in th]
        for mode, mult in MODES.items():
            half = sp * pip * mult / 2.0
            lines = io.StringIO()
            for i in range(len(t)):
                b = (o[i] - half[i], h[i] - half[i], l[i] - half[i], c[i] - half[i])
                a = (o[i] + half[i], h[i] + half[i], l[i] + half[i], c[i] + half[i])
                lines.write(f"{stamp[i]},{b[0]:.6f},{b[1]:.6f},{b[2]:.6f},{b[3]:.6f},0,"
                            f"{a[0]:.6f},{a[1]:.6f},{a[2]:.6f},{a[3]:.6f},0\n")
            d = OUT / mode / "forex" / "oanda" / "hour"
            d.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(d / f"{sym.lower()}.zip", "w", zipfile.ZIP_DEFLATED) as zf:
                zf.writestr(f"{sym.lower()}.csv", lines.getvalue())
        print(sym, len(t), str(t[0]), str(t[-1]), field, "median", float(np.median(sp)), "offhour", int(off.sum()),
              flush=True)
    lean_data = Path("~/lean-engine/Lean/Data")
    for mode in MODES:
        for sub in ("symbol-properties", "market-hours"):
            dst = OUT / mode / sub
            if not dst.exists():
                os.symlink(lean_data / sub, dst)


if __name__ == "__main__":
    main()
