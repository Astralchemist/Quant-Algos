# passive_fade: metric battery (NET)

| Metric | Value |
|---|---|
| Edge / variant | passive_fade (grid-level only) |
| n_cells | 144 |
| cells_net_1725_positive | 0 |
| best_cell | rn50_h60_touch_mid_F1 |
| best_cell_net_1725_pips | -2.038 |
| best_cell_t_1725 | -12.12 |
| median_net_1725_pips | -2.626 |
| median_real_minus_twin_pips | 0.1722 |
| source | protocol_2026-11-08/passive_fade_cells.csv, passive_fade.out |
| verdict as stated | 144 cells, 0 positive; 'Unsupported that passive entry rescues the minute fade' (RUNS.md #51) |

Notes:
- Trade-level battery NOT computed: passive_fade.py charges commission from data/h1f_*.npz (sealed 2026 files), and its cells store only period means/t. Numbers copied from protocol_2026-11-08/passive_fade_cells.csv.
- DSR/PBO not computable without per-period returns; Sharpe/Max DD n/a.
