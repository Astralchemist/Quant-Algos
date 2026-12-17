# Finding 2 — Where the edge actually lives

Two splits dominate everything else, and both are wide enough to likely survive
the error bars. All figures at the 120s horizon. **Breakeven 0.50¢.**

## By taker side — the biggest split in the data
| side | n | markout | 95% CI | verdict |
|---|---|---|---|---|
| NO | 688 | **0.735¢** | [0.590, 0.880] | far past breakeven — pure loss |
| YES | 957 | **−0.041¢** | [−0.147, 0.064] | you get paid twice |

A 0.78¢ spread between the two sides of the same book. Making against YES-takers is
free money; making against NO-takers destroys the strategy on its own.

## By mid-price — quote the wings, never the centre
| bucket | n | markout | 95% CI | verdict |
|---|---|---|---|---|
| centre 0.35–0.65 | 494 | **0.871¢** | [0.631, 1.112] | ~2× breakeven, toxic |
| low 0.10–0.35 | 223 | **−0.285¢** | [−0.489, −0.081] | profitable |
| extreme <0.10 | 927 | 0.107¢ | [0.040, 0.173] | safe |

## By trade size — the counterintuitive one
| bucket | n | markout | 95% CI |
|---|---|---|---|
| 1–4 | 548 | 0.413¢ | [0.247, 0.579] |
| 100+ | 60 | 0.333¢ | [0.155, 0.512] |
| 5–19 | 568 | 0.235¢ | [0.085, 0.386] |
| 20–99 | 469 | 0.183¢ | [0.028, 0.339] |

**Size is not a toxicity signal here.** Small prints (1–4) are slightly *more*
informed than large ones (100+) — backwards from equities intuition. Do not import
a size-based toxicity filter from other markets without re-testing it. Note n=60 on
the 100+ bucket; this is the weakest of the segmentations.

## By city
| city | n | markout | 95% CI |
|---|---|---|---|
| KXHIGHTATL | 106 | 0.519¢ | [0.246, 0.791] |
| KXHIGHLAX | 758 | 0.409¢ | [0.271, 0.547] |
| KXHIGHTDAL | 56 | 0.196¢ | [−0.239, 0.632] |
| KXHIGHMIA | 724 | 0.125¢ | [−0.003, 0.253] |

MIA and LAX carry the volume. TDAL's interval is too wide to act on.

## Implied strategy
Quote **YES-side, wings only (<0.35), MIA/TDAL preferred, flatten inside 120s.**
Every one of those conditions is doing real work — dropping any single one moves
the expected markout back toward or past breakeven.
