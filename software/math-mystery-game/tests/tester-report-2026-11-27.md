# Tester report: Math Mystery Case Files, 2026-11-27 (software-tester)

Scope: `D:\WKP\software\math-mystery-game\`, built files `dist\math-mystery-full.html` and `dist\math-mystery-demo.html`. Report only, nothing in the product folder was edited. Harness and scripts: `D:\WKP\scratch\mm-tester\` (h.mjs, t1.mjs, t2.mjs, t3.mjs), headless Edge, fresh `--user-data-dir` per run, 390x844 touch for phone and 1280x900 for desktop. Nothing published, uploaded or spent.

Verdict: PASS WITH NOTES. No blockers. Two "should fix" items, both only reachable by tampering with or corrupting the saved data.

## 1. Tests
| Check | Result | Evidence |
|---|---|---|
| `node --test tests/` | PASS | tests 53, suites 0, pass 53, fail 0, cancelled 0, skipped 0, duration 143.8 ms. Matches the README's 53. |

## 2. Security
| # | Check | Result | Evidence | Severity |
|---|---|---|---|---|
| S1 | Tampered `mm.v1` with HTML in a number field runs script | FAIL | Set `mm.v1` to a game with `solved.c1.points = '<img src=x onerror="window.__pwned=1">'`, loaded the page, opened the case: `window.__pwned` became true. Same with `best.pumpkin` set to the same string: it ran on the HOME screen at load. Cause: `ui.js` line 88 (`' &middot; Best ' + best`), line 166 (`'Solved +' + g.solved[cl.id].points`) and line 253 (`sol.points`) go into `innerHTML` without `esc()`. All other data paths use `esc()`. | should fix (low real risk: needs write access to this browser's local storage for the file, and there is no network, so nothing can leave; but it is the one unescaped path and a one-line fix each) |
| S2 | CSP in dist | OK with note | Both files: `default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`. No connect, frame, font or object source allowed. During every run, zero non-file network requests were logged (full and demo). The image load from S1 was blocked by `img-src data:`, which is why only the `onerror` ran. `unsafe-inline` for script is needed for a single-file build, so it cannot stop S1. | note |
| S3 | Secrets, keys, tokens, absolute paths | OK | Grep for secret, password, token, api key, `D:\`, `C:\`, `http://` and `https://` over src, build.mjs, cases, tests, tools, README and dist: only hit is a variable named `token` in build.mjs (a build placeholder). No URLs in dist. The only absolute path is in `tools\playtest.mjs` (Edge path and `D:/WKP/scratch/` profile folder). It is a dev tool, not shipped. | note (playtest.mjs hardcodes paths that LOCAL-PATHS owns; fine for a dev tool, not shipped) |
| S4 | innerHTML with case data | OK | Case JSON and suspect names go through `esc()` everywhere checked (names, titles, blurbs, facts, prompts, hints, tags, accuse button text). Keypad typed text goes through `esc()` and is limited to digits `. /` by the keypad and keyboard handler. | pass |
| S5 | Network or dynamic code | OK | No fetch, XHR, WebSocket, eval or `new Function` in src. `evalExpr` is a hand-written parser. One grep hit for "Function(" was only the comment "no eval, no Function". Zero outside requests in the browser. | pass |
| S6 | Dependencies and licenses | OK | No dependencies, no package.json, no node_modules, nothing fetched at build. Nothing to license-check. No LICENSE file in the folder, so nothing says who may reuse it. | note (add a one-line license or "all rights reserved" before anyone else gets the file) |
| S7 | Data stored, data leaving | OK | Stores `mm.v1` in local storage only (solved clues, hints, accusations, best score per case). No name, no account. Nothing leaves the machine. "Erase my progress" works (storage afterwards is `{"games":{},"best":{}}`). | pass |

## 3. Edge cases: tampered or corrupt local storage (`mm.v1`)
Fresh page per value, then open case 1 and a clue. "OK" means no error and the page still plays.
| Stored value | Result |
|---|---|
| Not JSON text, `null`, `[]`, `5`, `games` as a string, `games.pumpkin` null | OK, starts fresh, no console error |
| `solved` as an array, unknown clue id in `cleared`, `finished:true` with no `accused`, huge `hints`, `penalties` as text or -1e9 | OK, no error (score shown nonsense for the bad values but no crash) |
| `games.pumpkin` = the string "abc" | FAIL. Click on Open case throws `Cannot convert undefined or null to object` at `Object.keys` in the click handler, the page stays on home with no message. |
| Game object with `progress: null`, or with `progress` missing (also the `__proto__` sample, which only had `solved` and `cleared`) | FAIL. Board render throws in `hintsUsed`, the page is left half drawn (intro title shown, no board). Every later tap on that case does the same. |
| Game object with `cleared: null` | FAIL. Board throws `Cannot read properties of null` in `remaining`. Same half-drawn page. |
| All six suspects marked cleared | Board loads, "0 still in the running", no Accuse button and no way to finish. The only way out is Erase my progress on the home screen (which does work). |

Finding S8, should fix (low real risk): `gameFor()` in ui.js only checks `solved` and `cleared` are objects (not null), and does not check `progress`, a non-object game, or that `cleared` is not null (`typeof null === 'object'`). A partial or old-shape save breaks that case until the child (or a parent) taps Erase my progress, and the home screen gives no hint that this is the fix. This would also bite if the save format ever changes between versions, so it is worth fixing before a second release.

## 4. Edge cases: play
All run in the real page, on phone size unless stated.
| Check | Result | Evidence |
|---|---|---|
| Keypad: 11 digits | OK | Stops at 10 characters (`1111111111`). |
| Bad shapes `..`, `1/2/3`, `1.2.3`, `/`, `.`, `0/0`, `1/0`, `0.5.` | OK | Each gives "Type a number first, then press Check." and costs nothing. |
| Leading zeros `00000007` | note | Read as 7, a normal wrong answer (cost 5). Fine. |
| Real keyboard: letters, minus, `e`, digits, Backspace | OK | `a - e 5 Backspace 6` leaves `6`. Letters ignored. |
| Enter on keyboard | OK | Submits on both files (full and demo): "SOLVED +100". |
| Double click Check, wrong answer | OK | Counted once (answer clears after the first, second says type a number, no cost). |
| Triple click Check, right answer | OK | Solved once, points awarded once, no error. |
| Close sheet mid-way (X, Escape, tap outside) | OK, note | All three close it. A typed number is thrown away on close (reopen shows an empty box). Hints taken and wrong-answer counts are kept. Fine for a child. |
| Open a second clue while one is open | OK | Background is `inert`, so a real tap cannot reach it (my script clicked programmatically and got through, which is not a real-user path). |
| Accuse at 2 left, tap "Not yet" | OK | Nothing changes. |
| Accuse at 2 left, wrong | OK | "Not them." Score 335 after (1 hint, 2 wrong answers, 40 penalty), suspect marked Not them, 1 left. |
| One suspect left | note | Accuse button still shows on the last one (and at 1 left after solving all 5 clues). Harmless but a child can "accuse" the only suspect left. |
| Right accusation | OK | Win page, rank, score, 1 hint, 2 wrong answers shown, "Junior Detective" at 335 of 550. Perfect run gives 550, Master Detective. |
| Reload mid-case | OK | Home shows "In progress: 1 of 5 clues", Continue goes straight to the board with progress kept. |
| Reload after win | OK | Home shows "Case closed, Best 335", button "Open file". |
| Open a finished case, tap a clue | OK | Shows the solved sheet. Accuse bar says "Case closed." |
| Replay finished case | OK | Win page "Play this case again": lands on the intro, board starts clean (0 solved, 6 suspects, score 0). Best score stays on the home card (550) while the case shows "New case". Same on the demo. |
| Case 2 opens in the full file | OK | Intro and board (6 suspects) load. Demo: 2 cases locked, "More cases in the full pack" at the end of case 1. |
| Console errors during all normal play | none | Zero page exceptions, zero console errors, zero requests outside the file. |
| Erase my progress | OK | Asks first, then clears. |

## 5. Touch targets at 390 px wide
Measured every visible enabled button, clickable `[data-act]`, link and input in the browser, home, intro, board, board with Accuse buttons, clue sheet (keypad, Check, hint, close), and win page. Result: none under 48 px in either direction. PASS. (The score chips at the top are 44 px high but are not tappable, so they do not count.)

## 6. Walkthrough as Zac would use it
Phone: send `math-mystery-full.html` to the phone and open it in the browser (a file open from Messenger or Drive may open in a preview that blocks scripts, which I could not test; this is not tested on a real phone, as the README says).
1. Home screen: a title, three case folders (Pumpkin Heist, Lighthouse, Train). Plain. Button says "Open case". Clear.
2. Story page, then "Open the case". Clear. Six suspects with a face, a job and three numbers each (boot size, wristband, minutes). On a phone you scroll down a long way to see all six; the clue sheets sit below the suspects, so a first-time player may not know they have to scroll to find the five clue buttons. note (suggest a "Clue sheets below" nudge or put the clue list first on phone).
3. Tap a clue, a sheet slides up with a word problem, a big green calculator screen, a keypad, "Check my answer" and a hint button showing the cost. Easy to understand. The "." and "/" keys are there for decimals and fractions, so a third grader may wonder why they are there.
4. Right answer: a red SOLVED stamp, the evidence note, and who is cleared. One awkward sentence, which every clue repeats: "The evidence needs boot size is more than 6. Mabel has 6. Cleared." (should read "needs boot size to be more than 6" or "says boot size is more than 6"). note (copy fix, in engine `reasonFor`).
5. Wrong answer: "Not quite... That costs 5 points." Gentle, and it tells the child the cost. Good. A 3rd grader may hate losing points for guessing; that is a design choice, not a bug.
6. At two suspects the Accuse buttons appear with a clear warning (costs 40). Confirm box has "Not yet". Good.
7. Win: mugshot, rank, points, story ending, "Next case", "Play this case again". Good.
Desktop: same flow, keyboard works (digits, Backspace, Enter, Escape). Lays out suspects left and clues right on a wide window. No problems found.
Confusing for a non-technical person: (a) the file must be opened from a folder, there is no short link or install; (b) the demo and full file keep separate saves, so someone who plays the demo and then gets the full file starts over (README says so, but a child would not read it); (c) clearing browser data wipes progress with no warning on screen.

## Summary table
| ID | Finding | Severity |
|---|---|---|
| S1 | Unescaped `points` and `best` values in innerHTML run script when the saved data is tampered with | should fix |
| S8 | Partial or corrupt saved game (missing `progress`, `cleared` null, game not an object) crashes the case screen with no message until Erase progress is tapped | should fix |
| S2 | CSP has script `unsafe-inline` (needed for single file) | note |
| S3 | `tools\playtest.mjs` hardcodes Edge and scratch paths (dev only, not shipped) | note |
| S6 | No LICENSE or rights line in the folder | note |
| P1 | Accuse button shows when only one suspect is left | note |
| P2 | Typed answer is dropped when the sheet is closed | note |
| P3 | Reason sentence reads "The evidence needs boot size is more than 6" | note |
| P4 | Clue sheets are below six suspects on a phone, easy to miss | note |
| P5 | Best score stays on the home card after replay while the status says "New case" | note |
| P6 | Not tested: real phone, Safari, Firefox, opening from a messaging app or Drive preview, a teacher check of the math (as the README already says) | note |
