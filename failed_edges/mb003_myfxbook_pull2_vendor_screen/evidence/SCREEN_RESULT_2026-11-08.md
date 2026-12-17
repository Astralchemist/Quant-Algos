# MyFxBook pull #2 — screen result (2026-11-08 14:30 UTC)

Inputs: pull2/_raw/pull2_export_01.jsonl (58 records: pages + charts for 53 systems, 5 histories)
        pull2/_raw/pull2_export_02_A.jsonl (13 records: histories)
Script: screen_pull2.py (rules = PULL_BRIEF.md §2). Full table: pull2/screen.csv

## Verdict counts
PASS 0 | PASS_WITH_FLAGS 0 | REJECT 24 | INCOMPLETE 29 (23 history not pulled yet, 6 history private)

## Systems with full trade history (7) — all fail
- Vendor-T1: closest. DD 1.9%, PF 2.68, 22 pips/trade, 100% months up, but worst trade 4.4x avg loss (hard), only 304 trades, same owner as Vendor-G1-grid (martingale grid).
- Vendor-G1-M30: not track-verified; worst trade 5.9x avg loss.
- Vendor-F1-EURAUD: 0.37 pips/trade avg, 57 grid adds, worst trade 11.7x avg loss.
- Vendor-G3: 382 grid adds, 98.9% win rate, worst 6.5x, our DD 36% vs MyFxBook 10.9%.
- Vendor-C1: not verified, worst trade 97x avg loss.
- Vendor-F3: not verified, 4 pips/trade, profit column hidden.
- Vendor-C2: only 1.5 years; 1,476 of 6,039 trades parsed.

## Rejected on charts alone (lowballers / unverified)
Deposit < $1k or median balance < $2k: agl-trailing-stop-mpv ($0 initial), axiory02 ($184), easymomentum and
momentum-portfolio ($200; identical stats = same account listed twice), night-hunter-pro ($69), Vendor-G1-grid,
ssilver-ea, mri-breakout. Track record not verified / demo: algo-alpha-alpha-x, quantgen-20, stratus, v-x10 (same
~90% / 8.4% DD profile = one family), beetle-ea, genesis-3166, mywakastable, nimbus, r-s15, v-xt4x.

## Incomplete — clean chart shape, history needed (pull these next)
sydney-sunrise (DD 1.6%, R2 0.98, +68% / 3.1y), msc-an-fund-pro (DD 5.6%, R2 0.97), msc-gold-fund-pro (DD 3.8%),
cesarm (R2 0.95, but gain% 3x abs gain), steve-eurnzd-stable (R2 0.98, only +4.5% in 3.4y), acct-<redacted>, darwin-tvs,
uae-darwin, generic-free-vps, molinari-alchimist, precision-scalper, slowup2, Vendor-F1-EURAUD-inf, ltc-1, gold-black-magic,
emily-nzdchf-stable, malori, mt5-dca-etfs, pamm-vantage, threeamigos, victorious-equiti, Vendor-X1.
History private (can never pass): alphapilot-eur, algo-plus, algo-trend, cr7ea-crypto, hedgix, noor-ai.
