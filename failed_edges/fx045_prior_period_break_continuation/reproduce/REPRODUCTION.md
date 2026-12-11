# Continuation reproduction

Tolerance 0.005 R/trade. FX/gold costs differ by design (sealed h1f broker spread replaced by the source's Dukascopy fallback); crypto cut at 2026-11-07.

| cell | class | ledger R/trade (continuation.out) | rerun net | rerun gross | n |
|---|---|---|---|---|---|
| D time | FX | 07-16 -0.044 / 17-25 -0.067 | -0.058 / -0.085 | -0.003 / -0.012 | 28791/27316 |
| D time | GOLD | all +0.034 | +0.031 | +0.045 | 1711 |
| D time | CRYPTO | all -0.035 | -0.035 | +0.023 | 17958 |
| D 2R | FX | 07-16 -0.045 / 17-25 -0.065 | -0.059 / -0.083 | -0.005 / -0.011 | 29371/27799 |
| D 2R | GOLD | all +0.006 | +0.003 | +0.017 | 1856 |
| D 2R | CRYPTO | all -0.044 | -0.044 | +0.014 | 18464 |
| W time | FX | 07-16 -0.059 / 17-25 -0.104 | -0.067 / -0.112 | -0.009 / -0.035 | 6290/5995 |
| W time | GOLD | all +0.106 | +0.104 | +0.111 | 386 |
| W time | CRYPTO | all +0.088 | +0.088 | +0.110 | 3124 |
| W 2R | FX | 07-16 -0.056 / 17-25 -0.092 | -0.063 / -0.101 | -0.008 / -0.027 | 6412/6116 |
| W 2R | GOLD | all +0.065 | +0.063 | +0.070 | 460 |
| W 2R | CRYPTO | all +0.034 | +0.033 | +0.055 | 3165 |
