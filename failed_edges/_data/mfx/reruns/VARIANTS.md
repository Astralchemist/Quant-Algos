# Variants: MyFxBook vendor systems

Each system's trades are the vendor's (source: existing). Variants are re-costings and re-normalisations of the same trades, all EXPLORATORY.

| id | what changed | source |
|---|---|---|
| acct_c0 | R = account P&L / median losing trade (as traded, incl. lot scaling) | existing (vendor trades) |
| acct_c{0.5,1,1.5,2,3} | extra cost k pips per trade (system's median $/pip by symbol) | new |
| lot_c0 | R = P&L per lot / median losing P&L per lot (removes martingale/compounding lot scaling) | new |
| lot_c{0.5,1,1.5,2,3} | per-lot R with extra cost k pips | new |

12 variants per system. DSR trials per system = 64 public systems screened (11 in `candidates.csv` + 53 in `pull2/screen.csv`) + 12 = 76.
Not done: entry/exit/session/vol-sizing variants need the vendor's rule, which is unknown (reconstructions `systems/*/algo.py` were not run: they need IC M1 bars + the `common.py` simulator; skipped for time).
