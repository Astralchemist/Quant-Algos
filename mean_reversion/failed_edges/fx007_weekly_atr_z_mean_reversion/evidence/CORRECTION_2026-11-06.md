# Correction, 2026-11-06: three simulator bugs, true numbers

Originals backed up in `backup_2026-11-06/`. Everything below is EXPLORATORY
(seen data). Re-run: `code/true_r_report.py`, `code/final_eval.py 3`,
`ONLY=mrz code/small_account.py`.

## Bugs
1. **Units.** `scan.simulate_z` / `scan.simulate` return P&L in ATR units. The
   weekly MR stop is 3.5 ATR, so 1 R (the amount risked) = 3.5 ATR units.
   REPORT.md, SMALL_ACCOUNT.md, MONTHLY_EA.md and the small-account Monte Carlo
   treated ATR units as R, overstating returns ~3.5x. ENVIRONMENT.md's CAGR
   column and exit_study.py were already in correct units, but its "Mean R"
   column is ATR units.
2. **Swap sign.** IC swaps are stored in MT5 sign (positive = credit) but were
   subtracted as a cost. GBPCAD/AUDCAD/USDCAD shorts were paid ~0.8-1.3 pips a
   night instead of paying it. Fixed: swap is now added.
3. **Fade family had no swap.** `scan.simulate` computed swap and never used it.
   Fixed. (The 59k scan gates were run before this fix; the fade survivors'
   numbers are not re-scored here.)

## Weekly MR, 3 pairs (GBPCAD/EURCAD/AUDCAD), 2011-2026, true stop-R, hourly MTM

| | Old claim | Corrected |
|---|---:|---:|
| Mean per trade | +0.315 "R" | **+0.067 R** |
| Avg win / avg loss | - | +0.89 R / -0.79 R (win 51%) |
| Per month | ~3.4 "R" | **+0.85 R** (sd 3.86 R) |
| Return at 0.2% risk | 8.0%/yr | **~2.0%/yr** |
| Return at 1% risk | - | ~10%/yr |
| Max drawdown (MTM) | 17.6% at "0.2%" | **31 R** = 6.2% at 0.2%, 31% at 1% |
| Worst single day (MTM) | - | 5.5 R (5.5% at 1% risk) |
| Days losing >= 3% at 1% risk | - | 40 in 16 years |
| Stress (2x cost, 0.5 slip, 2x swap costs) | +0.186 "R" | **+0.017 R, t 0.86 (not significant)** |
| Positive years | 16/19 | 12/16 (stress 10/16) |

final_eval.py (2006-2026, daily closed P&L, 0.2% risk): base +0.072 R/trade,
1.8%/yr; cost x2 +0.035 R; cost x3 0.000 R.

## Prop challenge (10% target, 10% max loss, 5% daily on MTM), starts weekly 2011-2026

| Risk/trade | 30 d pass / fail | 60 d pass / fail | 1 yr pass / fail |
|---:|---:|---:|---:|
| 0.5% | 0% / 0% | 0% / 0% | 33% / 2% (median 266 days) |
| 1% | 1% / 2% | 9% / 5% | 64% / 31% (median 140 days) |
| 2% | 20% / 30% | 36% / 45% | 44% / 56% |
| 3% | 31% / 55% | 36% / 63% | 36% / 64% |

Above 1% risk, fail exceeds pass. Raising risk cannot fix a 0.22 monthly
mean/sd ratio.

## Small-account Monte Carlo (weekly MR only, 5 years, corrected)

| Account | Profile | Old median final | Corrected median final | Corrected 95th DD |
|---|---|---:|---:|---:|
| Cent $100 | Balanced 0.2% | $132 | **$107** | 7% |
| Cent $1,000 | Balanced | $1,367 | **$1,079** | 8% |
| Standard $10,000 | Balanced | $13,090 | **$10,684** | 7% |
| Standard $10,000 | Growth 0.35% | $16,432 | **$11,254** | 13% |

## What this means
The edge is real on seen data but thin (+0.07 R/trade) and close to zero
under stress costs. It is ~1 R a month with a 31 R historical drawdown, so it
is too slow for one-month prop challenges and too drawdown-heavy for 10%
max-loss rules at 1% risk.
Multi-pair breadth test: `holdout_mp/` (pre-registered, run once).
