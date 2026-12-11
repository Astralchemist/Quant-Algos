# LR-006 BTC funding-rate carry between venues

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-006 BTC funding-rate carry between venues: DEAD; failure mode COST." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | COST |
| Market | BTC/USDT perpetual funding on Binance, Bybit and OKX |
| Horizon | 8 h funding periods, positions held days to a year |
| Tested | 2026-10-02 |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3 venue pairs × 2 fee types (maker, taker) × 4 entry hurdles (0, 1, 2, 5 bp), plus a hindsight static position |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public funding-rate history · BTC perps, 3 venues · Binance–Bybit 2025-10-03 .. 2026-10-02 (OKX about 3 months) · 8 h settlements · 1,095 settlements for Binance–Bybit · in-sample |
| Latency design | each funding settlement · 8 h to months · maker or taker on two venues · latency sensitivity: none |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Funding rates differ between venues. Long the venue paying funding and short the one receiving it, and collect the spread.

## What it is about
Funding-rate arbitrage, widely promoted for crypto perpetuals as "delta-neutral yield". It is aimed at retail traders and small funds.

## How it was tested
`scripts/funding.py` on one year of public funding history. Rules trade when the spread clears a hurdle, paying fees; a hindsight static position is the upper bound (`scripts/funding.py: lines 140-163`).

## Result
- Mean absolute BTC funding spread Binance–Bybit 0.34 bp per 8 h; 0.25–0.28 bp for the OKX pairs (`docs/study/README.md: line 230`).
- Best static position, with hindsight: 0.6–0.9% a year gross on one leg (`same line`).
- Binance–Bybit, maker fees, 0 bp hurdle: 530 trades, APR −19.7%; 1 bp hurdle: 62 trades, −2.18% (`docs/evidence/funding.json: pairs."binance-bybit".strategies`).
- "Every rule that trades loses after fees." (`docs/study/README.md: line 230`).

## Why it does not work
Fee floor. BTC funding is tightly arbitraged: spreads of about a third of a basis point per 8 h. One round of fees exceeds weeks of carry. (inference) Larger players with lower fees keep the spread pinned.

## What would revive it
Altcoin funding spreads that persist above the round-trip cost (`docs/study/README.md: line 230`). On BTC: closed.

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `scripts/funding.py`, `docs/evidence/funding.json`, `docs/study/README.md` §4.7 and Figure 11
- private notes `01-Projects/Liquidity-Recycling-Engine/No Room in Cross-Venue Gaps or Funding Carry.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
