# QA verdict: WKT crypto paper watcher (minimum build)
Date 2026-11-30. qa-director. Build: D:\WKP\software\wkt-crypto-watcher\. Nothing edited, pushed, spent. No GO-COUNTED.flag exists (checked, folder D:\WKP\Investing\watch-week\crypto\ holds only test\).

## VERDICT: PASS WITH NOTES (no BLOCKER for the counted run; 2 MAJOR decisions for trading-director)

## Evidence I ran myself
- Tests: ran once in a snapshot copy (D:\WKP\scratch\crypto-qa\snap), python -I -W ignore: Ran 68 tests, OK (39 s). Matches TEST-RESULTS-2026-11-30.txt (68, OK, 26 s) and README claims.
- Hashes: recomputed in the real folder with config.load_config, config_hash, code_sha256('.'): config c79888402483654f and code c44eaac74b28...8cd7. Both equal the CODE-SHA256.txt header. Per-file spot check (config.yaml, run.py, risk.py, README.md) matches.
- Demo-out recomputed from paper-trades.csv: entries 6 and exits 5 per ledger; net at 30 bps zac_60 -1.48, zac -2467.20; main at 15 bps -2160.90. All tie to the scorecard rows. decisions.jsonl action counts (2557 lines) match the scorecard line exactly (SCAN 1344, FILL 18, EXIT 15, UNKNOWN 48 and so on). Every row carries config_hash and code_sha256.
- No order path: grep for order/POST/broker hosts in non-test code returns nothing. http_gate has GET only, host and path allowlist, MIN_INTERVAL 0.2 s Coinbase and 1.0 s Kraken (README "5 a second, 1 a second" true). Security tests (A, B, E, K) pass.
- Smoke file exists (written 2026-12-01T01:57Z UTC): quote ages 0.51, 1.57, 0.72 s, 131 candles each, unfinished bar included. Supports CHANGES section 4 items 4, 5, 7.

## Checklist
(a) Order requirements: met. Missing items (Q9 app check, regime, Kraken bar check, variant B, step-up) are honestly listed in CHANGES. No scheduled task code found in run_watcher.ps1.
(b) Numbers, 12 spot checks, all match config.yaml: risk tiers 70/80/90 = 0.5/1/2; cap 25 and SOL 15; stop 2 x ATR; target 2.5R; time stop 72 h; kill 5; weekly 6; max open 4; scan 900 s; weekend +20 bps and score 90; ledger haircuts 15 / 30 / 30; F95 = 95 fee + 5 haircut; end rule 2026-12-24; quote age 10 s; coverage floor 80.
(c) Honesty of README claims: OK. README "demo takes about 3 minutes" not timed by me (NOTE).
(d) DA ruling, 10 changes: CHANGES section 2 tells the truth on each (1 PARTLY, 2 DIVERGES, 3 N/A, 4 NOT DONE, 5, 6, 7, 8, 9, 10 as stated). See finding M1 and N2.
(e) Demo output: totals tie, labels correct, F95 row first, main labeled "NOT TRADEABLE BY ZAC" and last among ledgers. Demo is labeled fictional.
(f) Disclosed divergences (30 bps filter, 900 s scan, regime cut) are reasonable and clearly disclosed.
(g) Nothing nudges toward real money: no Twilio or execute code, 0 of 13 Robinhood items verified printed first, "proxy result" line present.
(h) Unverified items (SOL on Robinhood, min order, 8 decimals, Zac windows, Q17 Zac's own words, exchange terms) are all labeled NOT VERIFIED or open. Good.

## Findings
- M1 MAJOR (decision, not blocker): the pass line is contradictory. config pass_haircut_bps = 30 and the survive/judging logic runs at 30, yet the scorecard labels the F95 row "PASS LINE per the devils-advocate ruling" while the 30 row says "optimistic, NOT a Robinhood cost". A reader sees two pass lines. The demo shows the F95 cost to risk median is 1.12 R, so at F95 the rules lose on cost alone. Fix: trading-director rules which level is the pass line; the label and README should then say one thing. Disclosed in CHANGES DA 1, so it is a decision, not a hidden defect.
- M2 MAJOR (decision): max_cost_to_risk filter at 30 bps, not F95 (DA change 2 diverges). Disclosed. Expect live trades that F95 would have skipped; the scorecard must keep printing the F95 view first, which it does. Trading-director to confirm in writing before the counted run.
- m1 MINOR: CHANGES DA 6 says "APPLIED" with order zac_60, then buy-and-hold BTC, then others, main last. The scorecard prints zac_60, zac, main, and only then buy and hold BTC. The ruling's intent (main never above Zac F95) holds; the buy-and-hold comparison just sits later than stated. Fix the CHANGES wording or move the block.
- m2 MINOR: the demo scorecard shows all zac exits as STOP_WINDOW and zero wins, so target exit and kill-switch outputs are covered by unit tests (all passed) but not visible in the demo-out files. The checklist asked to prove kill switch and max position in demo mode; tests TestDemo.test_kill_switch... and max-position tests do this, evidence is the test run, not demo-out.
- N1 NOTE: end rule 2026-12-24 matches the stock watcher, needs trading-director confirmation (stated in CHANGES).
- N2 NOTE: Q17 (Zac's own words) was taken from the order; trading-director to log it in DECISIONS.md. DA change 10 gate (stock week first scorecard through qa-claims before a counted crypto run) is not met by this build and is trading-director's gate; do not create the flag until it is.
- N3 NOTE: Coinbase and Kraken terms of use NOT read; call rate is low (about 10 an hour). Open item, stated in README.

## Not verified
- Software-tester log D:\WKP\logs\qa\2026-11-30-crypto-watcher-tester.md did not exist when I finished. If it lands with a BLOCKER or MAJOR, this verdict does not cover it.
- Live behavior beyond the single smoke reading, a real counted loop, the PowerShell launcher end to end, restart-after-sleep, Robinhood-side facts (all 13 items).
