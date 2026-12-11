## Strategy notes
- **This is the one place where the two engines disagree on the sign.**
  - Our sim gives the candidate config (`small_account.py:23`) +0.050 R/trade at observed spread, which agrees with the source's "+0.047R" (`AGENT_NOTES_CLAUDE.md:37`).
  - LEAN's default fill gives -0.055 R/trade.
  - About 60% of fade trades end at the stop (1.5 ATR), and hour bars often close past it. The 2.5 ATR stop variants lose less to the fill model.
  - With stop-at-price fills LEAN agrees with our sim (see the diagnostic table). The edge exists only if stops fill at the stop price on the H1 path.
- **Execution question this raises.** A real stop is filled near the level unless price gaps. On H1 bars the true intrabar path is unknown, so LEAN's close-fill is the pessimistic bound and ours is the optimistic one. The fade's reported edge lies between them. That is why the M5 replay (`REPORT.md`) is the arbiter, not either H1 engine.
- **Gold excluded.** XAUUSD is dropped: its `data/h1_XAUUSD.npz` runs into 2026, and the task restricts data to the FX files.
