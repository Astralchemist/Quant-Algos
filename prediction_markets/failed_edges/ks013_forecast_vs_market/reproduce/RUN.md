# reruns/kalshi_forecast: Kalshi study 3, forecast vs market (pre-registered, REJECTED in source)

| Date (UTC) | Command | Original sha256 | Wall |
|---|---|---|---|
| 2026-11-12 12:54-12:59 | `tools/heavy.py -n 1 -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python kalshi_fc_run.py` | `~/kalshi/forecast/compare.py` 4de5984dd88cb2ddbabc552bb7191a83ec87698a7e7987b313861a34d87fef40 (copy patched only: H = ~/kalshi/forecast) | 285.6 s |

Inputs read-only: ~/kalshi/forecast/{fcst,cli,candles,events.jsonl}. ~/kalshi/data2 never read.
Reproduction (forecast_repro.out): events 2985, decisions 5953, trades 18234; DISCOVERY n=7580 -3.24c; HOLDOUT n=10654 -2.62c; null median -2.12c, 95th -1.84c.
Source (04-raw-outputs/forecast_vs_market_20261109_1317.txt): identical on every number (tolerance 0.01c).
