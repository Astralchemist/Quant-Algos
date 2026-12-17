# Open questions a rerun would need to settle

## Blocking — the study cannot conclude without these
1. **Does the 300s markout sit above or below 0.50¢?** Current CI [0.373, 0.689]
   straddles breakeven. Needs ~14,287 observations (10× current). This single number
   decides whether the strategy has a workable inventory policy or not.
2. **Does the YES/NO asymmetry hold?** A 0.78¢ spread is large enough to be the whole
   strategy. If it's a 3-hour artifact, nothing else matters.
3. **Is the hourly decline (0.564 → 0.253 → −0.149) real or small-sample noise?**
   The 17:00 bucket had n=185.

## Secondary
4. Does the inverted size/toxicity relationship (small prints more informed than
   100+ lots) survive a full day? n=60 on the large bucket is far too thin.
5. Can 10% maker share actually be held across 94 strikes, or does quoting that
   widely change the fill mix and the markout with it?
6. What is the realized flatten latency in practice? Every positive result assumes
   sub-120s, and that was never measured — only assumed.

## Not worth revisiting
- Cross-venue arb (costs exceed any realistic divergence)
- Taker routes of any kind
- Complete-set minting (fill probability 0–5.6%)
- The continuous-loop idea (refuted analytically)
- Orderflow-leak detection (no signal at n≈12,000 intervals)
