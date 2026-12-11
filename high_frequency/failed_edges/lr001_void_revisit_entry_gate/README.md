# LR-001 Liquidity-void revisit entry gate (pre-registered)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-001 Liquidity-void revisit entry gate (pre-registered): DEAD; failure mode NOSIG (+ COST, POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | NOSIG (+ COST, POWER) |
| Market | BTC/USDT linear perpetuals on Binance USDⓈ-M, Bybit and OKX |
| Horizon | Take profit at +450 ticks, otherwise exit at the touch after 60 s |
| Tested | 2026-10-02 (session E recorded 18:22–19:22 EAT) |
| Pre-registered | yes (`docs/calibration.md` "Pre-registered test (session E)", git commit `94dbd07`; no sha256 recorded) |
| Configs / comparisons | Primary P2 vs ungated control; P0, P1, P3 also reported; 3 hypotheses H1–H3; as-registered and bug-fixed builds |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine (not on the research server; local copy deleted) |
| Sample data | Public WebSocket feeds, top-20 depth + trades, one local monotonic clock · BTCUSDT perps on 3 venues · 2026-10-02, sessions A–E, about 1.4 h total · event-level (ms) · E: control 388 cycles, P2 7 cycles; pooled B–E P2 13 cycles · holdout = session E (3,600.4 s), D = exploratory, A–C = training |
| Latency design | every book event (engine has zero order latency) · up to 60 s per cycle · maker entry (passive, 0.001 BTC children), maker take-profit or touch exit · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Entering passively only when price revisits a recent liquidity void selects better round trips than entering whenever flat. The gated strategy is profitable at retail fees.

## What it is about
Built on Farmer et al. (2004): large price moves come from gaps in book liquidity. The engine's own idea was to harvest price revisits to such "voids" while recycling small inventory quanta (`docs/study/README.md: lines 9-21`). It is aimed at an automated crypto market maker on retail fee tiers.

## How it was tested
Three hypotheses were committed before session E was replayed (`docs/calibration.md: lines 86-90`). H1: the gate beats the control, Welch t > 2. H2: gated mean net > 0 with t > 2. H3: the H1 difference has the same sign in D and E. Both sides used identical exits, retail fees (maker 200 ppm, taker 500 ppm) and the proportional L2 queue model (`docs/calibration.md: line 55`). The ungated control (`lre cycle-control E 450 60 5 200`) is the null. Intervals are a moving-block bootstrap (`docs/evidence/robustness.json: "method"`).

## Result
- As registered: P2 faulted at 714.4 s; P2 minus control −2,370 atoms, t = −1.32 (`docs/calibration.md: lines 102, 111`).
- Fixed build, E: control 388 cycles at −4,774 atoms; P2 7 cycles at −7,669 atoms; H1 t = −1.51 (`docs/calibration.md: lines 123-129`).
- In USDT per BTC per round trip, E: control −47.7 [−51.5, −44.9]; gated −76.7 [−109.4, −39.8]; difference −28.9 [−62.1, +7.9] (`docs/study/README.md: line 184`).
- D (seen before E): difference +36.0 [+9.2, +62.2], n = 6 (`docs/study/README.md: line 183`).
- Pooled B–E: difference +1.1 [−27.5, +29.5] (`docs/study/README.md: line 185`).
- P3 with no fees still lost 3,227 atoms per cycle in E (`docs/calibration.md: line 127`).
- H1, H2 and H3 all fail (`docs/calibration.md: line 129`).

## Why it does not work
No selection skill: gated and ungated trips lose the same, about 47 USDT per BTC per trip (`docs/calibration.md: line 154`). The take-profit cluster is identical for both; losses come from 60 s exits after price moved away (`docs/study/README.md: line 195`). The seat itself loses to adverse drift plus fees (see LR-002). Power is low. Price left the fixed 102.4 USDT corridor after about 12 minutes. Only about 15 minutes of E was testable (`docs/calibration.md: lines 133-139`).

## What would revive it
A new pre-registered test with deeper books (Bybit 200 levels, OKX 400) and a re-centring corridor. Gated cycles must beat the ungated control with t > 2 on fresh data (`docs/study/README.md: line 212`; private notes `01-Projects/Liquidity-Recycling-Engine/Pre-Registered Void Gate Test.md: Caveats`).

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `docs/calibration.md`, `docs/calibration-output.txt`, `docs/study/README.md` §4.4, `docs/evidence/robustness.json`, `scripts/robustness.py`
- Recordings are withheld under exchange terms; only their checksums are public (`docs/evidence/recordings.sha256`). Not copied.
- private notes `01-Projects/Liquidity-Recycling-Engine/Pre-Registered Void Gate Test.md`, `03-Resources/Liquidity Voids.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
