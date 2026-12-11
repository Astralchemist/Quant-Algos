# LR-008 Bybit leading Binance and OKX (lead-lag)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-008 Bybit leading Binance and OKX (lead-lag): DEAD; failure mode DECAY (+ STRUCT)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | DECAY (+ STRUCT) |
| Market | BTC/USDT linear perpetuals, Bybit vs Binance USDⓈ-M and OKX |
| Horizon | 50–100 ms |
| Tested | 2026-10-02 (Phase 8 sessions) |
| Pre-registered | no (exploratory) |
| Configs / comparisons | 3 venue pairs × 3 sessions, best lag within ±10 bins, 50 ms and 100 ms bins; signed aggressive volume also checked |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket feeds on one local clock · BTCUSDT perps, 3 venues · 2026-10-02: a 60 s and two 300 s sessions · 50 ms and 100 ms bins · not recorded as a bin count · in-sample |
| Latency design | each bin · tens of ms · taker on the lagging venue · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Bybit's midpoint moves 50–100 ms before Binance and OKX. Watching Bybit lets a trader act on the other venues first.

## What it is about
Cross-venue lead-lag, a classic HFT idea ("one exchange leads price discovery"). It is aimed at latency-sensitive traders.

## How it was tested
Pearson correlation of midpoint changes at lags within ±10 bins, per session and venue pair (`docs/phase8-validation.md: lines 82-89`).

## Result
- First 60 s session: Bybit leads Binance by 100 ms, ρ 0.355 (0.152 at lag 0) (`docs/phase8-validation.md: line 86`).
- Earlier 300 s session: Bybit leads by 50 ms, ρ 0.325 (0.217 at 0) (`same file: line 87`).
- Final 300 s session: lag 0 for every pair, ρ 0.387 / 0.251 / 0.358 at 50 ms (`same file: line 88`).
- "The apparent Bybit lead did not persist across sessions." (`same file: line 91`).
- Signed aggressive volume: a Binance–OKX 500 ms pairing (ρ 0.467) did not reproduce (`same file: line 93`).

## Why it does not work
It faded: the lead appeared in early sessions and was gone in the final one. It is also confounded by feed mechanics. Bybit pushes depth every 20 ms while Binance and OKX push every 100 ms, and each venue has its own network path (`docs/phase8-validation.md: line 91`). An apparent lead can be a cadence artefact, not price discovery.

## What would revive it
Many sessions with significance testing, and timestamps that remove push cadence (`docs/phase8-validation.md: line 93`). Not implemented.

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `docs/phase8-validation.md` "Lead/lag (§28)", `docs/phase8-live-output.txt`
- private notes `03-Resources/Dead Ends.md` (LRE section)
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
