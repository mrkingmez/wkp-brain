# Devils-advocate ruling: regime-switching shadow design v1
Date: 2026-12-08. Ordered by trading-director. Read: SHADOW-DESIGN.md, wkt-locked-rules.md, replay\HOLDOUT.md, replay\pull_data.py, software\wkt-alpaca-watcher\config.yaml and tests (feed, gap and extended-hours lines), watch-week\WATCH-WEEK-PLAN.md lines 70 and 88, my crypto ruling of 2026-11-26.

## VERDICT: GO WITH CHANGES
Build may start once the five BLOCKS BUILD items are in the design. No held-out month is run until the BLOCKS HELD-OUT items are done. Nothing in this run, pass or fail, is a step toward real money.

## THE ONE THING
The shadow cannot lose money the way the real books lost it. The 6.46R BTC loss came from the PC being off 45 hours on a ledger with no resting stop. A once-a-day catch-up replay always has a perfect stop, so a clean shadow scorecard will read as "fixed" while the mechanism that cost the most is untouched. The regime router also does nothing about the XLF gap (a 1-hour-ATR stop held overnight). Fix: the shadow keeps two ledgers per market, a main ledger and a Zac-can-act ledger that copies the live watcher's zac_ledger rules for stocks (no gap cancel, max_pending_sessions 2) and, for crypto, has NO resting stop: its exit is checked only at the times Zac could act, or the next shadow run after the PC was off, whichever the live crypto Zac ledger uses. The no-edge test is judged on that ledger only, as the design already says. Write in the scorecard header which known losses this design addresses (none of the two above) so nobody reads a good number as a repair.

## HOLES (numbered changes, each tagged)

**Q1. Is "agreement 0.80" honest?** Mostly. Calling it agreement and saying it is not a probability is right. Two problems.
1. NOTE / BLOCKS BUILD for the display only. Show it as "4 of 5 checks", never as 0.80. A decimal reads as confidence to anyone glancing at a dashboard, which is the exact error the post made.
2. NOTE. The five checks are not five witnesses. In TREND_UP, close over SMA50, SMA50 over SMA200 and rising SMA50 move together, so 4 of 5 is often one fact counted three times plus one more. On crypto, close over SMA20 replaces breadth and is nearly the same fact again. Report how often each regime is active, and how often UNCLEAR, on design months, so a router that is UNCLEAR 70 percent of the time is seen before anyone reads its R.

**Q2. Rejecting counter-trend size-up and perps.** Both rejections stand. Sizing up longs in TREND_DOWN is the single riskiest line in the post and has no evidence behind it; cash in TREND_DOWN fits what the crypto book just did 12-03 to 12-05. Perps are leverage and are banned by the locked rules. Squeeze at 0.75 and chop at 0.5 can only reduce risk. No change.

**Q3. Many changes at once.** Allowed with the stated reason (separate experiment, untouched baseline, A/B/C steps). One gap.
3. BLOCKS HELD-OUT. Average R is blind to size. Every size multiplier in C cancels out of R, so C against B in average R measures only the brakes. Report net dollars and max drawdown per variant, or C's sizing is never tested at all.
4. BLOCKS BUILD. Define the 20 percent drawdown halt inside a replay. "Until a person deletes the marker" means C stops trading for the rest of the replay the first time it fires and then looks safe. State: halt fires, is logged, and C stays halted for the rest of that market's replay, and report the date it fired.
5. BLOCKS BUILD. The volatility multiplier's "median daily ATR%" has no window. Set it (60 days, past bars only, like the detector).

**Q4. Replay and holdout, where it can still fool us.**
6. BLOCKS HELD-OUT. Hash SHADOW-DESIGN.md and the shadow code before the first held-out run, write the hash and the count of design-month runs into HOLDOUT.md. The verdict is on C only, named now. "C (or any variant)" lets the best of 3 variants x 2 markets x several cost levels be picked after the fact.
7. BLOCKS HELD-OUT. Make 2026-01 to 2026-11 the primary test and the interleaved months secondary. Interleaved months leak: markets trend for months, so a held-out May sits between two design months that told the author what regime it was in, and trades entered late in a design month run into held-out days.
8. BLOCKS HELD-OUT. Crypto pass line. The design scores crypto "no edge" at 30 bps. My 2026-11-26 crypto ruling found 30 bps (about 0.6 percent round trip) sits below every documented Robinhood cost (about 1.0 to 1.9 percent). The crypto no-edge test runs at the 95 bps fee route, not 30. Same defect, second time.
9. BLOCKS BUILD. Match the replay to the live feed. pull_data.py pulls Alpaca IEX 1Hour bars, which include pre-market and after-hours bars. The live watcher drops extended-hours bars before scoring (run.py line 68, test at 1271). The replay must drop them the same way or every ATR and stop in the replay is a different system. Gap-through fills at the next open, as the live watcher's test 205 does; write that line into the shadow spec. Inside one bar that touches both stop and target, the stop fills first.
10. NOTE, state it in the report. The 20 symbols in pull_data.py were picked in 2026 and include NVDA, META, AMD and TSLA. A long-only trend system on names chosen after they won is flattered. Add a robustness cut on the ETFs only (SPY, QQQ, IWM, DIA and the four sector funds). Crypto is BTC, ETH, SOL only, not the unlimited universe in the locked rules; say so.
11. NOTE, state it in the report. Power. With exits near -1R and +2.5R, the spread of R per trade is about 1.5R (my assumption, not measured). To show an average of +0.2R at two standard errors takes about (2 x 1.5 / 0.2) squared, roughly 225 trades. The router cuts trade count. The held-out set can kill this idea. It very likely cannot confirm it. Write that sentence in the scorecard.

**Q5. Once-a-day after-the-close shadow: honest paper ledger? Lookahead?** Honest in concept, and the design says plainly it is computed after the fact. Two lookahead holes.
12. BLOCKS BUILD. The regime that routes a day's entries must come from the detector on the PRIOR completed day. At 6:30 PM ET today's daily bar is done, and using it to route trades that signaled at 10 AM today is lookahead.
13. BLOCKS BUILD. Crypto day boundary. 6:30 PM ET is 23:30 UTC, so the UTC daily candle is not closed. State the crypto day (UTC) and that the run only uses days closed before the run starts; the 23:00 UTC hourly bar waits for the next run.
14. NOTE. Fetched history is cleaner than what the live watcher saw that minute (late prints, corrections, missing bars). Once both are running, compare shadow variant A to the live frozen watcher on the same days. If A cannot reproduce the 6 real closed trades from 11-30 on, the replay itself is suspect before any C number is read. Calibration only, never scored.

**Q6. Missing, and the real-money read.**
15. BLOCKS BUILD. Firewall. The live step-up rule (WATCH-WEEK-PLAN line 88, risk to 3 percent) keys on a regime tag, UPTREND_CALM. The shadow invents TREND_UP. State in the design and the code: shadow regime labels, shadow trades and replay trades never feed the step-up rule, never count toward its 20 counted trades, never tick the go-live checklist. Put a banner on line 1 of the shadow scorecard: "Paper shadow, computed after the close from fetched bars. Not evidence for real money. Not part of the go-live checklist."
16. NOTE. The held-back ideas 2 and 3 (wider daily-ATR stop, no 1-hour-ATR stop held overnight) are what the trade review actually pointed at. Holding them back for one-at-a-time is right. Queue the stop question to Zac now through DECISIONS.md, since it touches a locked rule, so it is not parked behind a social-post experiment.
17. NOTE. Zac asked for a system that "shifts with the market". This shifts which setups are allowed. It does not change exits, and exits are where 5 of 6 trades died. Tell him that in one line when the build is reported.

## WHAT IS WORKING (do not edit out)
- The arithmetic takedown of the post. Four numbers checked and shown wrong. That is the right first move on any "AI content" lead magnet.
- Copying the shape and none of the numbers; locked tiers as a ceiling; every multiplier can only reduce.
- Rejecting counter-trend size-up, perps, 3 to 15 minute bars and auto mode, each with a reason.
- UNCLEAR as a real answer and missing data as UNCLEAR.
- "Beating A by losing less is NOT an edge." Keep that sentence word for word.
- Holdout written before any pull, with its own honest limit (author knows history through mid 2026).
- Separate folder, own hash, never touches watch-week, idempotent, catch-up after a PC-off.
