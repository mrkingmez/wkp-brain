# QA: Trading Upgrade, 2026-12-08

Product: `D:\WKP Reports\Trading Upgrade\2026-12-08 - Trading Upgrade.docx` (source `D:\WKP\Investing\reports\Trading-Upgrade-2026-12-08.md`).
One pass by qa-director, no benches (caller's order). No replays, tests or web research rerun.

## VERDICT: PASS WITH NOTES
Every number I traced matches disk. Nothing reads as ready for real money. N0 to N3 are short wording fixes I recommend making before Zac reads it.

## Verified
| Claim | Result |
|---|---|
| XLF: 57.21, 56.12, stop 56.97, -2.45R | Matches. 435 x (56.09194 - 57.56877) = -642.42; planned 261.98; -2.452R. Close 57.21 taken from TRADE-REVIEW, not re-pulled |
| 7 stock signals closed, 1 winner; 5 crypto, 0 winners | Matches both paper-trades.csv copies as read |
| -6.46R, -3.67R; about 45 hours | Ledger -6.46 and -3.67; offline span from TRADE-REVIEW |
| "About -1R if running" | Checked on cached calib candles: BTC -1.10R at the 6 PM ET 12-01 window, SOL -0.85R at noon ET 12-02. See N3 |
| 2026 stock Zac ledger, recomputed from heldout-trades.csv with my own script | A: 163 trades, -0.2723R, -10,841 dollars (-10.8%); at 5 bps +9.0%. C: 48 trades, -0.7220R, -10,778 (-10.8%); at 5 bps -5.6%. All match. R = net P and L over the logged base-cost risk_usd |
| SPY up 7.4 | 7.38 in heldout-report |
| Crypto 12.5 vs 59.7, 25 trades | C zac F95 -12.462, A zac F95 -59.693, 25 trades |
| 4 of 10 five-day holds over 1 percent | 41.1% all 20 names, 2022 to 2025. See N4 |
| Shadow runs 6:30 PM, both markets "falling" today | Task WKT-Regime-Shadow ready, next 6:30 PM; scorecard TREND_DOWN both |
| Frozen test unchanged | Stock rows through T0009 (12-08) all carry config hash b559c847b5717f4a; crypto rows keep c79888402483654f and the same code sha256 from 12-01 to 12-08 |
| "Signed in" | All three scheduled tasks are Interactive only |
| New-idea gate | devils-advocate ruling on file (GO WITH CHANGES) |
| Checklist 2 of 7 | Matches Trading-Readiness-2026-12-07, item by item |
| Fed Wed 2:00 PM, CPI Thu 8:30 AM | Matches intel brief (marked confirmed primary there) |
| Site rows | Match site-terms file, except N6 |
| docx vs md | Same words; only list numbers and XML ampersand differ. 0 em dashes. slop_check exit 0. Right folder and file name. Plain words |

## Notes (none blocks; fix in this order)
- **N0 (lead). "The one decision" is not true** (md lines 68 to 70). Three trading decisions are open for Zac besides the site name: the stop (TRADING-2026-12-08-01); the crypto restart check (TRADING-2026-12-08-02: adding it before 12-24 needs his yes, because that task is part of the frozen run, and the outage is behind the -6.46R); and a fresh run on 12-28 or stop (TRADING-2026-12-07-01, due by 12-24). Item 2 keeps "leave the PC on" and drops the ask. Fix: remove "the one decision" and list the other two.
- **N1. The June halt is missing** (stock table). "New shifting rules, 48 trades" does not say the 10 percent halt fired on 2026-06-23 and it bought nothing after that (last entry in the trades file: 06-22). That is a large part of why it shows 48 trades against 163. Routing alone, with no size cuts and no halt (variant B): 79 trades, -0.65R, down 15.2. The two equal "down 10.8" figures are a coincidence (the current rules never halted). Fix: one line under the table.
- **N2. The only good number is half the story** (line 40). "Current rules made 9.0 percent" at low cost is the "as you could act" ledger only. The main ledger for the same rules and period lost 3.6 percent at low cost and 26.6 at the higher cost. Fix: add that the other way of counting lost.
- **N3. Crypto outage lines** (lines 27, 70). (a) The -1R assumes Zac sold by hand at the first window; that record has no automatic stop. (b) The cause of the watcher stops is NOT KNOWN (TRADING-2026-12-04-01; readiness report: not found, not fixed). "Leave your main PC on" alone reads as if that fixes it. Say the cause is not found.
- **N4.** XLF is a fund. The 4 in 10 figure covers all 20 names; funds were about 3 in 10 and XLF alone about 2 in 10 (gap study).
- **N5.** Line 42, "looked a little better on the design months, then worse on the others" sits under the crypto bullet and is a stock statement. It also lost money on design months at the higher cost (down 17.7). "Months not used to build anything" means not tuned by code; HOLDOUT.md says the author knew the history.
- **N6.** Capitol Trades row: the House filings carry a federal no-commercial-use limit, and whether picking one's own trades counts was not determined.
- **N7.** "The higher Robinhood fee" (0.95 percent) comes from research on the published schedule; DESIGN.md calls it a scenario, and no Robinhood fact is confirmed in the app.

## Not checked
- My recompute rebuilt the summary figures from the trade rows. It did not rebuild the trades from price bars, so it is not an independent check of the replay itself.
- Page layout not rendered or printed.
- Crypto replay, design-month and gap-study numbers not recomputed (read from reports only).
- Alpaca and Coinbase live prices, site terms and news not re-fetched.
- Software defects from tester pass 3 remain open (a shared data hole can silently change shadow trades). Not in Zac's document; trading-director owns it.
