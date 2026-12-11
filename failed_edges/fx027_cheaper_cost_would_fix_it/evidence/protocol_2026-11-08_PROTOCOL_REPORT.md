# FX tests re-run under the Analysis Protocol (2026-11-08)

Everything below is reproducible from this folder:
- `run_all.sh`: every sweep at 3 cost levels.
- `audit.py` → `audit.out`
- `breakeven2.py` → `breakeven2.out` (supersedes the breakeven block in audit.py, which crashed and mixed eligibility masks)
- `level_audit.py` → `level_audit.out`
- `~/myfxbook-algos/fx_rates_from_data.py`

## Inputs and alignment
- **Prices:** Dukascopy H1 bid/ask, 19 pairs, 2007–2025 (`holdout_mp/h1_*.npz`, `data/h1_*.npz`). The night fade uses M1 bid/ask.
- **Alignment rule:** trade-time. Each signal uses data up to the prior bar close, and entry is at the next bar open. R is booked in the month of the exit bar. Discovery = 2007–16 and check = 2017–25, both by exit month (level map: by event bar).
- **Cost modes:**
  - gross = zero cost (fade: 1× observed bid/ask).
  - data = observed quoted spread only.
  - prior = frozen worst case.
- **Comparisons implied per cost mode:** 61,236 + 93,312 + 7,200 + 1,458 configs + 306 edge-map cells + 570 level cells = **164,082**. With 3 cost modes, that is 492,246.
- **Correction:** one-sided 5% Bonferroni within each family (t bar 3.75–4.88), with Newey-West t (lag 3 months; level map clustered by date).

## Priors used (not traceable to data rows)
| Item | Where | Status |
|---|---|---|
| IC spread table (0.2–1.5 pip) | `holdout_mp/mp_eval.py` SPREAD | PRIOR; replaced by the observed spread in "data" mode |
| $7/lot commission, USD pip values | `mp_eval.py` USD_PIP, comm | PRIOR; excluded in data/gross |
| Slippage 0.5 pip/side; spread ×2; swap ×2 | `sweep.py`, `families.py` | PRIOR; excluded in data/gross |
| Swap rates (3 pairs from IC, others −1 pip) | `mp_eval.py` IC_SWAP | PRIOR; excluded in data/gross |
| Crisis window dates (GFC, SNB/CNY, COVID, 2022) | `score*.py`, `audit.py` | PRIOR (dates from general history); `no_crisis_rule` perturbation shows the effect |
| MyFxBook USD conversion rates | `screen_pull2.py` | was PRIOR, now from data; no verdict changed |

## Claims table
| # | Claim (source) | Class | Evidence (file: row) | Materiality | Conf. | Would reverse it |
|---|---|---|---|---|---|---|
| 1 | 0 survivors of ~163k at worst-case cost (CONCLUSIONS.md) | **Supported** | `audit.out`: "[repro sweep/sweep2/fade] IDENTICAL"; the grid real rows are identical (null rows differ only by RNG draw order, see note); prior blocks all show "survivors: real 0" | neither: the result rests on prior costs, see #3 | 95 | — |
| 2 | Signal ≈ 0; costs decide (CONCLUSIONS.md) | **Supported** | `breakeven2.out`: top-1% gross-discovery configs (≥100 trades) graded 2017–25 gross: sweep −0.0001, sweep2 +0.0029, grid +0.0002 R/trade, ~50% positive | decision | 80 | a family or a pre-registered portfolio with gross check > +0.03 R/trade and t above the bar |
| 3 | Only all-in cost < ~0.5 pip would change this (CONCLUSIONS.md caveat) | **Contradicted** | `audit.out` data-mode blocks (observed spread only, EURUSD median 0.4 pip): best discovery t 3.68 / 2.86 < Bonferroni 4.79 / 4.88; top-1% net check −0.039 / −0.037 R/trade (`breakeven2.out`) | **decision**: a cheaper broker won't unlock these families | 80 | the same at a sub-0.2-pip spread with a check-positive top decile |
| 4 | Profitable-looking configs are luck (CONCLUSIONS.md) | **Supported** | gross: real survivors 1,693 vs scrambled-dates median 1,166, max 3,750 (sweep); 3,422 vs 2,130 / 5,338 (sweep2); data mode: 148 vs 48 / 260, 36 vs 89 / 752. Discovery winners reverse: Spearman(disc, check) real −0.07 vs null +0.10 (sweep, gross) | decision | 85 | real survivors above the scrambled max **and** positive persistence |
| 5 | Grid: zero gross edge (session 2026-11-08) | **Supported** | `audit.out` grid/gross: check median real +0.0028, null +0.0062 R/trade; best real t +3.03 < bar 3.98 | decision | 80 | — |
| 6 | Night fade loses in every period (CONCLUSIONS.md) | **Supported** for the sign; the "0 survivors" part is **not informative** | fade at 1× observed spread: check-positive 0.000, median −0.088 R/trade. Power: even a planted +0.2 R/trade edge passes the frozen rule only 8% of the time at prior cost (GFC window) | magnitude | 85 | — |
| 7 | Level map: 0 PASS / 0 CAND (levels/RESULT.md) | **Supported**, but **low power** | `level_audit.out`: reproduction 1e-15; 0 cells above NW-Bonferroni 3.75; winners reverse (Spearman −0.17 vs scrambled +0.25). A planted edge of +1 cost unit is detected in 15% of cells, +2 cost units in 38% | magnitude | 75 | — |
| 8 | Edge map: best raw edge ~0.5–0.7× worst-case cost (CONCLUSIONS.md) | **Supported** (prior mode reproduced exactly) | `prior/edge_map.out` = `mega_sweep/edge_map.out`; data mode 0 PASS, best discovery t 3.15 | neither | 85 | — |
| 9 | Mega-combo of top picks: −0.9 to +0.2 R/yr in 2017–25 (score_any.out) | **Supported** (stored output, re-run at prior cost only) | `mega_sweep/score_any.out` MEGA COMBO table | relevant to the portfolio idea | 70 | a pre-registered portfolio at data cost |
| 10 | MyFxBook screen (pull2) | prior FX rates were a **Prior-conflict**, now fixed | `pull2/screen_priorFX.csv` vs `screen.csv`: 0 verdict changes | neither | 95 | — |

**Not re-examined (no claim either way):**
- "BE / trail / partial TP make no difference"
- the 2017–25 regime split choice
- the holdout_mp pre-registered weekly MR result

## Power: "no effect" vs "not detectable"
Planted true net edges (centred null twins), detected by the frozen rule plus the Bonferroni bar, at prior cost:

| Planted edge (R/trade) | sweep | sweep2 | grid | fade |
|---|---|---|---|---|
| 0.02 | 23% | 4% | 58% | 0% |
| 0.05 | 53% | 30% | 94% | 0% |
| 0.10 | 75% | 56% | 100% | 0% |

**Reading:** for sweep and sweep2, an edge of 0.05 R/trade or less is mostly undetectable one config at a time. #2 bounds it in a different way: the selected configs show ~0 gross edge out of sample.

## Steelman
- Real picks beat the null picks consistently but slightly:
  - sweep top-1% gross check: −0.0001 vs null −0.0315 R/trade.
  - The mega-combo real portfolio beat the null in all 6 rows by ~0.5–1.4 R/yr.
- If a small real effect exists, it is ~0.03 R/trade. That is below the observed spread alone (~0.04 R/trade, `breakeven2.out`).

## Controls and perturbations
- **Perturbations:** split year 2015/2017 and positive-years 0.55/0.65 change survivor counts smoothly. None flips a family from 0 to non-zero at prior cost.
- **Crisis rule (a prior):** removing it adds 1 survivor (sweep, prior), which is below the scrambled-dates control's max of 2.
- **Random-direction null is not clean for the grid and sweep2:** null twins are gross-positive there (grid: null 85% check-positive). The grid adds against the move whichever way it starts, and random sides can carry a drift exposure. Scrambled dates is the primary control for those families.

## Notes
- **Grid null rows differ from the stored run:** `families.py` draws the fade random sides first when it runs both families. The stored grid run was grid-only, so its null random sides differ. All real grid rows are identical.

## Pre-registered portfolio test (run once, 2026-11-08): FAIL in all 3 cost modes
Rules and hashes: `PREREGISTERED_portfolio.md`, `portfolio.sha256`. Output: `portfolio.out`. Picks use 2007-16 only and are scored on 2017-25.
At zero cost and K = 20, two of the three pass rules failed (t and real-vs-null).

| Cost | K=20 real, 2017-25 | Random-direction portfolio | Verdict |
|---|---|---|---|
| gross | +7.6%/yr, t 2.11, maxDD 19.9%, N_eff 5.0 | +12.7%/yr, t 3.78 | FAIL (t below 2.39; random beat real) |
| data (spread only) | -9.1%/yr, t -2.39, maxDD 74% | -7.5%/yr | FAIL |
| prior | -6.9%/yr (1 pick: 4 eligible, 3 dropped as correlated > 0.5) | -9.6%/yr | FAIL |

- Combining did diversify: check correlation 0.04-0.16, N_eff 5-16.5. The average it diversified was ~0 before costs and negative after costs.
- **Claim "many small algos combined reach 5%/yr":** Contradicted for these families. Confidence 85.
  - Would reverse it: components with a positive out-of-sample net mean.
- A random-direction portfolio is gross-positive (+12.7%/yr). This is consistent with the note above: random-direction twins carry drift or structural exposure, so the gross mode cannot separate signal from exposure.

## Pre-registered "pockets" test (run once, 2026-11-08): FAIL
Rules: `PREREGISTERED_pockets.md`. Output: `pockets.out`.
Rule: an algo trades a month only if its own previous 12 months were positive. Measured on 2017-25 across all 163,206 configs.

| Cost | Configs positive, switched | Always on | Scrambled dates (median / 95th) | Null twins switched | Time on | Verdict |
|---|---|---|---|---|---|---|
| data | 13.9% | 11.6% | 14.2% / 19.5% | 12.2% | 25% | FAIL |
| prior | 3.6% | 2.1% | 3.6% / 5.5% | 3.1% | 6% | FAIL |

- **Claim "algos have pockets we can stay in and cut the bleeding":** Contradicted. Confidence 85.
- Switching cuts losses, but only by keeping the losing configs switched off (on just 6-25% of the time).
- The share of winners equals what switching produces on scrambled months. So the good stretches don't persist beyond chance, and the random-direction twins improve by the same amount.
- Would reverse it: a switch whose positive share beats the scrambled 95th percentile on fresh 2026+ data.

## Week-long mean-reversion transplant (#1): NOT RUN, would not be a valid test
- A near-identical rule (z168 at 2.5, 16 pairs) already failed its pre-registered holdout on 2026-11-06 (`holdout_mp/mp_holdout.out`).
- Every year 2007-25 has now been seen for this family, so a re-test would be exploratory only.

## Pre-registered slow trend across FX + gold + crypto (#5): FAIL
Rules: `PREREGISTERED_trend.md`. Output: `trend.out`. Hashes: `trend.sha256`.
Assets: 31 (19 FX, gold, 11 crypto perpetuals), weekly rebalancing, 2008-2026.

| | %/yr | NW t | maxDD | Weeks |
|---|---|---|---|---|
| Portfolio (crypto fee 0.05% = PRIOR) | +1.52 | +1.41 | 22.9% | 984 |
| FX class | -0.33 | -0.43 | 24.7% | 940 |
| Gold | +2.59 | +1.25 | 43.7% | 933 |
| Crypto (funding = data) | +3.72 | +1.55 | 8.9% | 321 |

- Timing null (200 circular shifts): median +0.34, 95th percentile +1.79 %/yr. The real result does not clear it.
- Sign-flip: -1.84 %/yr.
- Both halves are positive (+1.1 / +1.9 %/yr), but P1 (t > 2) and P2 (beat the null) fail.
- **Claim "slow cross-asset trend is a tradable edge here":** Unsupported (weak positive, not distinguishable from timing luck). Confidence 75.
  - Would reverse it: the same rule on fresh data (2026+) or on more asset classes (indices, commodities) clearing t > 2 and the null.
- **Known gaps:**
  - FX swap/carry omitted (no data).
  - Index and commodity data unavailable (the Dukascopy download from this server is stalled).
  - Gold maxDD 43.7% at a 10% vol target is high; not investigated further.

## Pre-registered crypto funding carry (#6): PASS on its frozen rules, with material caveats
Rules: `PREREGISTERED_carry.md`. Output: `carry_clean.out`. Hashes: `carry.sha256`.
- Run with `~/market-data/.venv/bin/python` because the pickle needs pyarrow. No code change.
- Strategy: long spot + short perpetual, 11 Binance coins, 2020-01 .. 2026-10.

| Strategy | %/yr on capital (1.5x notional) | NW t | Halves (to 2023-06 / after) | Worst day | maxDD |
|---|---|---|---|---|---|
| A always-on, prior fees | **+6.55** | 4.08 | +9.2 / +3.8 | -2.7% | 4.8% |
| B on when 7-day funding > 0, prior fees | +6.92 | 4.63 | +10.6 / +3.1 | -0.6% | 1.4% |

- B beats its timing null: 95th percentile +4.84 %/yr.
- Return comes almost entirely from funding; the basis part is ~0 except SOL at -1.9 %/yr.
- BNB and SOL are ~0 or negative.

**Claims:**
- **"Hedged funding carry earned a positive return 2020-26":** Supported. Confidence 85.
- **"It earns >= 5%/yr going forward":** Contradicted by the recent rows. A by year: 2024 +7.7, 2025 +1.9, 2026 +0.8 %/yr. Funding has decayed: BTC funding on capital 2021 +20.4, 2025 +3.4, 2026 +2.1 %/yr. Materiality: magnitude and decision. Confidence 75.
- **"Worst day > -5%, so it is safe":** Unsupported as a safety claim. Liquidation of the short leg is NOT modelled.
  - Daily closes show perp rises within a month (between rebalances) of +71% (BTC) to +708% (DOGE). A 1-day max is +390% for DOGE and > +50% for 7 of 11 coins.
  - With 0.5 margin the short would have been liquidated unless spot gains were moved to margin daily or margin were >= 1x notional. That lowers the return on capital (x1.5/2.0 at 1x margin) and adds operational risk.
- **Not modelled:** exchange/counterparty risk, intraday spikes, borrow/transfer costs, fees are a PRIOR (they barely matter for A).

## Open search with sealed 2026 holdout (2026-11-08): candidate found, holdout INCONCLUSIVE (leaning negative)
Rules: `PREREGISTERED_search.md`. Hashes: `search.sha256` (verified before the holdout run).
Outputs: `search.log`, `search/CANDIDATE.json`, `search/HOLDOUT_RESULT.txt`.
- **Search:** stopped after batch 1 (20,000 configs). Bar = 8.23, set by a random-direction twin; the Bonferroni bar was 4.56.
- **Candidate:** grid basket on AUDCAD.
  - Rule: RSI 20/80 trigger, up to 3 legs 2.43 ATR apart, basket TP 0.09 ATR x legs, stop 12.6 ATR, max hold 288 h.
  - 2007-25: 267 trades, +0.021 R/trade, t 8.62, both halves positive.
- **Holdout 2026:** 21 trades, -0.028 R/trade, t -0.57. Ten small wins, then one -0.9 R loss in January.
  - Rule verdict: INCONCLUSIVE (n < 30). The direction is negative.
- **Reading:** the candidate is a "small target, huge stop" structure.
  - Its own random-direction twin scored almost as well (t 8.23), so there is no directional signal. The t-score
    is inflated because losses are rare, not because there is an edge.
  - Swap is not charged, although legs are held for days.
- **Claim "the search found a ready algo":** Contradicted for this candidate. Confidence 80.
- **Holdout status:** AUDCAD's 2026 bars are now used. The other 10 holdout pairs are still unseen.

## Open search ROUND 2 (2026-11-08): NO CANDIDATE in 1,000,000 configs
Rules: `PREREGISTERED_search_r2.md`. Hashes: `search_r2.sha256`. Log: `search_r2.log`. Per-batch results: `search_r2/batch_*.pkl`.
Changes from round 1: each config must beat its own random-direction twin, swap is charged (broker figures, PRIOR), and AUDCAD is excluded.

- 1,000,000 real configs plus their twins. Final Bonferroni bar t = 5.33. Passes: 0.
- Every high-t config was a grid basket. Their margin over their own twin was at most t of about 2.4, median about 0.9, and most had fewer than 200 trades.
- The largest margins over the twin came from configs that lose heavily themselves (t -20 to -42) and only lose less than their random twin.
- **Claim "a ready FX algo exists in this search space":** Contradicted at this budget and bar. Confidence 85.
  - Would reverse it: a different kind of edge, not more draws from this space.
- **2026 holdout:** UNUSED for the 10 remaining pairs. It stays sealed.

## Pre-registered FX carry (H1) + index/commodity trend (H2) (2026-11-08): both FAIL
Rules: `PREREGISTERED_fxcarry_indextrend.md`. Output: `fxcarry_indextrend.out`. Data: FRED, hashed in `../data_fred/fred.sha256`.

Disclosure: an earlier attempt (16:34) was interrupted by the user. It wrote the hash file and an empty output; no result was produced or seen. The files are unchanged (hash verified).

**H1, FX carry (19 pairs, rates from FRED, 2008-25):** total -0.01 %/yr, t -0.01.
- The interest accrual earned +1.61 %/yr.
- The price moves lost -1.62 %/yr. High-yield currencies fell by about the rate gap, so on average there was no carry premium here.
- Timing null 95th percentile: +0.81 %/yr.
- **Verdict:** FAIL. Confidence 80.

**H2, index + commodity trend (NASDAQ, Nikkei, S&P 500, Dow, Brent, WTI, gas; 2008-26):** +1.11 %/yr, t 0.98.
- That is BELOW the timing-null median of +1.69 %/yr (95th: +3.45 %/yr). The small positive is long-drift exposure, not trend timing.
- **Verdict:** FAIL. Confidence 75.

## Pre-registered cross-market lead-lag into FX (2026-11-08): both FAIL
Rules: `PREREGISTERED_leadlag.md`. Output: `leadlag_clean.out`. Hashes: `leadlag.sha256`.

| Hypothesis | Same-day link (corr) | Next-day net | t | Gross | Verdict |
|---|---|---|---|---|---|
| H1 Brent -> CAD pairs | +0.14 | -5.4 %/yr | -3.20 | -2.2 %/yr | FAIL |
| H2 Nasdaq -> AUDJPY/EURJPY/GBPJPY/AUDUSD/NZDUSD | +0.48 | -3.5 %/yr | -1.89 | +0.05 %/yr | FAIL |

- The links are real on the same day: FX moves WITH oil and equities.
- Nothing is left for the next day. The gross return is ~0 (equities) or slightly negative (oil), and daily
  flipping costs ~3 %/yr in spread.
- **Claim "other markets lead FX by a day":** Contradicted at daily resolution. Confidence 85.
- **Not tested:** intraday lead-lag (minutes to hours). That needs synchronous intraday data for oil and
  equities, which we do not have.

## Pre-registered time & neighbours map + minute patterns (2026-11-08): 0 survivors of 4,224 cells
Rules: `PREREGISTERED_timemap.md`. Output: `timemap.out`. All cells: `timemap_cells.csv`. Hashes: `timemap.sha256`.
Bar t = 4.23. Cost = spread + commission, 0.6-4.8 pips per trade.
- **Survivors:** 0. Matched-noise draws: 0 / 0 / 0.
- **A, hour x weekday candle direction:**
  - Best: EURCAD Tuesday 10:00 server (London open) long, check t 3.68. Below the bar.
  - Power is low: median MDE 1.99 pips vs a typical |gross| of 0.40.
  - **Verdict:** NOT DETECTABLE for small effects; no large effect exists.
- **B, previous candle -> next by hour:**
  - Best: EURCAD 00:00 server fade, t 3.46. This is the rollover hour, where the cost table (MT5 bar minimum spread) understates the real spread.
- **C, neighbour pair leads:**
  - Best t 0.17; 0 of 1,368 cells positive in both periods.
  - Power is good (MDE 0.41 pips) and the gross is ~0.09 pips.
  - **Verdict:** Contradicted. Confidence 85.
- **D, minute patterns (5 CAD/AUD pairs):**
  - A REAL, persistent gross effect exists: FADING minute breakouts, spikes, z-stretches and round-number crosses earns +0.2 .. +0.6 pips gross. The direction was chosen on 2007-16 and held in 2017-25 for 107 of 120 cells.
  - This is about 2-5x smaller than the ~1.1-pip all-in cost, so the net is negative everywhere.
  - Microstructure caveat: mid-quote reversal can be partly quote noise.
  - **Verdict:** Supported that minute mean-reversion exists; Contradicted that it is tradable at retail cost. Confidence 80.
  - Would reverse it: an all-in cost below ~0.4 pip, e.g. commission-free raw spread or rebates.

## EXPLORATORY: minute fade with passive limit-order entry (2026-11-08): negative everywhere
Script: `passive_fade.py` (design in its docstring, hashed before the run). Output: `passive_fade.out`, `passive_fade_cells.csv`.
- **Result:** 144 cells. Net per trade is -1.7 .. -3.0 pips in BOTH periods. 0 cells positive.
- **Fill rates:** 20-76%.
- **Random-side twins** through the same passive fills: -2.0 .. -3.3 pips.
  - The fade signal adds ~+0.3 pips over random, consistent with timemap part D.
  - The fills themselves lose ~1.5 pips: adverse selection under the trade-through fill rule.
- **Limits of this test (material):**
  - M1 OHLC cannot model queue position. "Fill only if the other side trades through" is a worst-case fill model,
    and on Dukascopy's ~2-pip quotes it forces at least ~1 pip of adverse move per fill.
  - A real raw-spread book with tick data could fill at less adverse prices.
- **Verdict:** Unsupported that passive entry rescues the minute fade. Confidence 60: the fill model dominates the answer.
  - Would reverse it: tick or order-book data (the broker's MT5 tick export) showing passive fills with < 0.5 pip of adverse selection.

## Pre-registered ICT rulebook (FVG, IFVG, sweep, sweep+FVG, killzones) (2026-11-08): all FAIL
Rules: `PREREGISTERED_ict.md`. Output: `ict.out`. Hashes: `ict.sha256`. 2R target, 48-bar time stop, spread + commission.

| Cell | H1 19 pairs, R/trade 07-16 / 17-25 | Random-direction twin 17-25 | M5 5 pairs (exploratory) 17-25 |
|---|---|---|---|
| FVG | -0.061 / -0.103 | -0.099 | -0.237 |
| FVG in killzone | -0.066 / -0.094 | -0.093 | -0.185 |
| IFVG | -0.126 / -0.171 | -0.158 | -0.393 |
| IFVG in killzone | -0.077 / -0.139 | -0.123 | -0.294 |
| Sweep (Judas) | -0.123 / -0.155 | -0.154 | -0.354 |
| Sweep + FVG (MSS) | -0.050 / -0.056 | -0.069 | -0.121 |

- Win rates are 0.32-0.37 against the ~0.33 needed to break even at 2R before costs.
- Real is approximately equal to the random-direction twin in every cell: the setups carry no directional information. Costs then make them negative. M5 is worse because costs are larger relative to the risk.
- Sweep + FVG is the "least bad" cell (+0.013 R over its twin on H1). Not significant.
- **Claim "ICT setups give a directional edge in FX":** Contradicted for this rulebook. Confidence 85.
  - Would reverse it: a different, pre-specified ICT definition beating its twin on unseen data. Tuning these definitions on 2007-25 would be overfitting.
- **2026 holdout:** not used (no survivors). It stays sealed for the 10 pairs.

## PHASE 1 top-down POI census (recognition only, no trades) (2026-11-08)
Script: `poi_census.py` (definitions in its docstring; hashes in `poi_census.sha256`). Output: `poi_census.out`. Data: `poi_census.pkl`.
Bug disclosure: v1 had a confluence-window bug (0 confluent cases by construction). It was fixed in v2. v1 output: `poi_census_v1_confluence_bug.out`. Only the confluence block changed.
- **Recognition:** 19 pairs, 2007-25, about 1.3M POIs. Per pair per year:
  - H1: FVG 558, OB 562, S/R 508, equal-highs/lows liquidity 211, S&D 25.
  - H4: 164 / 144 / 124 / 49 / 10.
  - D: 27 / 24 / 19 / 8 / 1, plus 509 previous-period levels.
  - W / M / Y: single digits.
  - 0-6% of zones are already broken at confirmation.
- **Triggers:** 85-93% of valid zones are revisited (H1-D). Random twins at the same distances are revisited at the same rate.
  The trigger rate comes from distance, not from the zone.
- **Hold / reaction:** real is approximately equal to its random twin in every timeframe x type cell. No cell has |z| > 3.2 in both periods for reaction.
- **One consistent effect: liquidity levels.**
  - Real previous-day highs/lows are LESS often swept-and-reversed than random levels: held 74.4% vs 76.3% (z -9.7) in 2007-16, 75.6% vs 76.9% (z -6.4) in 2017-25.
  - Weekly previous-period levels (z -4.1 / -2.7) and H1/H4 equal highs/lows (z -5.0 / -2.1, -3.2 / -2.9) show the same sign.
  - Taking out a real liquidity level leads to slightly MORE continuation than an arbitrary level. This is the opposite of the "liquidity grab reverses" teaching. The size is 1-2 points.
- **Confluence:** H1/H4 triggers inside a freshly touched same-side D/W/M zone have WORSE reaction than non-confluent ones.
  - H1: +0.01 vs +0.21 ATR.
  - H4: -0.23 vs +0.10.
  - Random twins show the opposite.
  - Hold rates are equal. Significance was not computed (reported descriptively).
- **Verdict:** "the algo can recognise the zones": Supported. "The zones react differently from random price locations": Contradicted, except the small continuation effect at liquidity levels. Confidence 85.

## Pre-registered higher-timeframe zones test (2026-11-08): all 4 hypotheses FAIL; the liquidity-continuation effect replicates
Rules: `PREREGISTERED_htf.md`. Output: `htf.out`. Data: `htf_zones.pkl`. Hashes: `htf.sha256`.
Instruments: 31 (19 FX, gold, 11 crypto). 20 twins per zone. Cluster-robust t (instrument x month).

| Hypothesis | n | Held real vs twin | d | t | Halves | Verdict |
|---|---|---|---|---|---|---|
| P: monthly S/R | 288 | 0.375 vs 0.370 | +0.005 | +0.23 | -0.033 / +0.028 | FAIL (the census hint vanished) |
| S1: weekly S/R | 1,437 | 0.255 vs 0.272 | -0.017 | -1.65 | | FAIL |
| S2: monthly OB | 364 | 0.646 vs 0.636 | +0.010 | +0.52 | | FAIL |
| S3: weekly OB | 1,739 | 0.532 vs 0.531 | +0.001 | +0.14 | | FAIL |

**Reported (not judged), but robust: liquidity levels are broken MORE often than random levels at every higher timeframe.**
- Both halves and all three asset classes have the same sign.
- Gold and crypto are new data relative to the census.

| Cell | n | d (real - twin) | Cluster t |
|---|---|---|---|
| Previous-day high/low | 239,054 | -0.022 | -24.0 |
| Previous-week high/low | 43,148 | -0.029 | -13.2 |
| Previous-month high/low | 9,526 | -0.034 | -7.2 |
| Previous-year high/low | 558 | -0.065 | -3.4 |
| Daily equal highs/lows | 3,270 | -0.049 | -6.2 |
| Weekly equal highs/lows | 536 | -0.063 | -3.1 |

- By class, for previous-week levels: FX -0.019, gold -0.066, crypto -0.064.
- **Meaning:** when price takes out a prior period's high or low, it reverses back (a close back inside within 3 H1 bars) less often than at an equally distant arbitrary level. The ICT "liquidity grab and reverse" is CONTRADICTED. Continuation is SUPPORTED as a descriptive fact. Confidence 85.
- **Not yet shown:** that it pays after costs. Breakout signals in the earlier edge map did not.

## Stacked higher-timeframe zones (2026-11-08): stacking makes zones hold WORSE, not better
Script: `htf_stack.py` (rules in its docstring; it reuses the frozen `htf.py` zone code; hashes in `htf_stack.sha256`). Output: `htf_stack.out`.
- D / W / M zones (FVG / SR / SD / OB), 31 instruments. Compared with 20 random twins per zone.
- Pre-stated test: d(stack 3+) - d(stack 1) > 0.

| Grouping | Single zone, d | 3+ stacked, d | Difference | t | Halves |
|---|---|---|---|---|---|
| Zones stacked at the touch price | +0.006 (t +2.3) | -0.007 (t -2.2) | -0.014 | -3.11 | -0.027 / -0.004 |
| Distinct timeframes in the stack | +0.008 (t +3.7) | -0.014 (t -1.5) | -0.022 | -2.37 | -0.038 / -0.013 |

- **Claim "overlapping zones reinforce each other":** Contradicted. The effect runs in the opposite direction in both halves. Confidence 80.
  - This is consistent with the phase-1 confluence result and with the liquidity-continuation effect: price areas where many zones cluster get run through more often.
- Single zones hold slightly better than random: +0.6 to +0.8 points. Tiny.
- A trailing by-asset-class printout crashed (a `.stack` attribute name clash) after the tests had printed. That breakdown is not reported.

## Pre-registered prior-period break -> continuation trade test (2026-11-08): FX FAIL on all 4 cells
Rules: `PREREGISTERED_continuation.md`. Output: `continuation.out`. Hashes: `continuation.sha256`.
Costs: spread + commission + swap (PRIOR swap).

| Cell | FX R/trade 07-16 / 17-25 | t (17-25) | FX twin | Gold (reported) | Crypto (reported) |
|---|---|---|---|---|---|
| Prev-day break, time exit | -0.044 / -0.067 | -7.2 | -0.052 | +0.034 (t 1.1) | -0.035 |
| Prev-day break, 2R | -0.045 / -0.065 | -7.5 | -0.057 | +0.006 | -0.044 |
| Prev-week break, time exit | -0.059 / -0.104 | -5.7 | -0.092 | +0.106 (t 1.4) | **+0.088 (t 2.5; twin +0.049)** |
| Prev-week break, 2R | -0.056 / -0.092 | -5.3 | -0.061 | +0.065 | +0.034 |

- **FX:** the continuation effect does not pay. Real is no better than random direction after costs. Confidence 85.
- **Gold and crypto weekly breaks:** positive. Crypto weekly time exit has t 2.5 and beats its twin.
  - This is consistent with crypto trend (+3.7 %/yr in `trend.out`).
  - It is reported only, on data already used in `htf.py`. It is NOT confirmed.
  - Unseen data that could confirm it: gold 2026 (`data/h1f_XAUUSD.npz`, never used) and crypto after 2026-11-07 (forward).
- **2026 FX holdout:** not used (no survivors). It stays sealed.

## Pre-registered intraday confluence (weekly / daily breaks as bias, 15-minute entries, same-day exit) (2026-11-08): all 4 cells FAIL
Rules: `PREREGISTERED_intraday.md`. Output: `intraday.out`. Hashes: `intraday.sha256`.
Gold M15 was rebuilt from the raw Dukascopy bi5 files, because `~/duka/npz/duka_XAUUSD.npz` is corrupt. The raw files decoded cleanly.

| Cell | Gold + crypto R/trade (disc / val) | t | Random direction | Pseudo-level | Crypto alone (0.05% fee) |
|---|---|---|---|---|---|
| C1 weekly bias + retest of the broken weekly level | -0.008 / -0.014 | -0.80 | -0.066 | -0.044 | -0.004 (random -0.059) |
| C2 weekly bias + previous-day break | -0.034 / +0.001 | -2.26 | -0.041 | -0.030 | -0.021 |
| C3 daily bias + retest of the previous-day level | -0.071 / -0.021 | -7.73 | -0.048 | -0.068 | -0.051 |
| C4 previous-day break, no filter | -0.052 / -0.001 | -5.27 | -0.043 | -0.040 | -0.029 |

- FX (5 pairs, reported): -0.15 to -0.17 R/trade in every cell.
- The weekly-bias retest (C1) carries some direction: it beats random direction by about +0.06 R and pseudo-levels by about +0.04 R. That is only enough to reach about break-even before a realistic fee. At 0.10% crypto fees it is -0.055.
- The weekly filter (C2 vs C4) adds about +0.02 R. Not enough.
- **Claim "higher-timeframe breaks as confluence make intraday trades profitable":** Contradicted at these costs. Confidence 80.
- **Holdout:** crypto 2026 was not used (no survivors).
