# Gotobi Tokyo-fix USDJPY: power check result (2026-11-09)

**GATE FAIL: shelved as untestable with this data.** The real test was NOT run, and real gotobi-day returns
were never read into any statistic. Under the prereg this does not count against the 3-test kill rule.

Files: `PREREGISTERED_gotobi.md`, `gt_lib.py`, `power.py` → `power.out`; hashes in `prereg.sha256`.
Reproduce: `python3 power.py > power.out` (~4 s). Needs `holidays` 0.108 in the user site-packages.

## Numbers (`power.out`)
- 4,648 usable JP business days 2007-01-04 .. 2025-12-30. Gotobi 1,362 (29.3%, 71-72 per year), control 3,286.
- Control-day window 08:00→10:00 JST: sd **17.06 bp**. Median round-trip cost **0.579 bp**.
- Analytic MDE80: **1.94 bp = 3.36× cost** (month-end was 7.5×).
- Planted gross difference → pass rate: 1× cost 0.063, 2× **0.310** (gate needs 0.50), 3× 0.683, 4× 0.921.
- Calibration with nothing planted: **0.006** (gate needs ≤ 0.03). OK. The month-end calibration flaw is fixed.

## Design issue found (prereg flaw, not acted on)
- Gotobi days by weekday: Mon 176, Tue 194, Wed 199, Thu 207, **Fri 586**. Weekend dates shift to Friday, so
  the event set is heavy on Fridays while the control set isn't. The primary test (c1/c2) would mix in any
  Friday-vs-other-day effect in this window. A redesign would need weekday-matched controls.

## Reading
An edge is reliably detectable only at about 1.2 bp net above control-day drift (3× cost gross). The gate,
set before the run, asked for detection at 1× cost net. A 2-hour H1 window is still too noisy.
What could change that: M1 USDJPY for a narrow window right before 00:55 UTC (not on disk; the Dukascopy
pull in `~/market-data` is throttled). Rough scaling, prior, not measured: sd ∝ √time, so 25 min ≈ 0.46×
the noise. That makes it roughly 1.5× cost, which is still borderline.

## Claims
| Claim | Class | Evidence | Materiality | Conf. | Would reverse it |
|---|---|---|---|---|---|
| H1 data can't detect a gotobi edge near 1× cost | Supported | `power.out` C, D | decision | 85 | Lower-noise window (M1) with measured sd ≲ 9 bp |
| A gotobi effect is absent | Unsupported (not tested) | — | — | — | the real test |
| The prereg's control was clean | Contradicted (weekday imbalance) | `power.out` A | magnitude | 80 | — |

Comparisons: 0 real tests. 6 planted levels on control-day data only.
