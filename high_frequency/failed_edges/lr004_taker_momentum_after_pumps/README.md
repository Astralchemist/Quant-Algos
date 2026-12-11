# LR-004 Taker momentum after 3σ / 5σ BTC pumps

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-004 Taker momentum after 3σ / 5σ BTC pumps: DEAD; failure mode NOSIG (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST) |
| Market | BTC/USDT linear perpetuals on Binance USDⓈ-M, Bybit and OKX |
| Horizon | Enter at the pump candle's close, exit one candle later (1 s or 5 s candles) |
| Tested | 2026-10-02, after the pre-registered test |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3 venues × 2 candle lengths (1 s, 5 s) × 2 thresholds (3σ, 5σ) = 12 cells |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket trade prints by receive time · BTCUSDT perps, 3 venues · 2026-10-02, all sessions, about 1.4 h · 1 s and 5 s candles · 95–115 3σ pumps per venue at 1 s; 1–18 in other cells · in-sample |
| Latency design | candle close · one candle (1–5 s) · taker both ways · latency sensitivity: ms (the test ignores entry latency, so it is an upper bound) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
After a very large one-second move, price keeps going. A taker who jumps in at the close of the pump candle profits.

## What it is about
"Ride the pump" momentum, common in retail crypto trading and pump-chasing bots. It is aimed at retail traders on taker fees.

## How it was tested
`scripts/momentum.py`. A pump is a candle move of at least kσ of the previous 120 candles. Continuation is compared with the base rate over every consecutive candle pair. The taker test pays the fee both ways (`docs/calibration.md: lines 197-200`).

## Result
- 3σ 1 s pumps continue 56.2% / 56.2% / 59.6% (Binance / Bybit / OKX) vs base rates 58.2% / 58.0% / 55.7%; z −0.39 / −0.35 / +0.77 (`docs/calibration.md: lines 206, 210, 214`).
- 5σ 1 s pumps continue less often: 35.3% / 50.0% / 40.0% (`docs/calibration.md: lines 207, 211, 215`).
- A continuation lasts about 2 s with a mean excursion of 11–16 USDT per BTC (`docs/calibration.md: line 223`).
- Next candle, net of taker fees: −85.3 to −94.1 USDT per BTC for 1 s pumps; round-trip taker fees about 87 USDT per BTC (`docs/calibration.md: lines 206-215, 225`).

## Why it does not work
No signal, then a fee floor. Continuation after a pump equals the base rate for any candle. Even a perfect exit at the run's peak (11–16 USDT) is far below the ~87 USDT taker round trip. With 12 cells read, the one z ≈ −1.9 cell is expected by chance (private notes `No Momentum After BTC Pumps.md: Caveats`).

## What would revive it
Continuation clearly above the base rate on a registered, longer sample, with an excursion larger than the taker round trip. Possibly on far more volatile assets, not BTC (private notes `03-Resources/Dead Ends.md: LRE section`).

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `scripts/momentum.py`, `docs/evidence/momentum.json`, `docs/calibration.md` "Momentum after a mega pump", `docs/study/README.md` §4.7
- private notes `01-Projects/Liquidity-Recycling-Engine/No Momentum After BTC Pumps.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
