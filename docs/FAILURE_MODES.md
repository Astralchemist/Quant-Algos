# Failure modes

Every edge in this repo gets one primary code and up to two secondary codes.

| Code | Name | Meaning | Typical evidence |
|---|---|---|---|
| COST | Below cost | A gross edge exists, but it is smaller than the all-in cost (spread, commission, swap, slippage) | gross > 0, net < 0; breakeven cost below the venue cost |
| NOSIG | No signal | The rule does no better than random direction, random dates or random levels, even before costs | real ≈ random-direction twin or scrambled-dates null |
| SELECT | Selection | It looked good on the data it was picked from, then failed fresh or pre-registered data | discovery pass, holdout fail; many configs tried |
| DECAY | Decay or regime | It worked in one period and faded or reversed in a later one | positive in one half, ~0 or negative in the other |
| POWER | Not testable | The data cannot detect an effect of plausible size, so nothing is claimed | planted-edge power below the bar; MDE above cost |
| BUG | Bug | The apparent edge came from a simulator or data bug and vanished once it was fixed | before/after the fix |
| STRUCT | Structure | It fails because of market mechanics: adverse selection, the fill model, liquidation, rollover spreads, fee tier | markouts, fill audits, liquidation paths |
| REVERSED | Reversed | The data shows the opposite of the claimed effect | sign opposite to the claim, with t |

A verdict of "dead" means it failed under the stated test. "Untested" or "pending" entries are kept separate.
