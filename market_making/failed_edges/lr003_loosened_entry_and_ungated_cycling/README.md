# LR-003 Loosened entry and ungated two-sided cycling

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-003 Loosened entry and ungated two-sided cycling: DEAD; failure mode COST (+ STRUCT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST (+ STRUCT) |
| Market | BTC/USDT linear perpetuals on Binance USDⓈ-M, Bybit and OKX |
| Horizon | Take profit at +450 ticks, otherwise exit at the touch after 60 s |
| Tested | 2026-10-02, after the pre-registered test |
| Pre-registered | no (exploratory; no untouched data remained) |
| Configs / comparisons | 6 rungs: L0–L4 plus the ungated dual control |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket feeds, top-20 depth + trades · BTCUSDT perps, 3 venues · sessions B–E pooled, 1.42 h · event-level (ms) · 1 to 569 round trips per rung · in-sample (all sessions reused) |
| Latency design | every book event · up to 60 s · maker entry, 0.001 BTC children · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
The void gate traded too rarely. Loosening the entry, down to quoting both sides whenever flat, would add enough trades to profit.

## What it is about
"More trades will average out the losses." It is a common response to a strategy that fires too seldom. It is aimed at the same retail-fee crypto market maker as LR-001.

## How it was tested
Each rung keeps identical exits, fees and risk limits; configs in `config/calibration/` (`docs/calibration.md: lines 171-180`). L3 loosens the detector; L4 adds two quote levels and net inventory up to 4; the ungated dual quotes both sides whenever flat.

## Result
- L0: 1 round trip, 0.7 per hour, +1,079 atoms (`docs/calibration.md: line 186`).
- L1: 13 trips, −4,580 ± 1,501; L2: 20, −5,139 ± 1,162; L3: 26, −4,970 ± 1,088; L4: 59, −5,055 ± 547 (`docs/calibration.md: lines 187-190`).
- Ungated dual: 569 trips, 402.4 per hour, −4,693 ± 263 atoms (`docs/calibration.md: line 191`).
- In study units: 0.7 to 402 trips per hour, loss per trip −46 to −51 USDT per BTC (`docs/study/README.md: line 201`).

## Why it does not work
Fee floor plus adverse drift, set by the seat, not the entry. Frequency multiplies trips but leaves the loss per trip unchanged. So total losses scale with activity (`docs/calibration.md: line 193`). (inference) This is the same drift-vs-√n arithmetic as KS-009.

## What would revive it
A rung whose mean per trip is positive with t > 2 on a fresh, pre-registered session (private notes `Loosening the Entry Scales the Loss.md: Caveats`). Otherwise closed.

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `docs/calibration.md` "Loosening the two-sided entry", `docs/study/README.md` §4.5, `config/calibration/`
- private notes `01-Projects/Liquidity-Recycling-Engine/Loosening the Entry Scales the Loss.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
