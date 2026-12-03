# Math Mystery: Case Files

A math detective game for grades 3 to 5. One HTML file, no server, works offline on a phone or a computer. Built 2026-11-27 (software-director).

## Play it
1. Open `dist\math-mystery-full.html` (all 3 cases) or `dist\math-mystery-demo.html` (free demo, case 1 only). Double-click, or send the file to a phone and open it in the browser.
2. Tap Open case, then Open the case.
3. Tap a clue sheet, solve the problem on the keypad, tap Check my answer. The evidence clears suspects.
4. When two suspects are left, tap Accuse on the one you think did it.

## Rebuild after editing (needs Node 22 or newer, no installs)
- `node build.mjs` writes both files to `dist\`. It refuses to build if any case fails its checks.
- `node --test tests/` runs all tests (53 at last run, see `tests\last-run.txt`).
- `node tools\playtest.mjs dist\math-mystery-full.html screenshots\x mobile` plays case 1 to 3 in headless Edge with screenshots (Edge at its default Windows path).

## Add a case (a pack is just data)
Copy a file in `cases\`, change the story, suspects, and 5 clues. Each clue has `expr` (the math, checked against `answer`) and a `rule` (which fact it checks and how). `node build.mjs` and the tests prove the case is solvable: every answer matches its expression, every clue clears someone new, only the culprit is left. Case 1 is the free demo, the rest are teasers in the demo and playable in the full file (see `build.mjs`).

## Privacy and cost
No accounts, ads, analytics or network calls. A strict content policy in the file blocks all connections. Progress is saved in the browser on the device only (key `mm.v1`). Cost to run: $0.

## Known limits
- Answers are numbers only (fractions like 3/4 and decimals work). No word or unit answers.
- Sound is not included on purpose.
- Progress is per browser and per file: the demo and the full file do not share saves, and clearing browser data erases it.
- Played in Edge headless at phone and desktop sizes. Not tested on a real phone, Safari or Firefox.
- Math content was checked by the tests against each stored expression, not reviewed by a teacher.
- No Android wrapper, no print version yet.
