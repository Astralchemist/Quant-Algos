# snr_levels: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | snr_levels (grid-level only) |
| n_configs | 648 |
| best_fit_t | 1.001 |
| best_cfg | (2, 0.2, 0.1, 1.0, 1.5, 3, True) |
| best_val_t | 0.5181 |
| best_test_t | -1.151 |
| cfgs_test_mean_positive_pct | 38.89 |
| source | algo-scan/results/snr_scan.csv |
| verdict | 'Do not replace the weekly MR with a Malaysian SNR engine' (SNR_STRATEGY.md) |

Notes:
- Grid-level only, numbers copied from results/snr_scan.csv (ATR units, pre swap-fix run of 11-05).
- Ledger RUNS.md #14: best fit t 1.00, test t -1.15. No per-period returns stored -> no Sharpe/DSR/PBO.
