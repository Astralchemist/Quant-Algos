# weekly_mr_holdout16: RUN log (fork B, 2026-11-12, UTC)

| Time | Original | sha256 (original) | Command | Wall |
|---|---|---|---|---|
| 12:37 | holdout_mp/mp_eval.py (copy: HERE -> read-only source dir, scan import -> patched copy, build() disabled) | 6777e86c42c057f841d62041a5b77ec25b35e24384fa13103b297ff4fce0d8bd | tools/heavy.py -- ./run.sh (python3 mp_eval.py > out/mp_holdout.out) | 45 s |
| ~13:3x | (new) run_h16.py | - | tools/heavy.py -- .venv/bin/python run_h16.py | 104 s |
| 14:1x | (new) ../fix_pbo_dsr.py | - | tools/heavy.py -- .venv/bin/python fix_pbo_dsr.py weekly_mr_holdout16 .../variant_monthly.npz 0.01 | 6 s |

Reproduction: out/mp_holdout.out VERDICT block and V1/V2/stress/Dukascopy/19-pair lines are identical to
holdout_mp/mp_holdout.out (V1 15169 trades -0.046 R t -5.97; V2 12415 -0.029 t -3.63; 19-pair 14366 -0.027) -> REPRODUCED exactly.
run_h16.py (gsim) gives V1 15169 / -0.0459, V2 12415 / -0.0294, 19-pair 14366 / -0.0267.
