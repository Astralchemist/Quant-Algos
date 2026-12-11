# reruns/duka_Vendor-G1: Vendor-G1 burst breakout (duka #9 E1/E2, #10 E3), Dukascopy XAUUSD ticks 2023-2024

| Date (UTC) | Command | Original sha256 | Wall |
|---|---|---|---|
| 2026-11-12 ~13:45-14:02 | `tools/heavy.py -n 1 -- .venv/bin/python hg_run.py` | gold_burst_eval.py d298a2c63512334f1b1f364a547205ed0396dd5bfb1297407fc71ac6e3a6a781; gold_trail_eval.py eb578e959d885df7fa6cc4d25644490fed1311071a3a42a3bececc8e9438f337 | 1021.8 s |

Reproduction (hg_check.out): for all 18 prereg variants (12 E1/E2 + 6 E3, normal costs), trades and net $/lot are identical to ~/duka/gold_holdout.out and ~/duka/gold_trail.out (e.g. X2.0-P0-E1 238 trades, -7160; X2.0-P15-E3 74, -468). This holds for both the copy's simulate() and the extended sim2().
