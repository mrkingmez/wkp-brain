# Lessons: wwd-sound

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\wwd-sound.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Read D:\WKP\WWD\STANDARDS.md and the SOPs before a WWD job; STANDARDS still said 4 s clips after Zac changed the rule, and the job was rebuilt twice | evidence: logs\wwd-director.md 2026-11-19, feedback-clip-length.md | NEW
- 2026-11-19 | Never use the same picture twice in one video and never hold a picture over 7 s | evidence: WWD\CLAUDE.md lock 2026-10-19 | CONFIRMED
- 2026-11-19 | No on-screen actor name tags; write run-sheet notes in plain words | evidence: memory\feedback-no-actor-tags.md | NEW
- 2026-11-19 | Save the sound plan to WWD\reports\<Movie>-Sound-Plan.md, not only scratch, so the editor and run sheet can find it | evidence: SOP-Output 2026-11-19 (A Knight's Tale plan sat in scratch\akt) | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-12-01 | Check the music bench report and the intro kit before writing placeholders; the kit already holds a 6 s sting wav but its title mp4 is 8 s, flag a picture longer than the 6 s sting | evidence: Percy-Jackson-S3-E3-4-Sound-Plan.md section 5 | NEW
- 2026-12-01 | Rimshot or cartoon cues near a villain's death talk: put the cue on a hypothetical joke, not the beating, and say the distance in the plan | evidence: C5 in PJ E3-4 sound plan | NEW

### 2026-12-01 - Review density (Zac, angry, Percy Jackson E3-4)
Run sheet came out 23 pages, 67 stops, 47 pictures, 7 clips, 22 paired transition sounds. Rule: a review is two-shot based, pictures and clips only on big beats. Aim 25 to 30 pictures (cover every main character once, drop the rest from the sheet, leave files in USE), about 5 clips, designed transitions only where used and each with its own sound, gag SFX only where a host line calls for it, 6 to 8 pages, one line per stop. Fix was done in place by wwd-director (40 stops, 26 pictures, 5 clips, 12 designed transitions, lint PASS). Source: memory	opicseview-run-sheet-density.md.
- 2026-12-09 | Short test cuts: measure after limiting, true peak from ebur128 peak=true summary; astats per-frame output floods the context, use numpy 250 ms windows instead | NEW
- 2026-12-09 | Zac: award show music plays with no talking, G loop re-leveled to -14 LUFS, renamed AWD-G-loop-14.4s plus AWD-G-loop-60s (57.6 s); no regen needed | NEW
- 2026-12-10 | Zac locked: no shape transitions, sound on a transition only where it earns it, light leaks, whips, blurs welcome; see feedback-transitions-modern-only.md | NEW
- 2026-12-22 | Measure each effect's onset and peak before placing it: strong-cinematic-hit_MJkpvSVu.mp3 has about 2 s of near silence up front, so "trim the tail to 2 s" cut the hit off; give a source in-point on every cue | evidence: Doomsday sfx-cues.md, scratch\doomsday-rs\sfx_env.py | NEW
- 2026-12-22 | Zac: "not all transitions need sound effects" does not mean strip them; a WWD review wants a middle amount, for Doomsday 12 to 15 in the video, about 8 on designed transitions and the rest fun ones on spoken lines, more early, a few late, no long silent stretch ("first too much then too little find me that sweet spot") | evidence: Zac 2026-12-22, Doomsday run sheet | NEW
