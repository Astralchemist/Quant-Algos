# LR-002 Joining the touch as a maker at retail fees

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="LR-002 Joining the touch as a maker at retail fees: DEAD; failure mode STRUCT (+ COST)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD |
| Failure mode | STRUCT (+ COST) |
| Market | BTC/USDT linear perpetuals on Binance USDⓈ-M, Bybit and OKX |
| Horizon | Markouts from 100 ms to 5 s after each fill |
| Tested | 2026-10-02 (sessions A–D) |
| Pre-registered | no (exploratory fill study) |
| Configs / comparisons | 3 venues × 4 sessions × 4 fill models (strict, pessimistic, proportional, optimistic) × 3 latencies (0, 50, 200 ms) |
| Source repo | GitHub Astralchemist/liquidity-recycling-engine |
| Sample data | Public WebSocket feeds, top-20 depth + trades · BTCUSDT perps, 3 venues · 2026-10-02 sessions A–D, about 25 minutes · event-level (ms) · e.g. session C proportional/50 ms: 915 / 998 / 746 fills on Binance / Bybit / OKX · in-sample |
| Latency design | every book event · flattened by markout horizon (≤5 s) · maker, post-only, one tick behind the touch · latency sensitivity: ms |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
A maker who always joins the best bid and ask earns the spread. Passive fills at the touch are the cheap side of the market.

## What it is about
Plain passive market making: quote both sides at the touch and collect the spread. It is the default "be the house" idea taught for crypto bots. It is aimed at retail-tier algorithmic traders.

## How it was tested
Shadow probes: one 0.001 BTC child per side, venue and fill model. Each re-quotes at the touch, post-only, and never touches the ledger (`docs/phase9-validation.md`; private notes `Adverse Drift at the Touch.md: Evidence`). Markouts split into captured spread and drift. An unconditional volatility control gives the 1 s σ.

## Result
- Drift 1 s after a fill: −41 to −66 ticks against the probe, 0.6–0.7 of the unconditional 1 s σ, on every venue and session (`docs/phase9-validation.md: line 124`).
- Session C, proportional, 50 ms: 1 s markout −68.0 / −56.6 / −69.4 ticks on Binance / Bybit / OKX (`docs/phase9-validation.md: lines 90-92`).
- Retail maker fee 200 ppm ≈ 173 ticks per BTC; a fill costs about −241 ticks, "roughly −280 ppm of notional per fill" (`docs/phase9-validation.md: line 126`).
- Best documented rebates 40–50 ppm do not cover the 1 s drift alone (about 64 ppm) (`docs/phase9-validation.md: line 127`).
- Fill-model bounds hold: Binance C drift −68.7 (strict) to −46.8 (optimistic) (`docs/phase9-validation.md: lines 98-101`).

## Why it does not work
Adverse selection. Touch fills happen mostly when price is about to move through the quote. The 1 s drift eats more than the spread, and the retail maker fee is larger still. On Binance and OKX the touch also lags the other venues. So fills land worse than the composite mid (private notes `Adverse Drift at the Touch.md: "Negative spread capture too"`).

## What would revive it
A fee tier with a rebate above about 64 ppm, or a session where 1 s drift after touch fills is near zero. The pick-off filter is the one related open lead, reported separately (not a dead end).

## Evidence
- GitHub Astralchemist/liquidity-recycling-engine: `docs/phase9-validation.md`, `docs/phase9-study-output.txt`, `docs/study/README.md` §4.3
- private notes `01-Projects/Liquidity-Recycling-Engine/Adverse Drift at the Touch.md`, `03-Resources/Adverse Selection.md`
- copies in <https://github.com/Astralchemist/liquidity-recycling-engine> (taken from GitHub main at commit ac40f57, cloned 2026-11-12)


Full code, data manifest and raw outputs: <https://github.com/Astralchemist/liquidity-recycling-engine>.
