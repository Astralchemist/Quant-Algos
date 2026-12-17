# Finding 3 — The hypothesis that died

## No detectable orderflow leak
The premise that started the study: resting-order and fill-delay patterns would
reveal pre-positioning that could be front-run. **It did not replicate.**

Depth withdrawal before a quote move:

| condition | withdrawal | n | CI |
|---|---|---|---|
| before move | +6.4% | 345 | ±6.6 |
| no move | +5.0% | 11,698 | ±1.4 |

A 1.4-point difference against a ±6.6 interval. That is nothing. There is no
detectable pre-move withdrawal to trade against.

## The coupling that looks like a signal but isn't
| condition | intervals | had a trade |
|---|---|---|
| quote moved | 351 | 51.9% |
| quote unchanged | 11,724 | 2.6% |

A 19.9× lift — and entirely mechanical. Trades move quotes. This is causation in
the wrong direction for prediction: by the time the trade prints, the move is the
same event, not a forecast of one. **Do not mistake this for alpha.**

## What this means
The study's value came from the thing it was not looking for. The orderflow-leak
hypothesis was a dead end; the markout segmentation (YES/NO asymmetry, mid-price
buckets) was the real result and was discovered incidentally while instrumenting
for the leak.
