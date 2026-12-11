# LR-005 Cross-venue gap trading on BTC perpetuals

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-005 Cross-venue gap trading on BTC perpetuals: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | BTC/USDT linear perpetuals, Binance USDⓈ-M vs Bybit vs OKX |
| Horizon | Instant convergence trade between two venues |
| Tested | 2026-10-02, after the pre-registered test |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3 venue pairs; 2 cost levels (maker and taker round trip) |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket top-20 depth, one local clock · BTCUSDT perps, 3 venues · 2026-10-02, about 1.4 h · midpoints sampled per event · about 74,000 samples · in-sample |
| Latency design | each sample · seconds · maker or taker on two venues · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
BTC perpetual prices drift apart between venues. Buying the cheap venue and selling the dear one captures the gap.

## What it is about
Cross-exchange arbitrage, the classic crypto bot idea. It is aimed at retail traders with accounts on several exchanges.

## How it was tested
Gaps between venue midpoints were measured on one local clock. They were compared with a two-venue round trip at retail maker and taker fees (`docs/study/README.md: line 226`).

## Result
- Median gap 4–6 USDT per BTC; 99th percentile 21–23 (`docs/study/README.md: line 226`).
- The gap exceeded the 69 USDT maker round-trip cost on two venues in one sample out of about 74,000 (`same line`).
- It never exceeded the 173 USDT taker cost (`same line`).
- Maximum divergence in an earlier session was 381 doubled ticks (19 USDT) (`docs/phase8-validation.md: line 78`).

## Why it does not work
Fee floor. The venues are tightly arbitraged by faster, cheaper participants. Gaps are an order of magnitude smaller than retail costs. The composite reference is itself noisy at 1 ms, σ 0.46–0.77 USDT (`docs/study/README.md: line 248`).

## What would revive it
Gaps on a thinner asset that persist beyond the round-trip cost (private notes `No Room in Cross-Venue Gaps or Funding Carry.md: Caveats`). On BTC: closed.

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `docs/study/README.md` §4.7 and Figure 10, `docs/phase8-validation.md`
- private notes `01-Projects/Liquidity-Recycling-Engine/No Room in Cross-Venue Gaps or Funding Carry.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
