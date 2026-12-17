# MyFxBook pull #2: brief (2026-11-08)

Goal: find automated systems with real, multi-year, real-money track records whose edge survives at REAL costs,
then reconstruct and test them on the new Dukascopy data (`~/market-data`) as the held-back test.
Run this from a real Chrome session (Cloudflare blocks the server). Space requests ~2 s apart. Public pages only.

## 1. Collect (per system) → `pull2/<slug>/`
Same layout as pull #1, so `parse_myfxbook.py` works unchanged, plus the extra files marked NEW:

| File | Source |
|---|---|
| `general.json` | `/systemInfoGeneral.json?accountOid=<id>` |
| `stats.json` | stats/ratios tab (gain, abs gain, DD, PF, Sharpe, expectancy, etc.) |
| `hist/p*.html` | full trade history (`systemPageGetHistoryFirstPage.json`, then `/paging.html?pt=4&p=<n>&id=<id>`) |
| `page.html` (NEW) | the system's main page, saved whole (badges, currency, deposits, withdrawals, gain vs abs gain) |
| `transactions.csv` (NEW) | every Deposit / Withdrawal row: date, amount, account currency (they appear as rows in the history) |
| `growth.json` / `balance.json` (NEW) | data behind the growth and balance/equity charts, if the page loads it (check the network tab) |
| `owner.txt` (NEW) | the owner's other public systems: name, status, gain, DD, age (are there blown or abandoned accounts?) |

Also Vendor-F1-EURAUD (Vendor-F1's owner, accountOid 3099604): pull history since 2026-10-29 into `pull2/Vendor-F1-EURAUD-update/`.

## 2. Screen: reject any system that fails a HARD check

### Account and money (catch the low-ballers)
- **HARD** Type = Real, and "track record verified" + "trading privileges verified" badges both present.
- **HARD** Age ≥ 3 years of continuous trading (gaps > 2 months count as a restart).
- **HARD** Initial deposit ≥ 1,000 USD equivalent, and median balance ≥ 2,000 USD equivalent.
  Tiny accounts ($100-500) at micro lots can post huge % on luck and cost nothing to blow.
  Convert from the account currency (USD/EUR/GBP/AUD/JPY/cent accounts!) at the deposit date.
  **Cent accounts (USC/EUC) are reported in cents: divide by 100.**
- **Deposit pattern.** For every deposit, record its date, amount, and the drawdown at that moment.
  - **HARD** Any deposit made while the account was ≥ 30% below its equity peak = refilling a blow-up. Reject.
  - Flag: more than 4 deposits a year, or deposits that keep the balance flat while gain% looks smooth
    (losses masked by fresh money).
  - Flag: one big deposit right after a losing streak, followed by bigger lots.
- **Gain% vs absolute gain.** MyFxBook "Gain" is time-weighted and ignores deposit timing; "Abs. gain" is profit
  over money put in. Flag if Gain% > 3x Abs. gain% (e.g. a small early account then large deposits before a loss),
  or if Abs. gain is negative while Gain is positive.
- Withdrawals of profit are a good sign. Record them.
- **Owner history.** Flag owners with blown, deleted or "inactive" accounts on the same strategy (the one
  we see may be the survivor out of several).

### Graph shape
- **HARD** Balance vs equity: max floating loss (equity below balance) ≤ 20% of balance. A smooth balance line
  with deep equity dips = grid/martingale hiding open losses.
- Growth curve: R² of log equity vs time ≥ 0.85, no single month > 40% of total profit,
  ≥ 65% of months positive, longest underwater stretch ≤ 9 months.
- Flag step changes in slope (strategy or lot-size change) and flat periods (paused when losing?).

### Ratios (from stats.json, cross-checked against our own trade parse)
- **HARD** Max drawdown (equity) ≤ 20%.
- **HARD** Every trade has a stop loss (no open-ended losers): worst trade ≤ 3x the average loss.
  Check lots per symbol over time: lots growing after losses = martingale. Reject.
- **HARD** Average trade ≥ 10 pips net. Smaller edges die on a different broker's costs.
- Profit factor ≥ 1.3; recovery factor (net profit / max DD) ≥ 3.
- Win rate vs payoff must be consistent: high win rate (> 80%) with avg loss > 3x avg win = picking up pennies. Flag.
- ≥ 300 trades total (enough to tell skill from luck).
- Sharpe (MyFxBook's) noted, not used to reject (it is per-trade and easy to inflate).
- Record broker, leverage, spread type (ECN/STP/standard) and commission: needed to set REAL costs in the test.

## 3. Output
`pull2/screen.csv`: one row per system, with every metric above, PASS/FLAG/REJECT per check, and the final verdict.
Only PASS systems go on to reconstruction. Keep the rejects in the CSV with their reason (it is the evidence trail).

## 4. After the pull (on the research server)
1. `parse_myfxbook.py pull2 systems/` → trades.csv per system.
2. Re-check the screen from our own parse (don't trust MyFxBook's numbers alone).
3. Reconstruct the rules (METHOD.md inference rules), test at the system's REAL broker costs, then on Dukascopy
   data the system's trades never covered (held-back test), with a random-direction null.
