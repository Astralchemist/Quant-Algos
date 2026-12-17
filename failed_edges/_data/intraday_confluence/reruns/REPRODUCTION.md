# Intraday confluence reproduction

Tolerance 0.002 R/trade (JUDGED uses no h1f input, so it should match exactly; FX commission source changed h1f -> h1).

| cell | JUDGED ledger disc / val (intraday.out) | rerun disc / val | n disc/val | FX ledger all | FX rerun |
|---|---|---|---|---|---|
| C1 W-bias+PWH retest | -0.008 / -0.014 | -0.008 / -0.014 | 7006/2710 | -0.162 | -0.162 |
| C2 W-bias+PDH break | -0.034 / +0.001 | -0.034 / +0.001 | 7856/2944 | -0.151 | -0.151 |
| C3 D-bias+PDH retest | -0.071 / -0.021 | -0.071 / -0.021 | 17147/6575 | -0.158 | -0.158 |
| C4 PDH break (no HTF) | -0.052 / -0.001 | -0.052 / -0.001 | 19384/7231 | -0.171 | -0.171 |
