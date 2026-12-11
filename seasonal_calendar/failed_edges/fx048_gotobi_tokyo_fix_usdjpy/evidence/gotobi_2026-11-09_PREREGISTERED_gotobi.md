# PRE-REGISTRATION: gotobi-day Tokyo-fix USD buying in USDJPY (2026-11-09)

Frozen before any window return was split by event label. Hashes: `prereg.sha256`.
Real test: **NOT RUN.** A power check (section 7) runs first and gates it, as in `../month_end_2026-11-09/`.
This is mechanism test **2 of at most 3** (month-end was shelved as untestable, which doesn't count against the kill rule).

## 1. Hypothesis (PRIOR, from public market commentary, not from any file here)
- Japanese importers buy USD against JPY through the 09:55 JST Tokyo fix, and more of it on "gotobi" days
  (dates ending in 5 or 0, plus month-end), which are common settlement dates.
- Counterparty: corporates paying invoices on fixed dates, who don't care about price.
- Prediction: on gotobi days, USDJPY rises more from 08:00 to 10:00 JST than on other Japanese business days.

## 2. Data (hashes in `prereg.sha256`)
- `../holdout_mp/h1_USDJPY.npz`: Dukascopy H1 mid bars with an observed `duka_spread`, 2007-2025. Server time is
  New York + 7 h (`mp_eval.py` line 63), converted to UTC.
- Secondary hedge legs: `../holdout_mp/h1_{EURJPY,GBPJPY,AUDJPY}.npz`.
- Japanese holiday calendar: Python `holidays` 0.108, `holidays.JP` (rule-based, not checked against an
  official source). Bank closures on Dec 31, Jan 2 and Jan 3 are added as a **prior** (convention, not in the
  package). Perturbation P1 drops them.

## 3. Calendar and alignment (explicit)
- **JP business day:** a Mon-Fri date that's not in `holidays.JP` and not Dec 31 / Jan 2 / Jan 3.
- **Gotobi day:** for each nominal date (the 5th, 10th, 15th, 20th, 25th, and the last calendar day of the month),
  take that date if it's a JP business day, otherwise the nearest earlier JP business day. Duplicates are merged.
- **Control days:** all other JP business days.
- **Window for JP date D:** enter at the open of the H1 bar starting 23:00 UTC on D−1 (08:00 JST), exit at the
  open of the bar starting 01:00 UTC on D (10:00 JST, 5 minutes after the fix). JST has no DST.
  A day is used only if both bars exist.
- Sample: D from 2007-01-04 to 2025-12-31. Halves: 2007-2016 and 2017-2025.

## 4. Trade and costs
- Long USDJPY on gotobi days only. Gross r = (exit/entry − 1) × 1e4 bp.
- Cost (data mode only): half the observed `duka_spread` at entry plus half at exit, as bp of the entry price.
  No commission, slippage or swap priors (the trade is intraday, though it crosses the rollover hour).

## 5. Primary test (all three must hold)
Let d = mean gross r on gotobi days − mean gross r on control days.
1. **c1:** OLS of r on [1, gotobi dummy] with a Newey-West (lag 5) t on the dummy > **2.128** (one-sided α 0.05/3).
2. **c2:** d is above the 95th percentile of 2,000 random relabellings (the same number of "gotobi" days
   drawn from all usable days; seed 20261109).
3. **c3 (tradable):** mean **net** r on gotobi days (gross − cost) > 0 in both 2007-2016 and 2017-2025.

Reported, not judged: d by half and by year; d for each nominal day (5/10/15/20/25/end); control-day mean.

## 6. Secondary (report only)
- S1: hedged residual. r_hedged = r_USDJPY − β·[r_EURJPY, r_GBPJPY, r_AUDJPY], with β fit by OLS on **all**
  2007-2016 days (no event labels), and the cost including the hedge legs weighted by |β|. The same d, t and
  c3 are reported. A hedge with pairs that share a leg also removes part of any flow effect (arbitrage), so a
  smaller S1 d doesn't contradict the primary.
- P1: the primary statistics without the Dec 31 / Jan 2-3 prior.
- The 8-pair hedge from `feasibility.out` is excluded: it rebuilds USDJPY from the cross rates and removes any signal.

## 7. Power check (gate) — `power.py` → `power.out`
- **Never uses the real gotobi labels to split returns.** It works only on real **control** days. In each
  simulation it draws pseudo-event labels at random among the control days, in the real gotobi share, then plants
  a gross difference G on the pseudo-event days and applies the full pass rule. c2 uses the normal approximation
  of the relabelling null, sd(r)·√(1/n1 + 1/n0), to save time; the real test uses explicit permutations.
- Levels: G = 0 (calibration: nothing planted), and G = 1, 1.5, 2, 3, 4 × the median cost. A planted G = 2× cost
  means a net edge over control of about 1× cost.
- 1,000 simulations per level, seed 20261109.
- **Gate (frozen):** the real test runs only if power at **G = 2× median cost ≥ 50%** and the false-pass rate at
  **G = 0 is ≤ 3%**. Otherwise it's shelved as untestable, and the real labels stay unread.
- Lesson from the month-end prereg: calibration is at G = 0 (nothing planted), not at net 0.

## 8. Disclosures
- 2007-2025 USDJPY H1 was used in earlier tests (`../RUNS.md`): sweeps, ICT, HTF, and the 16-pair holdout.
  None split by day of month or tested the Tokyo fix. `../gotobi_2026-11-09/feasibility.out` (RUNS #59) computed
  unconditional noise and cost for this window on all weekdays, with no event labels.
- The window, the gotobi definition and the holiday-shift rule are priors fixed here. No variants will be run
  on 2007-2025 after the real test.
- No 2026 USDJPY data is on disk (`../data/h1f_*` has no JPY pair), so there's no fresh holdout.
  2007-2025 is the only test.
