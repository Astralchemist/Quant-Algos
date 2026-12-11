## Strategy notes
- **No source output in R exists for these configs at today's cost line.** The scan that listed them (`results/scan_brkall.csv`) predates the swap fix, includes XAUUSD and 2026, and reports ATR units.
- **"Our sim" is therefore `scan.simulate` re-run here** (5 FX pairs, 2007-2025, observed spread + $7/lot, swap from file).
- **Trade sets match 100%**, and the gap is again the stop fill.
