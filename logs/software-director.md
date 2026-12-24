## 2026-11-11 | software-director | CFB data sources: data-sourcing bench run, report in research\fantasy, SW-2026-11-11-01 queued, nothing built.

## 2026-11-12 | cfb-espn-snapshot (SW-2026-11-11-01 A)
Built software\cfb-espn-snapshot\espn_snapshot.py on top of the existing cfb_snapshot.py (imports it, no copy). 10 offline tests pass. Live run 2026-11-12: 121 games, 61 lines, 57 final, 12 calls. Tester pass launched. Not scheduled, not pushed.
2026-11-16 software-director: ARES dashboard plan + mockup delivered to D:\WKP\ARES and D:\WKP Reports\Ares Dashboard Plan. Plan only, nothing built or renamed.
- 2026-11-26 software-director: crypto watcher design done (DESIGN.md).

## 2026-11-27 Fawn Forest dashboard (software-director)
Built `D:\WKP\software\fawn-forest-dashboard\` (ffdata.py, server.py, static\, tests\, README, start-dashboard.bat). Stdlib only, 127.0.0.1:8790, GET only. Added JARVIS/ARES theme switch (themes.css tokens). Tests: test_dashboard.py 20 OK, test_hardening.py 5 OK. software-tester PASS WITH NOTES (label pill bug, NaN path, 11 crash paths, Host parsing, overflow: all fixed and retested). qa-director PASS WITH NOTES (`logs\qa\2026-11-27-fawn-forest-dashboard.md`), notes 1, 2, 5 fixed. Not done: real phone check, LIVE mode with a real watch-week log. Decisions FFDASH-2026-11-27-01, -02. I wrote the code myself (no software-engineer bench handoff) because the layer was small and cross-cutting; testers were independent.

## 2026-11-27 Math Mystery game (software-director)
Built `D:\WKP\software\math-mystery-game\` (engine.js, art.js, ui.js, 3 case JSONs, build.mjs, tests, tools\playtest.mjs, make_docx.py). Docx in `D:\WKP Reports\Math Mystery Game\`. Tests 53 pass. Tester PASS WITH NOTES, QA PASS WITH NOTES, marketing pass done, devils-advocate ordered late. Zac uploads. design-taste-frontend is a website skill, so its principles were applied (original palette, one system, no generic UI) but its gate was not run.

## 2026-12-02 KDP puzzle books (software-director)
Finished `D:\WKP\software\kdp-puzzle-books\`: themes.py (cozy village and kids club stories, contiguous ordered categories, case question), book.py, build_book.py, validator.py, cover_template.py, render_pages.py, configs for 3 books, tests (84 pass). Interiors in `D:\WKP\KDP\books\{thistle-and-quill,tin-whistle,brass-key}\interior.pdf`, 110 pages each, spine 0.2477 in, wrap 17.4977 x 11.25 in. Writing room one pass (script-room), software-tester PASS WITH NOTES (`TESTER-REPORT-2026-12-02.md`), fixed: validator needs a manifest, clean config errors, Vera notice on copyright page, hard-case notes lines, README. Upload sheet docx rewritten in place, md `KDP\books\upload-sheet.md`. qa-director not run. Decision KDP-2026-12-02-01.
- 2026-12-07 Mac setup guide rewritten in place (reports\Mac-Setup-Guide.md plus docx). Sources checked: code.claude.com setup, memory, authentication, troubleshoot-install; Homebrew install doc and brew.sh; cli/cli install_macos.md (gh .pkg unsigned, so brew route). git ls-files: 4793 files, no case or name problems. Old-copy compare command tested on Windows with a planted file. NOT run on a Mac. No qa-director pass. Advisor rate-limited.

## 2026-12-08 Regime shadow (software-director, ordered by trading-director)
Built `software\wkt-regime-shadow\`. Tester: pass 1 FAIL, pass 2 FAIL, pass 3 PASS WITH NOTES (open limits at the end of the README). Design runs 3 (one diagnostic), registered, held-out run once: edge NOT shown (`Investing\replay\out\heldout-report.md`). Shadow started 2026-12-08T17:32:23Z, two runs ok, task WKT-Regime-Shadow registered (18:30 daily). Frozen watcher trees hash identical before and after. $0, no orders, no git.

## 2026-12-10 Free AI studio tools: scan, install, test (software-director, Zac order)
Downloaded 7 approved items into D:\AI Studio\_quarantine, verified every size and sha256, scanned (Defender unavailable, ClamAV 1.5.5 portable substitute, picklescan, Authenticode), installed ComfyUI 0.48.0 and models in D:\AI Studio, ran ESRGAN, BiRefNet (native node), ACE-Step, Wan 5B and TRELLIS.2 tiny tests offline, all PASS. Kokoro files clean, its node HELD (FREEAI-2026-12-10-01). BiRefNet-Hugo node refused (trust_remote_code). Detail in researchree-ai-studio-tools-2026-12-09.md. Owed: devils-advocate, qa-director, ACE-Step rights check.

[2026-12-11 software-director] Etsy AI connection research done, see TASKS.

## 2026-12-23 dashboard fix and tablet deck
Dashboard: config._find_card, pickem_card xlsx, poller unmarked = loss, tracker logger/grader NOPICK. server.py auto-starts poller.py in its own console: stop both. software\tablet-deck\ built, guide docx in D:\WKP Reports\Old Tablet\. No firewall change (python.exe already allowed inbound, Private and Public). No git.

- 2026-12-23 Desk assistant paper plan (Zac): md PAWS\reports, docx D:\WKP Reports\PAWS Desk Assistant. Budget $0. DESK-2026-12-23-01 queued. Wording through script-room. No code, no purchases, no model downloads.
