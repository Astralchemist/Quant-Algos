# reruns/mfx: MyFxBook vendor trade lists (battery only)

| Date (UTC) | Command | Original script / input sha256 | Wall |
|---|---|---|---|
| 2026-11-12 ~12:40 | `cd ~/failed-edges/reruns/mfx && PYTHONDONTWRITEBYTECODE=1 nice -n 10 ../../.venv/bin/python mfx_run.py` | `parse_myfxbook.py` copied from `~/myfxbook-algos/parse_myfxbook.py` sha256 72d7fd5a8f87eaebc514d42ebb49773e874b1184fb8a1f0797072f3aa287f816 (unchanged copy) | 45 s |

Inputs (read-only): `~/myfxbook-algos/systems/<slug>/trades.csv` (pull #1) and `~/myfxbook-algos/pull2/<slug>/{hist/*.html,hist1.json}` (pull #2, 7 full-history systems).
Outputs: `metrics/mfx_*/{metrics.json,metrics.md,trades.csv,variants.csv}`, `models3d/mfx_*/cost_x_holding_meanR.*`, `summary.csv`.
Nothing reproduces a ledger number here (the ledger has no per-system battery); MyFxBook's own headline numbers are in `~/myfxbook-algos/summary.csv` for comparison.
Caveats: Vendor-F8-JM and the pull-2 profit-hidden accounts fall back to pips; Vendor-G2's CSV columns are shifted (profit sits in the `pips` column), so its R uses that column; mfx_p2_Vendor-F3 uses pips (profit hidden).
