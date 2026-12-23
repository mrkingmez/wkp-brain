# Lessons: animation-director

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\animation-director.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Follow the honesty rule: never report a number, status or file you did not retrieve | evidence: root CLAUDE.md | NEW

## Lessons
- 2026-11-24 | When a rendered check disagrees with a number you read from the scene, trust neither until you find why: the previs hand gap said 0.174 m while the picture showed about 0.6 m, and the cause was a parent offset bug | evidence: ANIMATION\previs\previs_lib.py root empty fix, Previs Method docx | NEW
- 2026-11-24 | For any layout previs, state each hand and each side in the card and let the report name the near hand and the holding hand per character, because a prompt that says the hand nearest the camera is wrong when the holding hand is the far one | evidence: ANIMATION\previs\renders\ian-garage-handoff-v1\REPORT.md | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-29 | glTF-imported objects use QUATERNION rotation mode: set rotation_mode='XYZ' before keyframing rotation_euler or nothing moves (cost one 65-minute wasted render) | evidence: B-17 job, props and tires static in v5 render until fixed in v6 | NEW
- 2026-11-29 | Look at two CONSECUTIVE frames cropped side by side on the moving parts before launching a long render; stills alone hid that the props and wheels were not turning | evidence: B-17 job propcrop test | NEW
- 2026-11-29 | glTF import applies the Sketchfab scale on the object, so bake it (transform_apply) before reading any vertex coordinates or origins | evidence: wheel diameter read 0.108 m before apply, 1.403 m after | NEW
- 2026-12-07 | Before judging an AI-made model, render it in plain clay as well as textured: last year's trophy looked like cheap mint plastic on air, but the sculpt is good and only the surface is bad | evidence: Award-Show-2026-3D-Plan.md section 3 | NEW
- 2026-12-09 | Render the turntable camera framing check on two frames before a 120-frame run: 85mm lens at 2.0 m cropped a 0.48 m trophy, 2.9 m fits. Also use view_transform Standard for saturated emissive blues (AgX washed them to lavender) | evidence: Frozen Wolfie trophy | NEW
- 2026-12-22 | Firefly Graph (beta) is a node canvas that saves a repeatable recipe of prompts, pictures and models; treat its character continuity as an untested claim, read the credit number on each node, and never run it without Zac; offer it first for repeating work (Stellar Dominion masters feeding every shot), and record Zac's stills test before any video node | evidence: ANIMATION\Firefly-Graph-2026-12-22.md | NEW, UNTESTED
- 2026-12-22 | When search engines block the research fetch, read the maker's feature page and plans page directly and label everything else not verified; plan cards differ by locale | evidence: ANIMATION\Firefly-Graph-2026-12-22.md | NEW
