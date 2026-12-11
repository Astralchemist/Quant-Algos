# Mega sweep (2026-11-08): conclusions

**Result: 0 survivors out of ~163k real configs, each run alongside a random-direction twin.
Do not re-run parameter searches in this family. Change the kind of edge, not the parameters.**

## Setup
- 19 FX pairs at H1, 2007-2025 (z-score, trend, grid). The night fade uses M1 bid/ask on 5 CAD/AUD pairs.
- Worst-case costs as the baseline: 2x spread (or the raw Dukascopy spread), 2x commission, 0.5 pip slippage per side,
  2x swap with credits removed.
- Frozen rules: rank on 2007-16 only, grade on 2017-25. Each config must also be profitable in
  GFC (2008-09 to 2009-03), SNB/CNY (2015), COVID (2020-02 to 06) and the 2022 rate hikes, with steady yearly returns.
- Null: the same grid with random trade direction (seed 777), to show how good luck alone looks.

## Results
| Sweep | Script | Configs | Survivors | Notes |
|---|---|---:|---:|---|
| 1. z-score fade/follow, BE, TP, regime gates | `sweep.py`, `score.py` | 61,236 | 0 | The null did as well as the real signals or better; >25 trades/yr = 0% positive |
| 2. Same, plus partial TP and trailing stop | `sweep2.py`, `score_any.py` | 93,312 | 0 | BE, trail and partial TP make no difference; ~-0.11 R/trade = cost |
| 3. Night range fade (M1) | `families.py fade` | 7,200 | 0 | No config is positive in any period; ~-100 R/yr |
| 4. Grid basket | `families.py grid` | 1,458 | 0 | Wins 65-90% of trades but loses -0.02 to -0.09 R/trade |
| Mega-combo of the top picks + risk overlays | `score_any.py`, `mega_combo.py` | - | - | 2017-25: -0.9 to +0.2 R/yr; the overlays cut drawdown ~60% but don't turn it profitable |
| Edge map (raw move vs cost) | `edge_map.py` | 306 cells | 0 | Best raw edge is ~0.5-0.7x worst-case cost |

## Why it fails
- Every config that trades often loses about the cost of each trade (~0.10 R), in both directions and in the null alike.
  The signal is about zero. Costs decide the result.
- Flipping direction doesn't help, because the costs flip with it.
- The configs that look profitable trade fewer than 10 times a year: what's left after 61k tries, indistinguishable from luck.
- Breakeven, take-profit, trailing stops and overlays change the shape of the losses, not the sign.

## Grid sim bug (fixed 2026-11-08)
`families.py` grid_sim summed the max loss over ALL legs, including legs beyond the hard stop. Those legs can never fill,
so they added negative loss. That made 1R <= 0, so losses showed as gains (R^2 0.99, positive in every crisis, beaten by the null)
and some configs blew up to 1e12. Fix: only count legs with `q*step < stop`.
The buggy outputs are kept as `*_BUGGY.*`: 54 false survivors before the fix, 0 after.

## Caveat
The worst-case costs are ~4 pips round trip on pairs that use the raw Dukascopy spread, harsher than a good ECN.
But the pre-registered holdout at realistic costs (`../holdout_mp/mp_holdout.out`) also failed, and the real short-term
mean-reversion edge is ~0.5-1.5 pips against ~1.6-1.9 pips of cost (atlas, `../AGENT_NOTES_CLAUDE.md` section 5-6). Only
all-in execution cost below ~0.5 pip would change this.

## Next (see ../STRUCTURAL.md)
1. Kalshi maker holdout: pass/fail at 2026-11-13 04:22 UTC.
2. Crypto funding carry as a reserve sleeve.
3. If one more family: daily trend/carry across FX, metals, indices and crypto (`~/market-data`), with data held back
   before the search, a null twin, a multiple-testing bar of t > ~4.5, and pass rules frozen in advance.
