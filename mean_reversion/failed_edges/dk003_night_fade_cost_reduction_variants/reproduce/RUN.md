# reruns/duka_night_fade: night "fade the last move" family (duka #4/#5 caution filter, #6 cost variants, #11 books)

Originals (sha256 in ORIGINAL_SHA256.txt): sim_candles.py 9abcff72..., cost_eval.py 2c9b132e..., holdout_eval.py 5c40d747..., criterion6_eval.py dcfbcd33..., diagnose_years.py 2557367f..., night_conditions.py 71e19760....
The copies of cost_eval.py and sim_candles.py add only a trade-list dump (diff shown in the session log). All outputs are written here; none go to ~/duka.

| Date (UTC) | Command | Wall | Result |
|---|---|---|---|
| 2026-11-12 12:47 | `COST=1.3 STRESS_COST=2.72 nice python3 holdout_eval.py ~/duka/night_conditions_full.csv > holdout_repro.out`; `COST=1.3 python3 criterion6_eval.py ... > criterion6_repro.out` | 66 s | V0-V10 rows IDENTICAL to ~/duka/holdout.out (tolerance 0) |
| 2026-11-12 12:49 | `nice .venv/bin/python caution_run.py` | 127 s | metrics/duka_night_fade_caution, models3d/duka_night_fade_caution |
| 2026-11-12 ~13:50 | `tools/heavy.py -n 1 -- bash run_repro.sh` (= `SPREAD_MULT=1 python3 cost_eval.py ~/duka/npz_cost ~/vendor-F1-research 2006-01-01 2010-12-31 holdout`) | 675.7 s | all 18 rows IDENTICAL to the normal-cost holdout table in ~/duka/cost_holdout.out (X4-M-C7: 1775 trades, -0.50 pips/trade, -894 pips, 1/5 years) |
| 2026-11-12 ~13:00 | `tools/heavy.py -n 1 -- .venv/bin/python nf_grid.py validate` (nf_engine.py = numba port of sim_candles/cost_eval) | 12.0 s | validate.csv: holdout X4-M-C7 1775 trades, -894.06 pips; seen 2011-25 6556 trades, +916 pips (source 916); X4-L5 1618 trades (source 1618). Exact on every cost-variant row checked. npz/ and npz_cost/ are byte-identical for the 3 pairs (cmp) |
| 2026-11-12 14:15 | `tools/heavy.py -n 1 -- .venv/bin/python nf_grid.py grid 3000` | 392.5 s | grid_cfg.csv (3,107 configs), grid_mo.npy (gitignored *.npy) |
| 2026-11-12 ~14:25 | `tools/heavy.py -n 1 -- .venv/bin/python nf_post.py` | see heavy_nfpost.log | metrics/duka_night_fade_books, metrics/duka_night_fade_cost, models3d/duka_night_fade |

Not rerun (CPU budget): the #11 books via the sim_candles.py copy. They are reproduced with nf_engine (book A = A shared on the 3 pairs, 2006-2025).
Note on the ledger: the 1775-trade, -894-pip holdout row is the normal-cost table. The -4367 figure in ~/duka/cost_holdout.out is the stress (x2.75 spread) table.
