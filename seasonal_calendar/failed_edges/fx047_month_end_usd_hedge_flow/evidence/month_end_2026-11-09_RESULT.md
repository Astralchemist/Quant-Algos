# Month-end USD hedge flow: power check result (2026-11-09)

**GATE FAIL: shelved as untestable with this data.** The real test was NOT run, and the real pairing
(signal at shift 0 against returns) was never computed. Under the prereg (section 7), this doesn't count as one
of the three mechanism-test failures.

Files: `PREREGISTERED_month_end.md`, `me_lib.py`, `power.py` → `power.out`; post-hoc `diag_posthoc.py` →
`diag_posthoc.out`. Hashes: `prereg.sha256` (check with `sha256sum -c prereg.sha256`).
Reproduce: `python3 power.py > power.out; python3 diag_posthoc.py > diag_posthoc.out` (~20 s each).

## Numbers (from `power.out` unless noted)
- 228 monthly events 2007-01-31 .. 2025-12-31, 225 with all 6 pairs (AUDUSD missing 3).
- Entry bar maps to server hour 12 on 208 days and 13 on 20 days: the US/UK DST mismatch weeks, handled.
- USD basket 10:00→16:00 London: sd **36.01 bp** per event. Median round-trip cost **0.944 bp**.
- Analytic MDE (80% power, t bar 2.128): **7.08 bp net = 7.5× median cost**.
- Simulated pass rate at a planted net edge of 1× cost: **0.141** (gate needs ≥ 0.50); at 3× cost: 0.315.
- Pass rate at planted net 0: **0.080** (gate needs ≤ 0.03).
- Data check: Yahoo `idx_SPX.csv` vs FRED `SP500.csv`, 2,513 common days, daily-return correlation 0.999995,
  2 days with a relative difference > 1e-4 (max 1.19e-3 on 2021-08-11).

## Post-hoc (`diag_posthoc.out`; not in the prereg; doesn't change the verdict)
1. **Prereg design flaw:** the "E = 0" calibration level was defined as net 0, which plants gross = +cost. That
   is a real effect against the shift null, so it shouldn't have served as the false-positive calibration. With
   nothing planted (gross 0), the full-rule pass rate is **0.035**, close to the 0.03 limit.
2. **Bootstrap artifact:** c2 (the shift-null criterion) passes 0.110 at gross 0 instead of ~0.05. Duplicated
   bootstrap events keep their own pairing at shift 0 but get new signals under the null rotations. The real
   test has no duplicates, so this inflates the simulated false-pass rate, not the real test's.
3. **Drift × imbalance:** the signal is positive in 67.5% of months, and the USD window return averages
   −1.82 bp. With no hedge effect at all, the rule would still earn about **+0.64 bp** gross. The t-test (c1)
   doesn't remove that; the shift null (c2) does. Any rerun must keep c2.
4. **Shorter windows ending at the fix** (unpaired noise only): 15:00→16:00 has sd 19.66 bp, MDE 3.87 bp =
   4.1× median cost. Still underpowered for any edge near the cost. Cost here uses the 10:00/16:00 median,
   which is an approximation for other hours.

## Reading
The 6-hour window noise is about 38× the cost. With 228 independent events, an effect has to be about 7 bp net
per month-end to be found reliably. The two gate failures don't depend on each other: the power failure stands
on its own, and the post-hoc points only explain the calibration number.

## Claims
| Claim | Class | Evidence | Materiality | Conf. | Would reverse it |
|---|---|---|---|---|---|
| This test can't detect an edge near retail cost | Supported | `power.out` B, C, E | decision | 90 | Order-of-magnitude more events (e.g. daily fix flows) or a much lower-noise window |
| The month-end hedge effect is absent | Unsupported (not tested) | — | — | — | Running the real test (not allowed by the gate) |
| Narrowing to 15:00-16:00 rescues power | Contradicted for edges ≤ 4× cost | `diag_posthoc.out` §3 | decision | 75 | Cost much lower in that hour than assumed |
| E=0 calibration in the prereg was well specified | Contradicted | `diag_posthoc.out` §1 | neither (power fails anyway) | 85 | — |

Comparisons: 0 real tests run. 7 planted-edge levels + 1 post-hoc calibration + 4 noise windows, all on data
where the real pairing was destroyed.
