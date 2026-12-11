# LR-007 Next-interval order-flow imbalance as a taker signal

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-007 Next-interval order-flow imbalance as a taker signal: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | BTC/USDT linear perpetuals on Binance USDⓈ-M, Bybit and OKX |
| Horizon | Next 1 s or 10 s interval |
| Tested | 2026-10-02 |
| Pre-registered | no (exploratory, beside the Cont–Kukanov–Stoikov replication) |
| Configs / comparisons | 3 venues × 2 intervals (1 s, 10 s); OFI deciles |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket best quotes + trades · BTCUSDT perps, 3 venues · 2026-10-02, about 1.4 h · 1 s and 10 s intervals · not recorded as a single n (17 five-minute blocks per session for the depth slope) · in-sample |
| Latency design | interval close · one interval (1–10 s) · taker · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Order-flow imbalance (OFI) at the best quotes in this interval predicts the price change in the next. A taker can trade it.

## What it is about
Cont, Kukanov and Stoikov (2014) show price change is linear in contemporaneous OFI. Many traders read that as a forecasting signal. It is aimed at short-horizon algorithmic traders.

## How it was tested
`scripts/replications.py` uses the engine's production `orderflow::best_quote_ofi`. It regresses next-interval price change on this interval's OFI with Newey–West errors (`docs/study/README.md: lines 111-116`).

## Result
- Contemporaneous fit replicates: R² 0.47–0.61 at 1 s, 0.62–0.67 at 10 s (`docs/study/README.md: lines 98-103`).
- Next interval at 1 s: significant, R² 1.1–3.1%, t 6.9–12.9 (`docs/study/README.md: line 113`).
- The strongest OFI decile is followed by only 9.5–25.9 ticks (1.0–2.6 USDT per BTC), against 86.6 USDT of taker round-trip fees (`same line`).
- At 10 s, not significant: t 1.0–2.0 (`docs/study/README.md: line 114`).

## Why it does not work
Fee floor. The forecast is real but tiny: the best decile moves price by about 1–3% of the taker round trip. The large OFI effect is contemporaneous: it explains a move, it does not predict one (`docs/study/README.md: line 116`).

## What would revive it
A longer sample in which next-interval OFI predicts moves larger than the fee hurdle (private notes `Order-Flow Imbalance Replication.md: Caveats`). Not at retail fees.

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `scripts/replications.py`, `docs/evidence/replications.json`, `docs/study/README.md` §4.1
- private notes `01-Projects/Liquidity-Recycling-Engine/Order-Flow Imbalance Replication.md`, `03-Resources/Explaining a Move Is Not Predicting One.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
