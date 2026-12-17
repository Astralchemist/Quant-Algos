# MB-003 MyFxBook pull #2 screen: copy a long, real, verified vendor system

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="visual-dark.png">
  <img alt="MB-003 MyFxBook pull #2 screen: copy a long, real, verified vendor system: DEAD for the 24 rejected systems; 29 INCOMPLETE remain untested; failure mode SELECT (+ STRUCT, POWER)." src="visual.png" width="100%">
</picture>


| Field | Value |
|---|---|
| Status | DEAD for the 24 rejected systems; 29 INCOMPLETE remain untested |
| Failure mode | SELECT (+ STRUCT, POWER) |
| Market | Mixed: FX, gold, crypto, indices (vendor accounts) |
| Horizon | Mixed (seconds to multi-day, per vendor) |
| Tested | 2026-11-08 14:30 UTC (screen), re-run 14:55 and 15:05 with data-derived FX rates |
| Pre-registered | partly: rules fixed in `PULL_BRIEF.md` §2 before screening (no sha256) |
| Configs / comparisons | 53 automated systems; 20+ checks per system (hard rejects and soft flags) |
| Source repo | ~/myfxbook-algos |
| Sample data | MyFxBook public pages, daily chart points and trade histories · 53 systems · account lifetimes to 2026-11-06 · daily chart points, per-trade history for 7 (+6 private) · n/a · vendor records, no market data used |
| Latency design | n/a (screen of vendor records) · vendor holds vary · vendor order types unknown · daily-point drawdown understates intraday loss (`DATA_VALIDATION.md` D-13) |

## At a glance

No full metric battery for this edge (its test was a count, a cost calculation or a vendor record). The numbers are under **Result** below.

## The claim
Among public MyFxBook automated systems, some have a real, multi-year, verified edge that survives real costs. Those are worth rebuilding.

## What it is about
MyFxBook leaderboards are full of short, lucky or tiny accounts. The screen tries to find the honest few. Hard checks: real and verified, 3+ years, deposit >= $1k, DD <= 20 %, worst trade <= 3x average loss, average trade >= 10 pips (`PULL_BRIEF.md` §2). It is aimed at anyone choosing a vendor EA to copy.

## How it was tested
- `pull2_browser.js` collected pages, charts and histories in Chrome (`PULL2_RUN.md`).
- `screen_pull2.py` computed each check from our own trade parse where possible (docstring).
- Verdicts: PASS, PASS_WITH_FLAGS, INCOMPLETE (private or partial history) or REJECT (`PULL2_RUN.md`).
- FX conversion from local price data, not memory (`DATA_VALIDATION.md` D-8); no verdict changed.

## Result
- PASS 0, PASS_WITH_FLAGS 0, REJECT 24, INCOMPLETE 29 (23 history not pulled, 6 private) (`pull2/SCREEN_RESULT_2026-11-08.md`: Verdict counts).
- `pull2/screen.csv`: 53 rows, 29 INCOMPLETE, 24 REJECT (counted; matches `RUNS.md` row 16).
- Real and both badges: PASS 38, REJECT 15 (`DATA_VALIDATION.md` D-11).
- Full-history systems that fail: Vendor-F1-EURAUD, Vendor-T1, Vendor-G1-M30, Vendor-G3, Vendor-C1, Vendor-F3 (`pull2/screen.csv` verdict; entries MB-004 to MB-009).
- Vendor-C2 is INCOMPLETE: only 1,476 of 6,039 trades parsed, 1.54 years (`pull2/screen.csv`; `SCREEN_RESULT_2026-11-08.md`).
- Chart-only rejects include tiny deposits ($0, $69, $184, $200) and one family of four unverified look-alike accounts (`SCREEN_RESULT_2026-11-08.md`).
- Duplicate listing: easymomentum and momentum-portfolio have identical stats (`DATA_VALIDATION.md` D-10).

## Why it does not work
- Selection and survivorship: the leaderboard shows survivors. Under hard checks, none of 24 judged systems passes.
- Structure: the long, smooth records hide tail risk (worst trade 4.4x to 97x average loss) or grids (57-382 grid adds).
- Cost: some edges are under 10 pips per trade (Vendor-F1-EURAUD 0.37, Vendor-F3 4.18) and would not survive another broker's costs (inference).
- Power: 29 systems could not be judged; 6 histories are private and can never be checked.

## What would revive it
A system that passes every hard check on full history. Then a reconstruction tested on held-back Dukascopy data with a random-direction null (`PULL_BRIEF.md` §4). The 23 unpulled histories are the open lead.

## Data

Result files for this edge (trade lists, variant tables, daily returns, rerun outputs, 3D model data). Results only: raw market data is not in the repo.

- [`mfx`](../_data/mfx/): [reruns](../_data/mfx/reruns/)
- [`mfx_Vendor-G4`](../_data/mfx_Vendor-G4/): [metrics](../_data/mfx_Vendor-G4/metrics/), [models3d](../_data/mfx_Vendor-G4/models3d/)
- [`mfx_Vendor-C2`](../_data/mfx_Vendor-C2/): [metrics](../_data/mfx_Vendor-C2/metrics/), [models3d](../_data/mfx_Vendor-C2/models3d/)
- [`mfx_Vendor-G5`](../_data/mfx_Vendor-G5/): [metrics](../_data/mfx_Vendor-G5/metrics/), [models3d](../_data/mfx_Vendor-G5/models3d/)
- [`mfx_Vendor-G1`](../_data/mfx_Vendor-G1/): [metrics](../_data/mfx_Vendor-G1/metrics/), [models3d](../_data/mfx_Vendor-G1/models3d/)
- [`mfx_Vendor-F10`](../_data/mfx_Vendor-F10/): [metrics](../_data/mfx_Vendor-F10/metrics/), [models3d](../_data/mfx_Vendor-F10/models3d/)
- [`mfx_Vendor-G6`](../_data/mfx_Vendor-G6/): [metrics](../_data/mfx_Vendor-G6/metrics/), [models3d](../_data/mfx_Vendor-G6/models3d/)
- [`mfx_Vendor-F4`](../_data/mfx_Vendor-F4/): [metrics](../_data/mfx_Vendor-F4/metrics/), [models3d](../_data/mfx_Vendor-F4/models3d/)
- [`mfx_nopain`](../_data/mfx_nopain/): [metrics](../_data/mfx_nopain/metrics/), [models3d](../_data/mfx_nopain/models3d/)
- [`mfx_nostress`](../_data/mfx_nostress/): [metrics](../_data/mfx_nostress/metrics/), [models3d](../_data/mfx_nostress/models3d/)
- [`mfx_Vendor-F7`](../_data/mfx_Vendor-F7/): [metrics](../_data/mfx_Vendor-F7/metrics/), [models3d](../_data/mfx_Vendor-F7/models3d/)
- [`mfx_p2_Vendor-C2`](../_data/mfx_p2_Vendor-C2/): [metrics](../_data/mfx_p2_Vendor-C2/metrics/), [models3d](../_data/mfx_p2_Vendor-C2/models3d/)
- [`mfx_r-factor-jm`](../_data/mfx_r-factor-jm/): [metrics](../_data/mfx_r-factor-jm/metrics/), [models3d](../_data/mfx_r-factor-jm/models3d/)
- [`mfx_r-factor-mr`](../_data/mfx_r-factor-mr/): [metrics](../_data/mfx_r-factor-mr/metrics/), [models3d](../_data/mfx_r-factor-mr/models3d/)
- [`mfx_Vendor-F1-EURAUD`](../_data/mfx_Vendor-F1-EURAUD/): [metrics](../_data/mfx_Vendor-F1-EURAUD/metrics/), [models3d](../_data/mfx_Vendor-F1-EURAUD/models3d/)
- [`mfx_Vendor-G2`](../_data/mfx_Vendor-G2/): [metrics](../_data/mfx_Vendor-G2/metrics/), [models3d](../_data/mfx_Vendor-G2/models3d/)

## Evidence
- ~/myfxbook-algos/PULL_BRIEF.md, PULL2_RUN.md, screen_pull2.py, pull2_browser.js, pull2_unpack.py, pull2/screen.csv, pull2/screen_priorFX.csv, pull2/screen_dataFX.out, pull2/SCREEN_RESULT_2026-11-08.md, DATA_VALIDATION.md, RUNS.md
- copies: evidence/MB-003/SCREEN_RESULT_2026-11-08.md, evidence/MB-003/screen.csv, evidence/MB-003/PULL_BRIEF.md


The screen's per-system table is withheld: it names about 50 third-party vendor systems.
