# LEAN native-Linux validation rig

Runs QuantConnect LEAN in the official engine image (native Linux, no Wine,
no broker). Source clone for reference: `~/Development/lean`.

## Data

`data/custom/euraud/m5.csv` — EURAUD M5 from Dukascopy (bid), 2025-01-01 to
2026-11-01, timestamps shifted +2 h to match the public trade history's
server clock. Format: `YYYYMMDD HH:MM,open,high,low,close`.

`data/symbol-properties/` and `data/market-hours/` are copied from the image
(`/Lean/Data`) because mounting over `/Lean/Data` hides the image's copies.

## Run

```bash
./run_backtest.sh
```

Results are written to `results/`. The strategy is `EuraudM5.py`, a LEAN port
of `myfxbook-algos/systems/Vendor-F1-EURAUD/algo.py`.

## First result (2025-01-01 → 2026-10-30)

```
Net Profit          94.46 %
Win Rate            74 %
Sharpe              1.073
Max Drawdown        39.70 %
Total Orders        731
Total Fees          2,558.50 AUD
```

Costs: 3.5 AUD per side per 100k, 0.6 pip constant slippage. Position sizing
0.02 lots per 100 AUD of equity, capped at 10 lots.

## Known gaps

- Single symbol (EURAUD); the original also traded AUDCAD.
- No equity stop / portfolio guard, hence the 39.7 % DD vs 6 % published.
- Bid-only data; constant slippage instead of a live spread series.
- Date range is 22 months, not the full 7.8 years.
