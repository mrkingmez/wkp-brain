# WWD Director Log

Format: ## YYYY-MM-DD HH:MM | TYPE | subject | elapsed

Log archived at 549 lines on 2026-09-24 per the 500-line rule. Prior
entries (2026-08-20 through 2026-09-12) now live in
`logs\wwd-director-2026-Q3.md`.

### 2026-09-24 11:03 - EP113 transcription, chapters, and audio cut
**Status:** BLOCKED (Messenger send to Matt could not run - tool unavailable this session; all other steps DONE)
**Trigger:** "Zac just said the new FrostCast episode is downloaded" - run the full FrostCast Transcription Workflow end to end.
**Classification:** FrostCast (no transcript existed yet - raw video only).
**Elapsed:** ~35-40 min (audio extract + GPU transcription ~22 min, transcript read + chapters + audio cut build the rest).

**Actions taken:**
- Located the episode via the WWD calendar convention, not by asking: `L:\Winter Wolfs Den review show\Frost-Cast\EP 113\` (EP112 was transcribed 9/16, EP113 was next scheduled 9/23, file on disk dropped 9/24) - confirmed EP113, "Does anyone care about the Avengers Encore?", 2.59 GB, 74:34 raw runtime.
- Extracted mono 16kHz WAV via `extract_audio.sh` to `D:\WKP\scratch\EP113.wav`.
- Confirmed `voiceprints\` still doesn't exist on this machine (matches standing TASKS.md/memory gap - never enrolled). Ran `transcribe.py` anyway per established precedent (EP106/EP110/EP111/EP112 all shipped this way) - launched detached on GPU (RTX 5060), HF_TOKEN resolved fine despite a casing mismatch in the shell env (`HF_Token` vs `HF_TOKEN` - Windows env vars are case-insensitive, Python confirmed it resolves).
- Transcription completed clean, exit code 0, 2.8 min diarization stage, 3 speaker clusters, all UNMAPPED (Guest/Unknown [1]/[2]/[3] - expected, voiceprints not enrolled). Full 1,355-line, 74:21-runtime transcript written to `L:\Winter Wolfs Den review show\Frost-Cast\EP 113\Does anyone care about the Avengers Encore_ _ FrostCast Episode 113 (1)_transcript.txt`.
- Read the full transcript end to end (not skimmed). Note for context, not flagged as a problem: Zac/KingZ was out sick this episode - Matt/Winter Wolf hosted solo with Gabby/Oracle filling in; King is referenced throughout but never speaks on mic.
- Built the chapter list by hand per `wwd-frostcast-chapters` rules (subject-change boundaries, chronological not thematic, HH:MM:SS, starts 00:00:00 - Start): 14 entries covering MCU fandom talk, the Doomsday/Endgame Encore debate, Resident Evil (the episode's main review block), Transformers' 40th anniversary tribute, the animation-quality tangent, and King's 48-Hour Film Festival win. Full list below.
- Built the audio cut document per `wwd-audio-cut` (chronological alternating Start/Cut list, cold open pulled from inside the episode, hard rule against cutting mid-thought or breaking continuity respected). Identified 7 clean, self-contained cuts (chat-reading asides, a mispronunciation bit, a repeated audience check-in, one technical aside) totaling 1:28. Finished runtime lands at ~1:12:53 - **above the 55-70 min target**, flagged plainly in the doc rather than force-cutting real commentary, since this episode runs dense and on-topic almost wall to wall with no single large freeform tangent to remove (same call made on EP110's audio cut).

**Chapters (14, embed-ready):**
```
00:00:00 - Start
00:03:28 - MCU Fandom Check: Loki, Hawkeye, Ms. Marvel
00:08:57 - Doomsday Homework and Endgame Encore Debate
00:14:36 - Favorite Rewatch Scenes: Two Towers and More
00:17:46 - Doomsday Presales and Weekend Box Office
00:23:49 - Resident Evil: First Impressions
00:33:34 - Resident Evil: Tone, Comedy, and Horror Balance
00:39:14 - Resident Evil Box Office and Cregger's Exit
00:44:51 - Cregger's Filmography: Barbarian and Weapons
00:49:39 - The Burroughs and Spielberg's Next Project
00:51:26 - Transformers 40th and the Peter Cullen Tribute
00:58:00 - Why Animation Got Worse: CGI Shortcuts
01:03:00 - King's 48 Hour Film Festival Win
01:13:07 - Wrap-Up and a Heat Editing Tease
```

**Deliverables:**
- Transcript: `L:\Winter Wolfs Den review show\Frost-Cast\EP 113\Does anyone care about the Avengers Encore_ _ FrostCast Episode 113 (1)_transcript.txt`
- Chapters: listed above, not yet saved as a standalone file (no upload package was requested this run - only the standing transcription workflow) - ready to hand to `wwd-video-upload-package` when that runs.
- Audio cut: `L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 113 2026-09-24.md`

**Flags for Zac:**
- **Messenger send to Matt did NOT run.** This session's toolset has no `claude-in-chrome`/browser-automation access (confirmed - not in the available tool list, not listed under this session's MCP servers), so steps 6b-6e (navigate to Messenger, attach the transcript file, send, screenshot-confirm) could not be attempted. Nothing was faked - the transcript itself is real and saved at the path above, ready to attach the moment a session with browser access picks this up. Per root CLAUDE.md: "If Chrome/the claude-in-chrome extension isn't available... flag it back to Zac rather than silently skipping the transcript delivery." Re-run this step from a Claude Code/Cowork session that has `claude-in-chrome` loaded.
- Speakers came back Guest/Unknown [1]/[2]/[3] - same standing gap as every prior episode (voiceprints never enrolled). Zac was Guest/Unknown [1] in the small handful of lines where a second/fourth cluster briefly speaks; Matt is the dominant Guest/Unknown [1] cluster throughout, Gabby is Guest/Unknown [3].
- Audio cut finished runtime (~1:12:53) is above the 55-70 min target - see the flag inside the cut doc itself for why (dense, on-topic episode, no large removable tangent this week).
- No upload package or shorts were run this session - the standing transcription workflow (transcript + chapters + audio cut + Messenger send) is what was asked for. Say the word if Zac wants the full `wwd-video-upload-package`/shorts chain run next.

## 2026-10-06 - Heat (1995) First Watch upload pipeline
Ran wwd-review-pipeline. Package (.md/.docx), AUDIO mp3 (35:25, matches source), 6 Shorts (1 ready, 5 held) in L:\Winter Wolfs Den review show\Raw Footage\Heat\. Speaker map reversed vs skill default (S1=KingZ, S2=Winter Wolf). Flags in package Section 12.

### 2026-10-11 - Other Mommy (2026) review intake
**Status:** DONE (photo stage); transcript stage pending
**Trigger:** "we are doing a review on Other Mommy", recording tonight, release Tue 10/13
**Classification:** Review (intake)
**Actions taken:** TMDb 1400837 confirmed. Calendar: added "Other Mommy - Record Review" (Sun 10/11 7-9 PM ET) and "Other Mommy - Review Release" (Tue 10/13 all-day) to Winter Wolf's Den calendar. Pulled 17 backdrops + 6 poster candidates, filtered to 15 (1 poster, 13 stills, 1 promo portrait), resized to 1920x1080 RGBA PNG in USE\, verified, deleted originals. Skill, director routing, and Premiere transition reference updated.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Other Mommy (2026)\USE\ (15 PNGs); source list D:\WKP\scratch\other-mommy_urls.txt
**Flags for Zac:** Set is 15 not 18 (brand-new release, IMDb has no extra stills). Placement report waits on the edited transcript.

### 2026-10-12 - Carrie (2026 series) review intake
**Status:** DONE (intake). Step 8 pending transcript.
**Trigger:** "today we are doing a review video on Carrie series, recording today release thursday"
**Classification:** Review (intake)
**Actions taken:** Title resolved to TMDb tv/288673 (Prime Video, premiered 2026-10-07). Calendar entries added on thewinterwolfsden@gmail.com: Record Review Mon 10/12 7 to 9 PM ET (time assumed from usual pattern), all-day Review Release Thu 10/15. Pulled 33 backdrops + 19 posters, curated to 1 poster + 17 stills, resized to 1920x1080 RGBA PNG in USE (verified, transparent padding), originals deleted.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Carrie (2026 series)\USE\1-18.png ; source list D:\WKP\scratch\carrie_urls.txt
**Flags for Zac:** record time assumed; awaiting edited transcript for placement report.

### 2026-10-21 - FrostCast EP117 show prep
**Status:** DONE (all 9; topics 1, 5, 8 built from best-guess readings, marked READ AS)
**Trigger:** Run wwd-show-prep on Matt's EP117 list, topics 2, 3, 4, 6, 7, 9
**Classification:** Other (show prep, single skill)
**Actions taken:** Read list image; 3 research desks via general-purpose agents (Doomsday/Narnia, Clayface/DC villains, anthology/Crawlers). Crawlers verified as a real 2026 film (Oct 16, Roadside/Saban). Docx built from md.
**Deliverables:** D:\WKP Reports\FrostCast\2026-10-21 - FrostCast EP117 Show Prep.docx and Part 2; md at D:\WKP\WWD\reports\FrostCast-EP117-Show-Prep.md and -Part-2.md
**Flags for Zac:** Topics 1 (read as Wonder Woman/Arjona), 5 (Alcock Instagram deletions plus Gunn Threads reply; no Gunn Instagram post found), 8 (assumed Narnia) are guesses, Zac to confirm. Check Clayface critic aggregate before recording (opens Oct 23). Many trade originals paywalled, items marked via. Joker 2019 gross, Narnia and Doomsday budgets unverified. Devils-advocate review not run (time).
**Docx note:** original EP117 docx files were open in Word (locked), so the all-9-topics versions were saved as '... v2.docx' beside them.

### 2026-10-25 - wwd-vfx bench agent created
**Status:** DONE
**Trigger:** Zac via Jarvis: new bench agent wwd-vfx to own the WWD edit kit
**Classification:** Other (agent setup)
**Actions taken:** wrote .claude/agents/wwd-vfx.md; added routing paragraph to wwd-director.md; added bench line to AGENT-NETWORK.md; added TASKS.md row
**Deliverables:** D:\WKP\.claude\agents\wwd-vfx.md
**Flags for Zac:** agent loads at next session start; not committed or pushed

### 2026-10-25 21:37 - wwd-vfx toolkit inventory and creative charter
**Status:** DONE
**Trigger:** Zac via Jarvis: wwd-vfx must know every VFX tool and toolset (Order 1), and be creative, not copy others (Order 2)
**Classification:** Other (agent setup)
**Elapsed:** about 12 minutes
**Actions taken:** tasked wwd-vfx (Agent tool, bench was loaded) to build the verified inventory; spot-checked it (Adobe install folders, no Saber file, no em dashes); added "Creative charter" section and a toolkit read-first line to wwd-vfx.md
**Deliverables:** D:\WKP\.claude\agents\wwd-vfx-toolkit.md; D:\WKP\.claude\agents\wwd-vfx.md (edited)
**Flags for Zac:** Saber and Optical Flares/Trapcode not installed; ~35 alpha .mov kit pieces have no MP4 twin (ProRes freezes on his machine), needs a format decision; Remotion runtime not installed; connectors are main-session-only. Not committed or pushed. Devils-advocate review not run (reference file, not a shipped deliverable).

### 2026-10-25 - [wwd-director, doing wwd-color first job] wwd-color bench created, LUT scripts and Clayface looks
**Status:** DONE
**Trigger:** Zac via Jarvis: create wwd-color bench, then first job (two scripts, Clayface safe and bold LUTs)
**Actions taken:** wrote wwd-color.md and _spec\wwd-color-reference.md; routing added to wwd-director.md, AGENT-NETWORK.md, wwd-vfx.md; TASKS.md row added. wwd-color not loadable this session, so director ran the first job. make_look_lut.py and match_shots_lut.py built and tested on real Clayface trailer and host webcam frames (cube order verified against ffmpeg lut3d). WebSearch was not available to me, so no web color research was done.
**Deliverables:** P:\WWD Kit\Color\ (Clayface Safe, Clayface Bold, Match WinterWolf cam to KingZ cam, all 2026-10-25); D:\WKP Reports\Color LUT How-To\2026-10-25 - Color LUT How-To.docx; strips in D:\WKP\scratch\color\
**Flags for Zac:** check skin tones on your own screen; look research needs a session with web search; devils-advocate review not run

### 2026-10-25 - wwd-color sandbox test
**Status:** QUEUED
**Trigger:** Zac (via Jarvis): wwd-color must not be tested on production, run a sandbox test on unrelated material.
**Classification:** Edit kit / color request (wwd-color bench)
**Elapsed:** in progress
**Actions taken:** Wrote P:\WWD Kit\Color\README - UNTESTED.txt (3 LUTs from 2026-10-25 untested, not approved). Added TASKS.md WWD row, In Progress. Handed sandbox test (6 tests, inputs only P:\Color Training and P:\Stock Footage, outputs only D:\WKP\scratch\color-test\) to wwd-color via Agent tool.
**Deliverables:** pending, none yet
**Flags for Zac:** LUTs untested until results are reviewed. Devils-advocate review not applicable (internal test).

### 2026-10-25 - wwd-color sandbox test RESULT
**Status:** DONE (results back, Zac review pending)
**Trigger:** same as entry above.
**Classification:** Edit kit / color request
**Elapsed:** not timed
**Actions taken:** wwd-color ran 6 tests on P:\Color Training and P:\Stock Footage only, outputs in D:\WKP\scratch\color-test\. Found and fixed a major bug in make_look_lut.py: skin hue center was 123 deg (vectorscope) but code uses atan2(Q,I) where skin is near 0, so the skin mask was always 0 and skin protection never worked in any preset, including the three 2026-10-25 LUTs (left untouched, still UNTESTED, recommend rebuild). Added --auto-levels, --neutral, accent controls, --source fit for --reference, warnings in match_shots_lut.py. Whole-frame matching works when content matches (dE2000 4.0 to 2.5, 4.8 to 2.2, 4.0 to 1.7); skin-only needs --region. Fixed 3 wrong click steps in Color-LUT-How-To.md. Built Ledger Safe/Bold sandbox looks (refs Se7en, Fargo, Fight Club). Review: devils-advocate not run (internal test).
**Deliverables:** scripts make_look_lut.py, match_shots_lut.py (.claude\skills\wwd-review-photo-pull\scripts\), WWD\reports\Color-LUT-How-To.md, scratch D:\WKP\scratch\color-test\ (strips, Ledger LUTs). Not committed.
**Flags for Zac:** Eyes needed on skin (Ledger Bold especially) and on real webcam footage, banding. Rebuild Clayface/Match LUTs after skin fix? Adobe docs returned 403, wording from search summaries. D:\WKP Reports\Color LUT How-To\ docx is stale vs fixed md.

### 2026-10-25 22:50 - Color LUT How-To docx regenerated
**Status:** DONE | **Trigger:** Zac: regenerate docx from fixed md | **Classification:** Review (wwd-color support)
**Actions taken:** md_to_docx.py run on WWD\reports\Color-LUT-How-To.md, zero em or en dashes in output. No LUTs rebuilt or touched (Zac declined), monitor and webcam checks declined, LUTs stay UNTESTED. No commit.
**Deliverables:** D:\WKP Reports\Color LUT How-To\2026-10-25 - Color LUT How-To.docx

### 2026-10-26 21:10 - [wwd-vfx] Medieval host name tags (KING-Z, Winter Wolf)
**Status:** DONE (audio unheard)
**Trigger:** Zac via wwd-director: two host tags like the Vision Quest AI tags, medieval fantasy.
**Actions taken:** New script make_host_tags_medieval.py (reuses make_arcade_kit helpers, old script untouched). Rendered 2 tags, 108 frames, 3.6 s, 1920x1080 30fps. ffprobe and frame checks at 0.1, 0.4, 0.6, 1.0, 1.6, 2.6, 3.55 s done. Sounds copied to Host Tags\Sounds with CUES.txt.
**Deliverables:** P:\WWD Kit\Host Tags\Host Tag - KING-Z.mov, Host Tag - Winter Wolf.mov (alpha), plus "(MP4 green).mp4" each. Script D:\WKP\.claude\skills\wwd-review-photo-pull\scripts\make_host_tags_medieval.py
**Flags for Zac:** audio not heard by me (howl segment unverified); MP4 has no alpha so it is on chroma green; sub lines are my picks, Zac to confirm.

## 2026-10-26 wwd-rights: Clayface (2026) final export rights gate
- Status: DONE, overall FLAG (risk flag, not legal advice). Trigger: wwd-director handoff.
- Actions: frame-sampled `Clayface Review-.mp4` (22:40.67), scene-change timing on every non-host segment, ffprobe on trailer copies and logo files, read run sheet, index, scripts. Scratch: D:\WKP\scratch\rights\.
- Findings: trailer runs at 275.5, 407.1, 447.3 (not on sheet), 458.4, 680.8, 683.0 (back to back with 680.8), 1283.0 to 1290.2 (7.2 s, over 4 s, scalpel shot reused). Stop 23 clip not in export. Premiere Ready trailer copies still carry AAC audio. Logo sting in the video is NOT the code-built one (opening logo.mp4 and Thanks for watching.mp4 carry encoder=Google, 8 s, 24 fps).
- Flags: could not verify audio muting, music, or SFX by ear. wwd-rights.md was read at D:\WKP\.claude\agents\wwd-rights.md (D:\WKP\WWD\formats\wwd-rights.md does not exist).

### 2026-10-26 21:55 - Clayface (2026) review pipeline
**Status:** DONE (with rights FLAGS for Zac)
**Trigger:** Zac says the Clayface review is finished, run wwd-review-pipeline held to STANDARDS.md.
**Classification:** Review
**Elapsed:** about 25 min
**Actions taken:** ffprobe final cut 22:40.67 and matched `Clayface Review final.txt` by Whisper word times (match within about 1 s, 2 speaker labels: Winter Wolf 79 blocks, KingZ 58); the 16.6 s gap to the last transcript line is the logo sting plus Thanks for watching end card. Silence map and word times on the export. AUDIO mp3 192k 22:40.67. 5 shorts built per shorts-factory (captions, hook, cover, frames viewed, edges checked); Short 3 rebuilt after wwd-rights found back-to-back trailer clips in its first window. Public copy via marketing-director (copywriting, social-media, no-ai-slop). wwd-rights run (FLAG). Chapters (13), 460-char tags (python verified), 5 hashtags, thumbnail, cards, end screen, posting windows written. Frames of the end show NO Next Up card for Vision Quest 3 and 4. devils-advocate not run this pass (not requested; flagged).
**Deliverables:** `D:\WKP\WWD\reports\Clayface-Upload-Package.md`; `D:\WKP Reports\WWD Upload Packages\Clayface Upload Package\2026-10-26 - Clayface Upload Package.docx` (copy in the Clayface folder); `...\Clayface\AUDIO\Clayface.mp3`; `...\Clayface\shorts\` (5 clips + covers). TASKS.md: Clayface row updated, "Post Clayface shorts" added (2026-10-29).
**Flags for Zac:** title pick; 2 card destinations; release date; end-screen tiles; Next Up card missing from export; trailer rights problems in the export (11:21 back to back, 21:23 run 7.2 s, unlisted 07:27 clip, muting unverified); music license record; AI logo sting and end card disclosure; garbles listed in package Section 12. SET REMINDER 2026-10-29 for "Post Clayface shorts" (main session, no scheduler here). Run sheet and its docx not touched.

### 2026-10-27 - Vision Quest eps 3 and 4 first-transcript intake and Edit Run Sheet
**Status:** DONE (sheet built; pictures thin, end card open)
**Trigger:** Jarvis: Zac's first edit transcript for Vision Quest eps 3 and 4 is in, run intake and Edit Run Sheet, near 35 to 40 stops.
**Classification:** Review
**Elapsed:** about 20 min
**Actions taken:** wwd-pictures: tagged 38 pics (3 added from TMDb, 36 to 38), dHash check vs eps 1-2 and within set, 0 twins (5 false positives eyeballed); only 10 usable (OK/OK-MEDIUM), 22 UNVERIFIED not placed. wwd-clip-scout: 2 clips (1.2 s and 1.9 s), muted copies made (Premiere Ready copies carried AAC), frame-checked. wwd-run-sheet: 24 stops, 10 pictures, 2 clips, 3 solo cams, 6 of 12 designed transitions, 3 Cross Dissolves. Director proof: lint rerun PASS, zero em dashes. wwd-rights and wwd-sound passes NOT yet run. devils-advocate not run.
**Deliverables:** `D:\WKP\WWD\reports\Vision-Quest-3-4-Edit-Run-Sheet.md`; `D:\WKP Reports\Asset Placement Run Sheets\2026-10-27 - Vision Quest 3 and 4 Edit Run Sheet.docx`; `...\Vision Quest ep 3 and 4\USE\pictures-tags.md`, `timeline-placements.md`; muted trailers in `Video Clips\Premiere Ready\`.
**Flags for Zac:** END CARD undecided; sheet is 24 stops (verified-picture limit); kit request Wrong Name Counter Series Tally (wwd-vfx, not built); Disney+ corner bug on trailer clips and Tommy ID in clip B visual only (needs wwd-rights); garbles "Kingsley" at 0:00 and "Cynthia Zoid" 13:37; date-sensitive lines 18:18 to 18:41; sound picks chosen by filename, not heard. DECISION QUEUED WWD-2026-10-27-01.

### 2026-10-28 23:35 - Vision Quest eps 3 and 4 DRAFT video render
**Status:** DONE (draft for Zac to scrub, not final)
**Trigger:** Zac: follow the Vision Quest run document and create the video, he adds the logo card after the hook. Mid-run: end card = Next Up Vision Quest 5 and 6; trim the stale Tuesday line.
**Classification:** Review (build from run sheet)
**Elapsed:** about 40 min
**Actions taken:** Read Zac's Premiere project copy (scratch only, original untouched), sequence "Vision Quest EP 3 and 4 review - NO AUDIO" gives 3 clips from the Synced files (hook, one 14.5 s cut, one 60 s cut). Whisper word times on the mixed cams for every search phrase. Built Next Up Vision Quest 5 and 6 card (make_vq56_next_up.py, frame checked). Trimmed the stale Tuesday passage: render 18:18.40 to 18:37.63 (19.23 s, between "still a watch" and "I get two episodes", 20 ms audio fades). Rendered with ffmpeg h264_nvenc, 10 composite/cam pieces, 10 pictures, 2 muted trailer clips (delogo on the Disney+ bug), 4 stickers, 8 sound cues, end card. Audio: cams mix, compressor, loudnorm -14 LUFS two-pass. FCP7 XML written. wwd-sound run (cues, loudness), wwd-rights run (note at WWD\reports\Vision-Quest-3-4-Rights-Note.md). devils-advocate not run (draft for Zac to scrub).
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\mass recording clayface and vision ep 3&4\Vision Quest ep 3 and 4\Vision Quest EP 3 and 4 Review - DRAFT for Zac.mp4 (19:05.5, 1920x1080 30 CFR, 34365 frames, -14.0 LUFS, TP -1.4) and the same name .xml (xmeml, untested in Premiere). Card: P:\WWD Kit\Cards\Next Up - Vision Quest 5 and 6 (MP4).mp4 (+ .mov). Build scripts in D:\WKP\scratch\vq34build\.
**Flags for Zac:** LOGO CARD goes at 00:15.067 (frame 452, clean cut after "Come take a look", next word "All right guys"). Firefly opener left out (8.6 s from "situation is heating up" to the cut, opener is 11.5 s). Wrong Name Counter left out (not built, tally choice open). No music (Zac adds intro/outro). Stuck StreamYard caption "Grandfather is the fun one." on the KingZ tile in the composite for the whole video. Composite vs cam video offset: 0 to 1 frame early, about 3 frames after render time 9:06 (source 32:50); automated lip-sync test inconclusive, check by eye. Pictures 19, 21, 27 not source-verified (rights note). Spoiler Alert sticker was 2 to 3 dB over the voices, lowered 4.5 dB and re-mastered. Join at 18:18.4 needs a human ear. Transitions in the render are ffmpeg approximations of the Premiere Modern transitions. Garbles "Kingsley" and "Cynthia Zoid" are transcript errors, whisper hears KingZ in the audio.

### 2026-10-29 - Vision Quest eps 5 and 6 pre-record prep
**Status:** DONE (picture set thin, 4 stills; clips not downloaded)
**Trigger:** Jarvis: pre-record prep for Vision Quest eps 5 and 6, record Fri 2026-10-30; verify real air dates and titles, do not trust the calendar.
**Classification:** Review (pre-record intake)
**Elapsed:** about 25 min
**Actions taken:** wwd-pictures: verified facts (air Tue 2026-10-27, ep 5 "Firewall" 48 min, ep 6 "Deadlock" 57 min, per Wikipedia + TMDb; director Natali and writers Monfette/Falsetti Wikipedia only), pulled 6 TMDb stills, 2 were twins of eps 3-4 pictures and moved to USE\_unverified, 4 kept in USE (1920x1080 RGBA), IMDb per-actor galleries blocked (403, no Chrome). wwd-clip-scout: 2 Marvel promos (22 s, 24 s) listed as links only, nothing downloaded, no frames checked; titles also confirmed by bamsmackpow; air date confirmed by Marvel's own description. wwd-vfx: kit check, nothing built; System Boot.mov stale ("EPISODES 1 + 2" baked in), Cyberspace version, Spoiler Alert, 5 AI tags and Firefly opener reusable; Wrong Name Counter series tally still unbuilt. Brief written.
**Deliverables:** `D:\WKP\WWD\reports\Vision-Quest-5-6-Prep.md`; `D:\WKP Reports\Review Prep\2026-10-29 - Vision Quest 5 and 6 Prep.docx`; `...\Vision Quest ep 5 and 6\USE\` (4 PNGs, pictures-tags.md, _unverified\); `D:\WKP\scratch\vq56_urls.txt`. Devils-advocate review not run (prep brief, internal).
**Flags for Zac:** CALENDAR NEEDED: none new (main session already set 10/30). Wrong Name Counter continue-or-fresh; what comes after for end card; yes/no to download 2 promos; Chrome session for IMDb actor stills; confirm record time; director/writer credits single-source; scout's trailer ID sXkmgmbkoE is 10 chars, recheck before use.

## 2026-10-29 17:15 - Vision Quest 5 and 6 picture pull + promos (Jarvis, scheduled job)
- IMDb ep 5 (tt38934491) and ep 6 (tt38934495) galleries pulled via Chrome in-page fetch. 20 tagged stills checked, 11 added to USE as 5 to 15, 9 skipped as dHash 0 repeats of eps 1-2 / 3-4 or of this set. USE = 15. Originals deleted. pictures-tags.md rewritten with IMDb caption tags.
- Promos r4lYJ9xKttU and R9T7U5y3_C0 downloaded with yt-dlp, converted to muted H.264 30 fps in Video Clips. Both vertical 1080x1920. Devil on His Shoulder has a Disney+ bug and burned captions.
- Prep brief md + docx updated (D:\WKP Reports\Review Prep\2026-10-29 - Vision Quest 5 and 6 Prep.docx).

## 2026-10-29 wwd-rights: Vision Quest 3 and 4 FINAL cut rights check
- Status: done. Trigger: wwd-director request.
- Actions: frame-scanned final (19:17.9) at opening, 478.9-480.3, 605.6-608.2, end cards; corner-crop contact sheets for Disney+ bug; compared 795 s still to USE folder.
- Deliverable: WWD\reports\Vision-Quest-3-4-Rights-Note.md (FINAL section added in place).
- Flags: opening flash 0-1.8 s has unblurred Disney+ bug (15 of 16 samples); Ultron and pool clips clean; still 37.png does not match its pictures-tags row; muted audio and music source unverified; Firefly opener needs AI disclosure; end card black from about 1153.5 s.

### 2026-10-29 21:00 - Vision Quest eps 3 and 4 FINAL cut review pipeline
**Status:** DONE (with rights and export FLAGS for Zac)
**Trigger:** Jarvis: Zac's final cut is exported, run the full wwd-review-pipeline.
**Classification:** Review
**Elapsed:** about 55 min
**Actions taken:** ffprobe final 19:17.90 (1920x1080 30 fps H.264+AAC). Transcribed the final cut with wwd-video-transcriber (GPU, 2 speakers, 231 lines). Silence map (185 gaps) and Whisper word times. Frame checks: opening is about 1.8 s unblurred trailer flash (Disney+ bug) then the Firefly opener, logo burn about 12.9 to 17.3 s, hosts at about 23 s; Next Up 5+6 card IS in the export (19:01 to 19:07), Thanks card 19:07 to 19:13, then 4.9 s of black; stuck caption "Grandfather is the fun one." still in. 1 fps scan found 2 trailer clips (about 07:59, 10:06). AUDIO mp3 192k 1157.9 s. 5 shorts built per shorts-factory (clips 1 to 5, heads and tails checked with check_clip, clips 4 and 5 re-rendered after head words fixed, frames viewed). Public copy via marketing-director (copywriting, social-media) plus a manual no-ai-slop pass. wwd-rights final note run (FLAG). Chapters (14), 479-char tags (python verified), 5 hashtags, cards, end screen, posting windows written. devils-advocate not run.
**Deliverables:** `D:\WKP\WWD\reports\Vision-Quest-3-4-Upload-Package.md`; `D:\WKP Reports\WWD Upload Packages\Vision Quest 3 and 4 Upload Package\2026-10-29 - Vision Quest 3 and 4 Upload Package.docx` (copies md + docx in the show folder); `...\Vision Quest ep 3 and 4\AUDIO\Vision Quest Ep 3 and 4.mp3`; `...\shorts\` (5 clips + covers); transcript `Vision_Quest_EP_3_and_4_review_transcript.txt`; rights note updated in place. TASKS.md: row updated, "Post Vision Quest (eps 3 + 4) shorts" added (2026-11-01).
**Flags for Zac:** title pick; 2 card destinations; release date; opening trailer flash with unblurred Disney+ bug (cut it); 4.9 s black tail; stuck caption; music and opener audio source unnamed; tick AI disclosure; row 37 tag mismatch. SET REMINDER for "Post Vision Quest shorts" (main session, no scheduler). No calendar adds.

### 2026-10-31 - wwd-run-sheet: Vision Quest eps 5 and 6 Edit Run Sheet v1
**Status:** DONE (lint PASS, opener/logo order and tail placement open for Zac)
**Trigger:** wwd-director handoff, Edit Run Sheet for Vision Quest 5 and 6 with a 5 s logo slot after the hook (LOGO_SECONDS constant, two time columns).
**Actions taken:** read STANDARDS, WWD CLAUDE, eps 3-4 sheet, 720-line transcript, pictures-tags. Pulled frames from both promos with ffmpeg (0.25 s, 0.1 s, then single frames at each edge) to find shot edges. Checked search words are unique in the transcript, sound and kit paths exist, hash check on USE (0 pairs). Generator script `D:\WKP\scratch\vq56\build.py` (change LOGO_SECONDS, re-run). No lint change needed, two-time-column heading works as is.
**Deliverables:** `D:\WKP\WWD\reports\Vision-Quest-5-6-Edit-Run-Sheet.md`; `D:\WKP Reports\Asset Placement Run Sheets\2026-10-31 - Vision Quest 5 and 6 Edit Run Sheet.docx`; md copy in the show folder.
**Flags:** opener plus logo order; no Wrong Name Counter placed (open question); transcript tail after the goodbye (27:54 to 31:05) holds the spoiler line and the card position; promo B Disney+ bug cropped out (wwd-rights); Matt's promised van clip (20:53) not in folder; "Kingsley" here is Ben Kingsley, not a garble; garble list with timecodes in the sheet.

### 2026-10-31 - [wwd-vfx] Next Up card, Vision Quest ep 7 only
**Status:** DONE
**Trigger:** wwd-director: schedule changed, ep 7 drops next week, ep 8 the week after.
**Actions taken:** Copied make_vq78_next_up.py to make_vq7_next_up.py, text changed to EPISODE 7 (terminal lines say EPISODE 7 FOUND, STATUS READY). Same owned sounds. Rendered, deleted the stray .mov intermediate. Frames at 0.5, 2.5, 5.0 s checked, no "8" or "Finale". Old 7+8 card and script untouched.
**Deliverables:** P:\WWD Kit\Cards\Next Up - Vision Quest 7 (MP4).mp4 (6.000 s, video+audio); script D:\WKP\.claude\skills\wwd-review-photo-pull\scripts\make_vq7_next_up.py
**Flags for Zac:** audio not heard (cannot listen).

## 2026-10-31 wwd-run-sheet: Vision Quest 5 and 6 Edit Run Sheet v2 (in place)
**Status:** DONE
**Trigger:** wwd-director: Zac's answers (opener already in cut, logo 5.0 s confirmed, no Wrong Name Counter, tail is Zac's, schedule ep 7 next week, cams synced).
**Actions taken:** Edited md directly (build.py is now stale, do not regenerate from it). Removed opener stop, Spoiler Alert stop, tail items, Wrong Name Counter, opener/logo order question, unsynced-cam and schedule flags. Logo slot is stop 1. End card now stop 24 at 27:54, `P:\WWD Kit\Cards\Next Up - Vision Quest 7 (MP4).mp4` (verified on disk, 6.0 s). CAM stops got in/out/length. Van clip placeholder note added at 20:53 (no clip). Stops renumbered 26 to 24.
**Deliverables:** md `D:\WKP\WWD\reports\Vision-Quest-5-6-Edit-Run-Sheet.md` (copy in show folder); docx `D:\WKP Reports\Asset Placement Run Sheets\2026-10-31 - Vision Quest 5 and 6 Edit Run Sheet.docx`.
**Checks:** lint RESULT: PASS (stops 24, cross dissolves 2, designed 7 of 14, trailer clips 2, 2.5 s). Paths exist, 12 pictures none twice, no em dashes, times in order.
**Flags:** cannot hear audio or open Premiere.

### 2026-11-01 19:20 - Vision Quest eps 5 and 6 FINAL cut review pipeline
**Status:** DONE (with rights and export FLAGS for Zac)
**Trigger:** Zac: final transcript and final render are in the show folder, run wwd-review-pipeline.
**Classification:** Review
**Elapsed:** about 25 min
**Actions taken:** ffprobe final 28:09.03 (1920x1080 30 fps H.264+AAC), file size stable across two reads. Read the Premiere final transcript (612 lines, labeled Winter Wolf / KingZ, HH:MM:SS:FF). Silence map (511 gaps) and Whisper word times (5,574 words), chapters spot-checked against Whisper. AUDIO mp3 192k 1689.03 s (matches). 5 finished shorts rendered with build_short.py (44.4, 39.3, 49.3, 46.4, 40.3 s), first and last words checked with check_clip.py, frames and covers viewed. 14 chapters from transcript timecodes. Copy: marketing-director wrote title, description pieces, FB/IG V1 and V2 and 5 short captions to writing-room rules (its own report: copywriting and social-media were not launched as separate desks), wwd-director corrected short 1, 4 and V2 copy against the clips and ran the no-ai-slop rules by hand (no em dashes, handles only, no verdict; the skill file was not invoked). wwd-rights: FLAG (see below). Package md + docx built.
**Deliverables:** `D:\WKP\WWD\reports\Vision-Quest-5-6-Upload-Package.md`; `D:\WKP Reports\WWD Upload Packages\Vision Quest 5 and 6 Upload Package\2026-11-01 - Vision Quest 5 and 6 Upload Package.docx`; copies in the show folder; `AUDIO\Vision Quest Ep 5 and 6.mp3`; `shorts\clip1_tony_stark_origin`, `clip2_bones_should_break`, `clip3_my_hacks_have_hacks`, `clip4_not_your_fathers_vision`, `clip5_creepiest_scene` (.mp4 + _cover.png) in the show folder; rights note `D:\WKP\WWD\reports\Vision-Quest-5-6-Rights-Note.md`; copy working file `D:\WKP\scratch\vq56final\copy_final.md`.
**Review gate:** devils-advocate not run (standard format, no new idea).
**Flags for Zac:** title pick; 2 card destinations; release date (before Tue 11/3 or the "episode seven next week" line goes stale); opening flash 11.3 to 14.7 s has the Disney+ logo unblurred (cut it); Promo B (954 to 956 s) still shows its title text, re-crop; 3 pictures with no recorded source (top hat man 263 s, `lisa taken over.jpg` from `_unverified` 1086 s and the first 4 s of Short 5, red-arrow street frame 1265 s); picture 1 up 8.8 s; stuck tile captions "Strings..." and "This isn't goodbye, its see you later." in the video and all shorts; Next Up Vision Quest 7 card sits mid-goodbye at 27:44 to 27:50; "Kingsley and I" in the hook; listen check for trailer audio; opener/Next Up audio source and any music unnamed; tick altered-or-synthetic for the Firefly opener; calendar needs ep 7 on 11/3 and ep 8 the week after (calendar tool failed auth before); shorts reminder not set (no scheduler tool, main session to set it).

### 2026-11-05 - Godzilla Minus Zero review intake
**Status:** DONE (pictures PARTIAL)
**Trigger:** Zac sees it Thu 11-05, records Fri 11-06. Review intake, prep brief, TASKS row draft.
**Classification:** Review
**Elapsed:** about 20 min
**Actions taken:** Folder created `Raw Footage\Godzilla Minus Zero\USE\`. TMDb 403 (Cloudflare), IMDb 202 empty (WAF), no browser tool, so no stills pulled. Poster only from the Rotten Tomatoes one-sheet (675x1000), resized to `USE\1.png` 1920x1080 RGBA contain, original deleted, source list `scratch\godzilla_minus_zero_urls.txt`. Prep brief from Wikipedia and live RT page (RT critics 90% on 98, runtime 2h15m, R, wide Nov 6, audience score not available).
**Deliverables:** `D:\WKP\WWD\reports\Godzilla-Minus-Zero-Prep.md`; `D:\WKP Reports\Review Prep\2026-11-05 - Godzilla Minus Zero Prep.docx`.
**Review gate:** devils-advocate not run (standard review format).
**Flags for Zac:** CALENDAR NEEDED (record Fri 11-06 evening, release TBD). NEEDS BROWSER PULL: 17 stills via IMDb/TMDb in Chrome (main session). Metacritic 75 only from Wikipedia.

### 2026-11-07 13:10 - Godzilla Minus Zero review pipeline (PARTIAL, blocked on export)
**Status:** BLOCKED (package text DONE, audio and shorts not run)
**Trigger:** Zac: run the full wwd-review-pipeline on the final cut and its Premiere transcript.
**Classification:** Review
**Elapsed:** about 25 min
**Actions taken:** ffprobe of the "final cut" mp4: 2776.1 s (46:16), vs transcript last block 00:28:28:29. Sampled frames and a GPU Whisper pass on the mp4: countdown at start, intro clip chatter, pre-show banter, review begins about 12:30, spoiler-card take after the sign-off. It is the raw StreamYard recording, not the edit. STOPPED audio extraction and Shorts (cutting from it would be wrong). Built package text from the 640-line transcript: 2 titles, description with QUICK ANSWERS, 13 chapters (draft timeline), tags 490 chars (python-verified), 5 hashtags, 3 cards from video-inventory, end screen, post sequence with 3 time options per day type (release date unknown, Sun 11/8 and Mon 11/9 given), FB and IG posts, 6 Shorts candidate windows (not cut), flags, caption fix list. Public copy: marketing-director routed copywriting (title, description) and social-media (FB, IG), edited by marketing-director, rules applied by hand. wwd-rights ran on the stills (note in WWD\reports\Godzilla-Minus-Zero-Rights-Note.md).
**Deliverables:** `D:\WKP\WWD\reports\Godzilla-Minus-Zero-Upload-Package.md`; `D:\WKP Reports\WWD Upload Packages\Godzilla Minus Zero Upload Package\2026-11-07 - Godzilla Minus Zero Upload Package.docx`; copies (.md, .docx) in the movie folder; copy draft `WWD\reports\Godzilla-Minus-Zero-Copy-Draft.md`; rights note. No AUDIO mp3, no shorts.
**Review gate:** devils-advocate not run (standard format). Formal no-ai-slop skill pass not run (rules applied by hand, grep: zero em dashes). Owed by main session.
**Flags for Zac:** NEED THE EDIT EXPORT from Premiere (then audio, 5 Shorts, chapter re-time, card and rights check on render). Rights FAILS in USE: 10 named PNGs have no recorded source, wig clip-art picture is not from the film, dr noda pc1 and bw pc 2 are identical, three extra key-art images, a collage, (c) Toho mark on 4.png and 7.png. Release date, title pick, EP119 card swap. Garbles and on-air budget guess held out of copy. Ratings said on air, not used anywhere.

### 2026-11-07 13:10 - [wwd-vfx] Godzilla Minus Zero: logo squash Firefly prompt + sound pack
**Status:** DONE (nothing generated, nothing spent)
**Trigger:** Zac via wwd-director, two deliverables for the Godzilla Minus Zero review
**Actions taken:** Read burning logo clip (frames viewed) and Clayface docs, built black start frame, wrote 3 prompts + avoid list. Copied 47 owned sounds (incl. one derived 3-step clip) to P:\WWD Kit\Godzilla\Sounds\, ffprobed. Wrote sting sound plan and whole-video cue sheet from the cut transcript. Script make_godzilla_sound_pack.py.
**Deliverables:** D:\WKP\WWD\reports\Godzilla-Logo-Squash-Firefly-Prompt.md and Godzilla-Sound-Cue-Sheet.md; docx in D:\WKP Reports\Godzilla Minus Zero\ and \Godzilla Sound Pack\; P:\WWD Kit\Godzilla\
**Flags for Zac:** Prompts untested (credits). The mp4 in the folder is the raw 46:16 recording with a countdown, not the cut; timings come from the transcript, many marked est. No owned kaiju roar, ground crack, rimshot or mech sound (prompts written).

### 2026-11-07 13:40 - Godzilla Minus Zero Edit Run Sheet
**Status:** DONE (pictures and sting PARTIAL)
**Trigger:** Zac: build the Edit Run Sheet for Godzilla Minus Zero, per current format, with sting, sound cues, rights fixes, missing pictures, clips, Next Up note, garbles.
**Classification:** Review
**Elapsed:** about 40 min
**Actions taken:** Read STANDARDS, transcript, rights note, sound cue sheet, tags, Street Fighter and Clayface sheets. Viewed all 21 USE pictures and 9 loose files (contact sheets). Hash check (dup_check2): 1 of 21 flagged (Noda pair). IMDb 202 empty and TMDb 403 again from this agent, no browser, so the fresh pull was NOT done. wwd-clip-scout: 1 clip verified and written (dogfight, IMAX trailer, 1.1 s, muted), Ghidorah, gravity beam and first attack not offered. I drafted the sheet myself (wwd-run-sheet bench not used for the build), lint PASS: 41 stops, 18 pictures all different, 1 clip, 2 Cross Dissolves, 11 of 19 stops designed, longest hold 6 s. wwd-rights and wwd-sound launched for check lines.
**Deliverables:** `D:\WKP\WWD\reports\Godzilla-Minus-Zero-Edit-Run-Sheet.md`; `D:\WKP Reports\Asset Placement Run Sheets\2026-11-07 - Godzilla Minus Zero Edit Run Sheet.docx`; copy `USE\timeline-placements.md`; `USE\tags.md` extended; `Video Clips\GMZ_dogfight_IMAXtrailer_kw0YhiqOPFg_f1309-1335_muted.mp4`.
**Review gate:** devils-advocate not run (standard format, no new idea).
**Flags for Zac:** NEEDS CHROME PULL (missing pictures list in the sheet, main session). Next Up card: ask what comes next. Sting clip not made (Firefly credits). OK the scratch trailer download in D:\WKP\scratch\gmz\ (official channel, not pre-approved). wig dropped, 7 pictures unsourced and flagged. Claims: emperor, ships and Russia, budget guess. Sound cue sheet times differ from the transcript at spoiler card, sticker and rating foot (sheet follows the transcript).

### 2026-11-07 23:30 - Godzilla Minus Zero FINAL CUT pipeline
**Status:** DONE
**Trigger:** Zac via Jarvis: final cut landed, finish the review pipeline, new titles, copy from Copy-Final.
**Classification:** Review
**Elapsed:** several hours
**Actions taken:** 2-speaker transcript (402 lines, labels inferred); 13 chapters re-timed; AUDIO mp3 (1733.6 s); 5 finished Shorts + covers (loudnorm, QC frames, check_clip); rights frame check, Noda duplicate claim corrected; package rebuilt from marketing-director copy (no-ai-slop passed), zero em dashes.
**Deliverables:** WWD\reports\Godzilla-Minus-Zero-Upload-Package.md; movie folder package md/docx, AUDIO, shorts\ incl. Shorts Captions md/docx; D:\WKP Reports\WWD Upload Packages\Godzilla Minus Zero Upload Package\2026-11-07 - ... (final cut).docx (dated file locked by Word).
**Review gate:** devils-advocate not run (standard format).
**Flags for Zac:** loudness -24.7 LUFS / TP -2.4 not fixed (shorts about -15); about 18 s trailer footage, 5.1 s clip over 4 s rule; AI logo sting disclosure; Dr. Dune / Charles Magneto audio in Short 3; release date, title pick, card links, EP119 card swap; 10 unsourced pictures.

### 2026-11-09 18:05 - Vision Quest ep 7 review intake, edit-prep (raw-recording run sheet)
**Status:** DONE (edit-prep side), end card OPEN
**Trigger:** Zac edits Vision Quest ep 7 tonight, run the review intake, transcript plus Edit Run Sheet.
**Classification:** Review
**Elapsed:** about 15 min (transcription 3.5 min on GPU)
**Actions taken:** wwd-video-transcriber on the raw mp4 (42:55, --num-speakers 2, 739 lines); speakers mapped to the cams by loudness (Speaker 1 = KingZ, Speaker 2 = Winter Wolf), relabeled; run sheet v1 built by hand (9 stops, 2 pictures, 3 CAM, 1 sticker, 1 gag sound, logo slot, end card OPEN); lint PASS (stops 9, 0 cross dissolves, 1 of 2 picture stops designed). wwd-run-sheet bench not launched (I built it directly from the spec). devils-advocate not run (internal run sheet).
**Deliverables:** transcript `L:\Winter Wolfs Den review show\Raw Footage\Vision Quest\EP 7\Vision Quest Review EP 7_transcript.txt`; `D:\WKP\WWD\reports\Vision-Quest-7-Edit-Run-Sheet.md`; `D:\WKP Reports\Asset Placement Run Sheets\2026-11-09 - Vision Quest EP 7 Edit Run Sheet.docx`; TASKS.md row added.
**Flags for Zac:** all sheet times are RAW-recording times; cams are about 7 s shorter than the main file, sync first; end card for episode 8 does not exist (NEEDS WWD-VFX: "NEXT UP / VISION QUEST / EPISODE 8 // FINALE"); only 2 of 5 USE pictures verified (1, 2, 3 untagged, left out); main session to pull more pictures per the gap list in the sheet; raw 00:00 to 00:24 movie-quote montage unclear; opener assumed already in Zac's cut; no calendar or posting actions taken.
2026-11-10 wwd-rights: Vision Quest EP7 final export rights note written, WWD/reports/Vision-Quest-7-Rights-Note.md. Verdict FLAG.

### 2026-11-10 21:45 - Vision Quest EP 7 review pipeline (final cut)
**Status:** DONE (fixes owed by Zac before upload)
**Trigger:** Jarvis: run wwd-review-pipeline on VQ EP 7, final cut is in
**Classification:** Review
**Elapsed:** about 35 min
**Actions taken:** Copied final export (23:55.5, 1920x1080 30fps H.264/AAC, size stable) into EP 7 folder as `... FINAL export.mp4`, original left in Godzilla Minus Zero folder. Loudness measured: -22.8 LUFS, TP -1.7 dBFS (about 8.8 dB under -14); a quick loudnorm fix hit +1.1 dBFS true peak, deleted, not offered. Transcribed the export (GPU, 2 speakers, 270 lines, Guest/Unknown labels). Frame scan of export: opener 0-11.5 s, 2.7 s Disney+ footage with unblurred bug 11.5-14.2 s, logo sting to 18.4 s, 8 pictures, 3 solo cams, Spoiler Alert and Wolfie stickers, Thanks card at 23:47.8 (no Next Up ep 8 card). Audio mp3 built (1435.53 s). 5 finished shorts built (21.9/24.3/48.2/49.7/48.3 s), edge-checked, frames viewed, clip 5 captions cleaned. Copy via marketing-director (copywriting + social-media desks); script-room NOT run as separate pass (stated in package). wwd-rights note written (verdict FLAG). Package md + docx built, 14 chapters, tags 464 chars verified, 5 hashtags, 3 cards from video-inventory, post sequence with 3 time options each.
**Deliverables:** D:\WKP\WWD\reports\Vision-Quest-7-Upload-Package.md; D:\WKP Reports\WWD Upload Packages\Vision Quest 7 Upload Package\2026-11-10 - Vision Quest 7 Upload Package.docx; copies in L:\Winter Wolfs Den review show\Raw Footage\Vision Quest\EP 7\; AUDIO\Vision Quest Ep 7.mp3; shorts\clip1-5 (+covers); transcript; D:\WKP\WWD\reports\Vision-Quest-7-Rights-Note.md
**Flags for Zac:** Disney+ bug block 11.5-14.2 s (cut or blur); 3 unsourced pictures (in shadow client, the client, Rocketman); CC BY-SA Spader credit; AI disclosure; unnamed music/sound sources; song mention 4:48-4:58; stale lines 22:36-22:43 and EP120 line; loudness -22.8 LUFS; no ep 8 end card (NEEDS WWD-VFX); video-inventory not refreshed (VidIQ credits 0 until 11-11). TASKS row and 3 reminder dates for shorts (Thu 11/12 to Mon 11/16) NEEDED by main session (director has no scheduler). Devils-advocate pass not run (fast turn, same format as VQ 5-6).

### 2026-11-10 22:30 - FrostCast EP120 show prep
**Status:** DONE
**Trigger:** Jarvis: build EP120 show prep from Matt's list (recording Wed 11/11 9 PM, Veterans Day)
**Classification:** FrostCast show prep (no transcript step)
**Elapsed:** about 15 min
**Actions taken:** Read topic photo (7 topics, clear). Three fact-research agents with live web research (Gunn/Wolverine/Driver; Blade Runner 2099/monsters/Nolan; Jimmy/Veterans Day). Prep built in wwd-show-prep format with OBSERVED/SECONDARY/NOT AVAILABLE labels. Zero em dashes checked by grep. devils-advocate not run (internal prep sheet).
**Deliverables:** D:\WKP\WWD\reports\FrostCast-EP120-Show-Prep.md; D:\WKP Reports\FrostCast\2026-11-10 - FrostCast EP120 Show Prep.docx
**Flags for Zac:** Gunn news broke 11/9, recheck the morning of the show; Jimmy RT score not retrievable, Odyssey current gross unpinned; Variety/THR/CBC text blocked, headlines only. Not committed or pushed. Not sent to Matt.

2026-11-10 EP120 prep revised in place: Matt out, panel is KingZ and Oracle. Angles rebalanced, confirm lists redone, docx regenerated. Not committed.

2026-11-10 EP120 prep revised in place: Matt out, panel is KingZ and Oracle. Angles rebalanced, confirm lists redone, docx regenerated. Not committed.

### 2026-11-11 22:40 - FrostCast EP 120 transcript, chapters, audio cut
**Status:** DONE (steps 1 to 5; Messenger send left for main session)
**Trigger:** Jarvis: run FrostCast Transcription Workflow steps 1 to 5 for EP 120, Zac and Gabby only, --num-speakers 2
**Classification:** FrostCast
**Elapsed:** about 25 min (audio extract 3 s, transcribe plus diarize 5.5 min on GPU)
**Actions taken:** Confirmed mp4 size stable (2,800,804,177 bytes, unchanged over 6+ min). Extracted 16 kHz mono wav (runtime 01:20:31). Ran transcribe.py detached, --num-speakers 2, default voiceprints, map-seconds 60, threshold 0.50. Confidence: SPEAKER_00 -> Gabby/Oracle 0.73, SPEAKER_01 -> Zac/KingZ 0.82. Output 979 lines (Zac 716, Gabby 262, Guest/Unknown 1). Read the full transcript for spot-check and chapters. wwd-frostcast-chapters rules: 12 chapters. wwd-audio-cut: computed finished runtime 62:37, 15 cuts, cold open 00:24:53 to 00:25:11.
**Spot-check:** Zac and Gabby labels hold in the first minutes and across the show by context. Wrong: Winter Wolf's phone-in cameos at 00:04:11 to 00:04:32 and 01:04:01 to 01:05:19 are labeled Zac (forced 2-speaker), intro montage and trailer audio labeled as hosts. Not audio-verified. Garbles: "Roland Thames" 00:01:02, "Latchman" 00:09:42.
**Poll in transcript:** introduced 00:40:46 (Full Metal Jacket, Platoon, Patton, American Sniper), vote call 00:41:23, "poll never went live" glitch 00:43:13, results 01:12:46 to 01:13:21 (Patton 0%, Platoon 14%, American Sniper and Full Metal Jacket 43% each).
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 120\James Gunn is James GONE _ FrostCast Episode 120_transcript.txt; same folder FrostCast Episode 120 - Chapters.txt; L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 120 2026-11-11.md; scratch D:\WKP\scratch\ep120\
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (path above), main session sends. Opus Clip not touched. Finished runtime is computed, no audio rendered. Run clearance or fact-research before using real-person claims (The Rock, Imitation Game) in copy.

### 2026-11-11 23:30 - EP 120 chapters and audio cut re-run (Jarvis steps 4 and 5)
**Status:** DONE
**Trigger:** Jarvis: chapters to EP120-chapters.txt, audio cut doc, poll timecode, human-check list. Transcript done, no re-run.
**Classification:** FrostCast
**Actions taken:** Read all 979 lines. Ran wwd-frostcast-chapters rules: 13 chapters, saved EP120-chapters.txt. Found the 22:40 run already wrote FrostCast ep 120 2026-11-11.md (15 cuts, 62:37, cold open 00:24:53 to 00:25:11) and an older 12-chapter file; built an independent cut list (14 cuts, about 64:13, cold open 02:32 to 02:48), compared, kept the existing audio cut (consistent math, better cold open, trailer cut), did not overwrite. Appended a human-check list to it. No send, no post.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 120\EP120-chapters.txt; L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 120 2026-11-11.md (addendum appended)
**Flags for Zac:** Two chapter files now exist in EP 120 (older "FrostCast Episode 120 - Chapters.txt", 12 entries, and EP120-chapters.txt, 13 entries). Pick one. Messenger send of transcript still open from the 22:40 entry. Finished runtime is computed, not rendered.

### 2026-11-11 - EP120 shorts scheduling dry run
**Status:** DONE (dry run only, nothing scheduled)
**Trigger:** Jarvis, CLAUDE.md step 7 for FrostCast EP 120, Opus project P3111203h4MR
**Classification:** FrostCast
**Actions taken:** read 42 Opus clips against transcript; picked 18; script-room (copywriting, originality, clearance) then marketing-director; no-ai-slop done as a manual read by wwd-director (skill not callable here); dropped 5 clips; dry run of schedule_week.py with --start 2026-11-12, no --go.
**Deliverables:** D:\WKP\WWD\opusclip\EP120-approved-copy.json, D:\WKP\WWD\opusclip\plan-P3111203h4MR.csv
**Flags for Zac:** fact-check file D:\WKP\research\wwd\2026-11-11-ep120-fact-check.md did not exist when run; clip audio items need a listen; see report.

### 2026-11-12 03:30 - EP 120 shorts redo (locked cadence, plan mode)
**Status:** DONE (dry run only, nothing scheduled)
**Trigger:** Jarvis: redo EP 120 shorts schedule on Zac's 2026-11-11 cadence, pool to 23-28 clips
**Classification:** FrostCast (shorts)
**Actions taken:** re-vetted 24 skipped Opus clips against the EP 120 fact table, transcript and Wikipedia checks (Bond stunt, Mr. Sinister, Stewart 80 films, Hawkgirl, Black Adam cast); brought back 8 (pool 18 to 26); copy via marketing-director then script-room, no-ai-slop applied by a general-purpose agent (no Skill tool), clearance and originality read inline by script-room, fixes merged; fixed puaU6xXOnG copy (described audio not in the clip); backed up schedule_week.py and EP120-approved-copy.json; added --plan-csv mode; dry run, no --go.
**Deliverables:** D:\WKP\WWD\opusclip\plan-P3111203h4MR-v2.csv (59 posts), plan-input-P3111203h4MR-v2.csv, EP120-approved-copy.json (26 clips), schedule_week.py (+ .orig-2026-11-11), EP120-approved-copy.json.orig-2026-11-12
**Flags for Zac:** Zac says go before any --go. No opusclip trim tool available, so no trims were made. devils-advocate verdict not run (no new format, only more clips).

### 2026-11-12 - EP 120 chain closed (added by Jarvis relay of Zac's confirmation)
**Status:** DONE
Opus Clip shorts for EP 120 are scheduled on Zac's go (59 posts, log `WWD\opusclip\schedule-log\P3111203h4MR.json`). Matt received the EP 120 transcript. Nothing from the EP 120 chain remains open in this log except Zac's spot-check of one scheduled post in Opus before Thu 6 PM and the two-chapter-file pick (older "FrostCast Episode 120 - Chapters.txt" vs EP120-chapters.txt). Earlier entries in this log that say "Messenger send left for main session" or "dry run only, nothing scheduled" are superseded by this entry.

### 2026-11-17 - Vision Quest EP 8 (finale "Forever") picture and clip pull
**Status:** DONE (pictures and placements), run sheet not requested
**Trigger:** Zac: picture and video pull for EP 8 from the first transcript, placement list, no posting or spending
**Classification:** Review (transcript supplied, not transcribed)
**Elapsed:** about 25 min wall (wwd-pictures the long pole)
**Actions taken:** wwd-pictures: 29 numbered 1920x1080 RGBA PNGs in USE, 6 held in USE\_unverified, tags and placements written. wwd-clip-scout: checked the two premiere-era trailers on disk by frames, no verified match, recommends no clips.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Vision Quest\Vision Quest ep 8\USE\ (29 PNGs, pictures-tags.md, timeline-placements.md); D:\WKP\WWD\reports\Vision-Quest-8-Clip-Scout.md; URL list D:\WKP\scratch\vq8_ep8_urls.txt
**Flags for Zac:** IMDb blocked, no per-actor galleries, 11 pictures are CONTEXT not caption-verified (see tags; wwd-pictures check line received: 29 distinct, no twins by dHash and correlation, 2 ep 7 repeats swapped out); Lisa, Vision-as-waiter, Edith lines have no picture; optional pre-finale teaser download for a clip; no devils-advocate or rights pass run (no clips, run sheet not built).

### 2026-11-17 - Vision Quest EP 8 (finale) sound cue plan (wwd-sound)
**Status:** DONE (plan only, audio not heard)
**Trigger:** wwd-director handoff, sound cues for the EP 8 Edit Run Sheet
**Actions taken:** read STANDARDS.md and transcript; 5 gag cues, 2 deliberate no-cue calls on heavy or dark lines, 8 transition-sound candidates (paths verified with ls); ffmpeg ebur128 on the opener and end card MP4s.
**Measured:** opener -16.5 LUFS, LRA 9.6, true peak -0.2 dBFS (11.5 s); end card -17.7 LUFS, LRA 9.1, true peak -2.6 dBFS (12.0 s).
**Deliverables:** none on disk, table returned to wwd-director.
**Flags for Zac:** opener peaks -0.2 dBFS, check the export true peak; sound picks are by file name, not heard.

### 2026-11-17 - [wwd-vfx] Vision Quest EP 8 (finale) kit check for the Edit Run Sheet
**Status:** DONE (check only, no new kit built, no credits)
**Trigger:** wwd-director handoff: end card check, applicable kit pieces, Modern transitions list for S01E08 "Forever"
**Actions taken:** ffprobe on 19 kit files (Cards, Vision Quest, Stickers, Transitions), all exist; pulled and looked at End Card - Vision Quest Finale (MP4) at 0.5 s, 6 s, 11.8 s and Next Up - Vision Quest 8 Finale (MP4) at 0.3 s, 3 s, 5.8 s; alpha composites of Spoiler Alert, AI Tag - EDITH, Recommend Watch on grey. Read the full transcript and the VQ 1-2, 3-4, 5-6, 7 run sheets. Result: end card = End Card - Vision Quest Finale (MP4) 12.0 s; Next Up - Vision Quest 8 Finale (MP4) is the EP 7 end card (wrong here); Spoiler Alert at 02:28 and 18:45; Recommend Watch at about 23:32 to 23:53; no Wrong Name Counter; AI tags optional (Edith at 17:05).
**Deliverables:** none on disk beyond frames in D:\WKP\scratch\vq8kit\; table returned to wwd-director
**Flags for Zac:** opener (11.5 s) in his cut or not is unknown, same as EP 7; whether the post-goodbye tail exists is unknown; audio not heard; transcript has machine name errors (Terry Metallic, Jakarta, Tron).

### 2026-11-17 - [wwd-pictures] Vision Quest EP 8 gap fill (30 and 31) and dup re-check
**Status:** DONE, partial gap coverage (2 of 8 priority lines filled)
**Trigger:** wwd-director handoff: fill no-picture lines from this title, promote verifiable _unverified items, rerun dup check incl. EP 7 USE
**Actions taken:** fetched press pages (telltaletv, gizmodo, bamsmackpow, butwhytho, fangirlish, readysteadycut, hellomagazine, serienjunkies, scifi-universe, comicbookmovie) for image URLs with captions or alt text; downloaded and viewed two Edith candidates; resized 30 with resize_broll.py; promoted U1 to 31 on But Why Tho alt text; dup_check3.py over EP 8 USE plus EP 7 USE; looked at contact sheets of both folders and a side-by-side of #5 vs EP 7 "in shadow client".
**Deliverables:** USE\30 edith hugging vision.png, USE\31 virgil horton at the dinner table.png; pictures-tags.md and timeline-placements.md updated (31 placements, fit table rows added, gaps list updated).
**Flags:** #5 and EP 7 "in shadow client.png" are two frames of the same Client-in-the-park scene (hash did not flag, eye did), director's call. Edith picture is an embrace, not the Paladin talk-down. Lisa, waiter, Ultron dispatched, slit, drone set, unicorn plane, Jocasta memory stick: no captioned source found, left as spoken only. IMDb not retried.

### 2026-11-17 - [wwd-run-sheet] Vision Quest EP 8 (finale "Forever") Edit Run Sheet v1
**Status:** DONE (lint PASS, audio not heard, Premiere not opened)
**Trigger:** wwd-director handoff: build the EP 8 Edit Run Sheet from the edited-cut transcript (27:57, 164 blocks), 31 USE pictures, kit and sound reports
**Actions taken:** read STANDARDS, WWD CLAUDE, EP 7 and EP 5-6 sheets, tags and placements, premiere-transitions; re-estimated every picture start from word position (search words grepped once each); built 42 stops (31 picture, 4 CAM, 3 sticker, 2 sound only, opener, end card); 15 of 31 picture stops designed, Cross Dissolve 2, no repeated neighbors; moved picture 7 earlier to clear the KingZ cam; no CAM overlaps a picture hold; lint regex widened to accept real USE file names like `USE\01 poster.png` (lint_run_sheet.py); docx made with md_to_docx.py.
**Deliverables:** D:\WKP\WWD\reports\Vision-Quest-8-Edit-Run-Sheet.md; D:\WKP Reports\Asset Placement Run Sheets\2026-11-17 - Vision Quest EP 8 Edit Run Sheet.docx
**Flags for Zac:** opener in cut or not; cams not synced; tail after 27:57 unknown; end card FrostCast line to confirm; picture 5 near-twin of EP 7; spoiler and sticker .mov playback untested; sound picks not auditioned.

### 2026-11-17 - [wwd-rights] Vision Quest EP 8 rights note
**Status:** DONE (risk flag, not legal advice)
**Trigger:** wwd-director handoff: fair use and clearance check before the upload package
**Actions taken:** read STANDARDS, run sheet (42 stops), pictures-tags (31 rows), kit and Sounds folders, media-map, p-drive index; searched P:\Sounds for license files (found only 3 in unused folders); fetched the Commons page for Gage Skidmore's photo (CC BY-SA 2.0 confirmed).
**Deliverables:** D:\WKP\WWD\reports\Vision-Quest-8-Rights-Note.md
**Flags:** unrecorded source pages on #14, 20, 21, 23, 24, 27 (and #1); #28 Disney+ watermark; Audioblocks-style mp3s have no license file, plan not verified; Firefly opener needs AI disclosure decision; CC BY-SA credit required in description; share-alike reach is an attorney question. Not opened: kit video files, Premiere, audio.

### 2026-11-17 19:00 - Vision Quest EP 8 (finale) Edit Run Sheet, picture and video pull finished
**Status:** DONE (rights flags and open items for Zac below)
**Trigger:** Jarvis, from Zac's 2026-11-16 sleep-work doc: first transcript for EP 8, picture and video pull, build the run sheet
**Classification:** Review (Premiere transcript supplied, NOT transcribed)
**Elapsed:** about 40 min wall
**Transcript status:** `Vision Quest .txt` in the ep 8 folder is Zac's Premiere transcript of his EDITED CUT (27:57, 164 blocks, 2 speakers, Speaker 1 = Winter Wolf, 2 = KingZ, one Speaker 3 block at 05:19 is a blip). The mass recording (Vision Quest and Maybe AKT.mp4, 6452.7 s) was not transcribed, per the rule never to transcribe or build from a raw recording. So no new chapter timecodes were made. Where the cut sits in the mass recording is not known (needs transcription or Zac's sequence); sheet times are CUT times.
**Actions taken:** wwd-pictures gap fill (added 30 edith hugging vision, 31 virgil horton at the dinner table, 31 distinct, dup check 55 images flagged 1 false positive); wwd-vfx kit check (end card verified by frames, opener, Spoiler Alert x2, Recommend Watch, Next Up 8 Finale card is EP 7's and not used); wwd-sound cue plan (4 gag cues, 8 transition sounds, opener -16.5 LUFS/-0.2 dBTP, end card -17.7 LUFS/-2.6 dBTP measured); wwd-run-sheet built the sheet; I ran lint again (PASS) and proofread (fixed one garbled Gaps line, checked 6 CAM and block times against the transcript); wwd-rights note. devils-advocate not run (no new format, internal editing doc).
**Deliverables:** D:\WKP\WWD\reports\Vision-Quest-8-Edit-Run-Sheet.md (42 stops: 31 picture, 4 CAM, 3 sticker, 2 sound only, 1 opener, 1 end card); D:\WKP Reports\Asset Placement Run Sheets\2026-11-17 - Vision Quest EP 8 Edit Run Sheet.docx; USE folder (31 PNGs, pictures-tags.md, timeline-placements.md); D:\WKP\WWD\reports\Vision-Quest-8-Rights-Note.md. Lint line: stops 42 | cross dissolves 2 | stops with a designed transition 15 of 31 | trailer clips 0. RESULT: PASS.
**Flags for Zac:** opener in the cut or not; cams not synced (both about 6.5 s short of the main recording); tail after 27:57?; confirm FrostCast line on the end card; picture 5 near-twin of EP 7's client frame (kept); rights: pictures 14, 20, 21, 23, 24, 27 no source page, 28 Disney+ mark, audioblocks-style sounds license unconfirmed, Firefly opener AI label; CC BY-SA credit for Olsen photo in the description. No trailer clip (rune-room teaser optional, needs Zac's download). TASKS.md row still says the end card does not exist (it does, made 2026-11-15); not edited by me.

### 2026-11-17 22:45 - FrostCast EP 121 Show Prep
**Status:** DONE (internal prep doc, no post, spend, message, commit or push)
**Trigger:** Jarvis: build EP 121 show prep from the topic-list picture, wwd-show-prep spec
**Classification:** FrostCast show prep
**Elapsed:** about 15 min
**Actions taken:** read the picture and EP 120 prep; three fact-research pulls (A: Snyderverse/Bond/GTA 6/Doomsday, B: streaming/Hunger Games/box office/time travel, C: Nolan vs Feige and DC, added after Zac's correction that the carryover Nolan line is a topic); wrote the md (topics 1 to 9 plus 5A), slop check clean, docx made with md_to_docx.py. devils-advocate and qa-director not run (internal doc, time).
**Deliverables:** D:\WKP\WWD\reports\FrostCast-EP121-Show-Prep.md; D:\WKP Reports\FrostCast\2026-11-18 - FrostCast EP121 Show Prep.docx; research in D:\WKP\scratch\ep121\ (factsA, B, C)
**Flags for Zac:** GTA 6 NOT out until Thu 11/19; Doomsday runtime unofficial; box office is Sunday estimates; line 1 reading doubtful; Guardian, Sky, BBC, Variety Bond pages not opened (Amazon page was).

### 2026-11-18 07:30 - Vision Quest EP 8 upload package final and five Shorts built
**Status:** DONE (QA recheck pending at time of writing, see qa report)
**Trigger:** Zac: "video is in its folder for the short run and what else you do to it" (after the EP 8 upload package job and rate limit resume)
**Classification:** Review (Vision Quest EP 8 finale, transcript supplied)
**Elapsed:** about 25 min for the shorts build and package rebuild after the resume
**Actions taken:** (1) Found build.py had read the OLD shorts copy because of a `\v` path bug; fixed the path, rebuilt the md from vq8-shorts-final.md, removed a stray control character, slop_check exit 0, no em dashes. (2) Rebuilt the package docx to the reports folder, copied docx and md to the episode folder. (3) shorts-factory: analyze (484 silence gaps), word_times (5,295 words, GPU), five clips rendered with CPU libx264 (the script's own path), contact sheets viewed, check_clip heads and tails read, loudness measured. (4) AUDIO mp3 192k 1666.90 s. (5) Shorts titles and captions md and docx. (6) qa-director recheck launched.
**Deliverables:** `L:\Winter Wolfs Den review show\Raw Footage\Vision Quest\Vision Quest ep 8\shorts\clip1..5 .mp4 and _cover.png`; `...\AUDIO\Vision Quest Ep 8.mp3`; `D:\WKP\WWD\reports\Vision-Quest-8-Upload-Package.md`; `D:\WKP Reports\WWD Upload Packages\Vision Quest 8 Upload Package\2026-11-18 - Vision Quest 8 Upload Package.docx` and `... Shorts Titles and Captions.docx`; `D:\WKP\WWD\reports\Vision-Quest-8-Shorts-Titles-and-Captions.md`.
**Flags for Zac:** Short 2 captions omit two garbled phrases (about 02:23 to 02:28), Zac to say the words; Short 1 starts at 00:14.8 not 00:00 and is 23 s; Short 5 trimmed to 24.85 s to keep the how-Vision-wins lines out; Shorts 3 and 4 carry mild profanity; cadence of 4 to 5 FB/IG posts a day cannot be met from five shorts; nothing scheduled or posted.

### 2026-11-18 07:35 - Vision Quest EP 8 QA recheck fixes
**Status:** DONE
**Trigger:** coordinator: fix the qa-director PASS WITH NOTES items, run the marketing judgment pass
**Classification:** Review
**Elapsed:** about 15 min
**Actions taken:** qa-director recheck = PASS WITH NOTES (both 2026-11-17 blockers cleared). Fixed: Short 1 caption "dude" removed; Short 4 dead-air "it was" caption removed (clip itself still ends on "Same thing"); post order now 1,2,3,5,4 (Short 4 heavier after the Short 5 trim); Short 5 copy names Winter Wolf only; Short 2 caption gaps filled after a prompted large-v3 re-listen ("the other good one ... Ultron, be good"); package md and both docx rebuilt, slop_check exit 0, no em dashes. marketing-director judgment pass ran (it read a file mid-rewrite, its listed errors were the ones already fixed).
**Deliverables:** same paths as the 07:30 entry; qa recheck at `D:\WKP\logs\qa\2026-11-17-vision-quest-8-upload-package.md` lines 40 to 89.
**Flags for Zac:** listen at about 02:23 to 02:30 (Short 2 words), about 05:55 ("Ultra Vision" vs "Ultron Vision", Short 5); poster with Disney+ logo shows for a few seconds inside Short 1, comes from the final cut, wwd-rights not rerun; short covers need their own rights check; nothing scheduled or posted.

### 2026-11-18 23:10 - FrostCast EP 121 transcript, chapters, audio cut, fact check
**Status:** DONE except Messenger send (no browser tool in this session)
**Trigger:** Jarvis: run the FrostCast Transcription Workflow for EP 121, steps 1 to 6
**Classification:** FrostCast raw, full work up
**Elapsed:** about 25 min wall (transcribe 10 min on GPU)
**Actions taken:** (1) ffmpeg wav (5668.35 s), transcribe.py detached on GPU, --num-speakers 3, batch 8. Clusters: SPEAKER_00 unmapped (0.06, the cold-open clip audio, 10 stray lines), SPEAKER_01 Zac 0.71, SPEAKER_02 Matt 0.83. Gabby/Oracle is off mic (chat helper, thanked at 01:30:49), so effectively a two-speaker show. (2) 14 chapters, every timestamp checked against a transcript line. (3) fact-research on 17 claim groups (factsT.md). (4) Audio cut: 38 cuts, finished about 60:17, cold open 00:07:05 to 00:07:30, 5 on-screen captions. (5) Messenger NOT sent: no claude-in-chrome tools here. (6) Opus prep only: OPUS_API_KEY is set, no project ID yet.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 121\The name_s Edwa-- er Bond _ Snyderverse 2_0 _ FrostCast Episode _121_transcript.txt (1,677 lines); same folder EP121-chapters.txt; L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 121 2026-11-18.md; D:\WKP Reports\FrostCast\2026-11-18 - FrostCast EP121 Audio Cut.docx; D:\WKP\scratch\ep121\factsT.md
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (main session runs it, path above). Uncut video still carries 13 wrong or unverified claims (list in the audio cut doc and report), needs pinned comment from writing room. Shorts: Zac uploads to Opus Clip and gives project ID.
| 2026-11-19 | wwd-rights: A Knight's Tale rights note written, 0 HIGH, 4 MEDIUM, attorney question WWD-2026-11-19-01 queued |
2026-11-19 wwd-clip-scout: AKT re-cut done. 5 clips, shortest 6.38 s, longest 8.01 s, total 35.08 s, each inside one shot (frames checked), muted, none back to back. Clips 2 and 4 swapped to longer shots. No new downloads.

### 2026-11-19 21:25 - A Knight's Tale first-watch review: pictures, clips, Edit Run Sheet
**Status:** DONE (internal editing doc; no post, spend, credits or git push)
**Trigger:** Jarvis for Zac: pictures, trailer/clip footage and Edit Run Sheet for A Knight's Tale (2001) first watch, transcript of his 36:37 edited cut
**Classification:** Review (Hasn't Seen It / first watch), transcript supplied
**Elapsed:** about 46 min (20:39 to 21:25)
**Actions taken:** wwd-pictures: 32 in USE (1 poster, 19 stills, 5 cast/press, 3 BTS, 4 other-title named refs), dup check 0 flagged (min dHash 19), 27 MATCH 5 PARTIAL, IMDb not available (bot wall), Step 7.5 delete of _src denied by permission classifier. wwd-clip-scout: 5 Movieclips clips, then re-cut to Zac's new 6 to 12 s rule (coordinator relay): 6.67, 8.01, 6.38, 7.17, 6.84 s = 35.08 s, muted, one shot each. wwd-sound: 7 gag cues, 16 transition pairings, paths checked; intro/outro music file not found. wwd-rights: note written then revised, HIGH 0, MEDIUM 4 (clips upper end), all 13 Rotten Tomatoes stills carry a Columbia line, attorney question WWD-2026-11-19-01 queued (logo-bar blackout). fact-research: Colville is Prince Edward (Winter Wolf right), filmed 2000 not 1999, $244M line wrong, BOM $117.6M ww vs The Numbers $100.6M. wwd-run-sheet: v1 then v1.1 in place, 49 stops. I reran lint (PASS, trailer clips 5 (34.8s), lint counts out exclusive), grep 0 em dashes, no picture filename twice, both docx copies 61,152 bytes, spot-viewed poster and pictures 24 and 27, ffprobe on 5 clips (video only). wwd-run-sheet edited lint_run_sheet.py clip caps to the new rule (over 12 s FAIL, under 6 s WARN, no total cap). devils-advocate not run (internal editing doc, no new format).
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\A Knights tale\USE\ (32 PNG, pictures-tags.md, timeline-placements.md); ...\A Knights tale\clips\ (AKT-clip-1..5, Premiere Ready\, source\ 6 files 251 MB, clip-list.md); D:\WKP\WWD\reports\A-Knights-Tale-Edit-Run-Sheet.md; D:\WKP Reports\Asset Placement Run Sheets\2026-11-19 - A Knights Tale Edit Run Sheet.docx (+ copy in movie folder); D:\WKP\WWD\reports\A-Knights-Tale-Rights-Note.md; D:\WKP\scratch\akt\facts.md, sound-plan.md
**Flags for Zac:** delete ...\A Knights tale\_src\ (22.8 MB originals, URL list kept at scratch\a-knights-tale_urls.txt; agent delete was denied, not retried); intro/outro music file and end card/Next Up not on disk; Spoiler Alert placement is a marker; cams in Raw\ need sync; on-air errors (Colville, 1999, $244M, "Heelan", "Shannon Lord", runtime "hour and 29") cut, keep or correct; picture 29 CC BY credit line and film-material line for the description; WWD-2026-11-19-01 attorney question; clip 4 is a looser fit (drop first); RT stills are 432x288 and soft; editor cues still in the transcript (06:32, 29:54 to 30:24) shift later times.

### 2026-11-19 - music: A Knight's Tale stomp and clap intro and outro, ElevenLabs prompts
**Status:** DONE (prompts only, nothing generated, no credits)
**Trigger:** Jarvis for Zac: ElevenLabs Music prompts for a stomp and clap crowd anthem that nods to the film's opening song without copying it; then Zac: intro and outro for the A Knight's Tale review
**Actions taken:** fetched ElevenLabs compose API, music overview, best practices and music terms (dated 09 October 2026); tempo and key of the original from SongBPM/AcousticBrainz/Karaoke-Version (sources conflict on key); read WWD STANDARDS levels and the AKT run sheet music stops; measured rock-the-crowd.mp3 (-7.4 LUFS, +1.1 dBTP, 175.8 s). Connector tools not exposed to this agent.
**Deliverables:** D:\WKP\reports\music-stomp-clap-prompt-2026-11-19.md
**Flags for Zac:** WWD-2026-11-19-02 (generation spend and plan tier); ear-check every take against the original before use; P:\WWD Kit\A Knights Tale\Sounds\ does not exist yet.

### 2026-11-19 - [wwd-vfx] A Knight's Tale end card and Next Up cards
**Status:** DONE
**Trigger:** Jarvis readiness pass, free local tools only.
**Actions taken:** Built tournament herald board look (cyan/white/gold check strips, banner tiles) with script make_akt_cards.py; end card matches VQ tile and ring layout; Next Up built for Percy Jackson S3 E1 (low confidence, hosts name no next title) and a generic version.
**Deliverables:** P:\WWD Kit\Cards\End Card - A Knights Tale (.mov, (MP4).mp4, .png); Next Up - Percy Jackson Season 3 and Next Up - Next Review (.mov and (MP4).mp4)
**Flags for Zac:** next title not confirmed; audio not heard; tile alignment needs a check in YouTube Studio.

### 2026-11-21 13:40 - A Knight's Tale upload package from the FINAL transcript (mp4 staged)
**Status:** DONE for the package, QUEUED for everything that needs the mp4 (no spend, no post, no git push, no Drive copy)
**Trigger:** Zac via Jarvis: build the upload document set from `A knights Tale final.txt` now, wait on the render for the rest
**Classification:** Review (first watch), final transcript supplied
**Elapsed:** about 17 min wall (13:23 to 13:40 clock)
**Actions taken:** read SOP-WWD-Review-Workflow, lessons, WWD CLAUDE.md, STANDARDS, final transcript (816 lines, 204 blocks), run sheet header, rights note, facts, Godzilla package (model). marketing-director ran the copy gates (copywriting, social-media, graphic-design, slop_check exit 0 on all, one hedge fixed). wwd-rights revised the rights note for the final cut (HIGH 0, MEDIUM 6). fact-research added final-cut claims to facts.md. I built chapters (14, each start checked against a transcript block by script), tags (460 chars, Python len), cards (3, all in inventory, all before 3:00), end screen, post sequence with 3 time options, shorts shortlist, flags. slop_check on the package exit 0 after one hedge fix, zero em or en dashes, docx rebuilt and read back. mp4: watcher saw size static from 13:31, ffprobe returned Permission denied (Premiere lock), so not probed or copied, shorts and audio NOT run.
**Deliverables:** D:\WKP\WWD\reports\A-Knights-Tale-Upload-Package.md; D:\WKP Reports\WWD Upload Packages\A Knights Tale Upload Package\2026-11-21 - A Knights Tale Upload Package.docx; copy in L:\Winter Wolfs Den review show\Raw Footage\A Knights tale\; D:\WKP\WWD\reports\A-Knights-Tale-Copy-Final.md; A-Knights-Tale-Rights-Note.md (revised); D:\WKP\scratch\akt\facts.md
**Flags for Zac:** say when the export finishes (steps staged in package Section 8); chapters and cards are transcript-based, recheck against the export; confirm intro video and sting tools (Veo, Firefly, ElevenLabs) and plan; 14 loose mp3s, 2 audioblocks files, 1 loose wav, Main Channel Theme have no license record; release date; inventory is stale (swap card 3 to newest FrostCast, verify tiles); on-air errors and the 00:29:46 patch (decide leave, trim or pin a correction, writing room first); pin and posting are Zac's. devils-advocate not run (standard format).

### 2026-11-21 15:30 - A Knight's Tale post-export steps (AUDIO, 5 Shorts, loudness, rights, board)
**Status:** DONE (Shorts copy doc: see agent-runs row, built by marketing-director)
**Trigger:** Zac said A Knight's Tale is live and posts scheduled, export finished
**Classification:** Review
**Elapsed:** about 25 min
**Actions taken:** ffprobe opens (1920x1080 30 fps h264/aac, 36:36.7). AUDIO mp3 192k 2196.67 s. ebur128 -21.9 LUFS, true peak +0.1 dBFS, no black or freeze at tail. build_short analyze (639 gaps) and word_times; 5 shorts rendered (31, 47.5, 49, 69.5, 28.7 s), head silence 0.05 to 0.11, first and last words checked with check_clip, 15 frames and 5 covers viewed. Rights re-check appended to the rights note. VIDEO-LIBRARY md and csv and PROJECT-BOARD updated. Nothing scheduled, posted, spent, pushed or copied to Drive.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\A Knights tale\AUDIO\A Knights Tale.mp3; ...\shorts\clip1 to clip5 (.mp4 plus _cover.png); WWD\reports\A-Knights-Tale-Shorts-Copy.md; rights note appended
**Flags for Zac:** loudness is 7.9 LU under -14 and peaks over 0 dBFS (live already); ear-check clip 5 caption "RE-BARE ASS" (Whisper reading, Premiere says "rebirth"); clip 1 hook uses "legit" and covers use Columbia stills with baked-in copyright lines (clip 1 and 4); YouTube altered-content box state NOT KNOWN; YouTube ID NOT KNOWN; Shorts scheduling plan still needs Zac's go.

### 2026-11-22 20:30 - [wwd-vfx] Leveling job
**Status:** DONE
**Trigger:** SOP-Agent-Leveling wave 1 launch (SOP\leveling\wwd-vfx.md)
**Actions taken:** craft brief (6 retrieved sources), gap audit, drill 1 built and graded PASS 6 of 7 (qa-director), 4 pre-flight checklists, failure entries opened. $0, 0 credits.
**Deliverables:** D:\WKP\memory\agents\briefs\wwd-vfx-craft-brief.md and wwd-vfx-gap-audit.md; D:\WKP\SOP\leveling\drills\wwd-vfx-drill-1*.md; D:\WKP\SOP\leveling\preflight\wwd-vfx-*.md; D:\WKP\memory\agents\failures\wwd-vfx.md
**Flags for Zac:** Vision Quest finale end card has a title on a zone label (v2 offered, not built); audio never heard.

### 2026-11-23 07:30 - [wwd-pictures] Percy Jackson S3 eps 1 and 2 initial picture pull
**Status:** DONE for the pull, Step 8 placement PENDING (no transcript)
**Trigger:** wwd-director handoff, SOP-WWD-Review-Workflow steps 0 and 2b
**Actions taken:** Disney+ press kit pull (captioned), TMDb S3 stills cross-check, dup check, 19 PNGs to USE, tags, urls, report. No spend, no post, no push.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson Season 3\EP 1 and 2\USE\ (19 PNG plus pictures-tags.md); D:\WKP\WWD\reports\Percy-Jackson-S3-E1-2-Picture-Pull.md; D:\WKP\scratch\percy-s3-e1-2_urls.txt; picture_dup_check.py in the photo-pull skill scripts
**Flags:** title is The Titan's Curse not Sea of Monsters; IMDb blocked; no Atlas, Chiron, Clarisse, Mr. D, Young Annabeth pictures; Luke still has no confirmed episode; scratch originals in D:\WKP\scratch\percy-s3\ not deleted because the delete was denied by the permission system (Jarvis may clear that folder).

### 2026-11-23 - Percy Jackson S3 Eps 1 and 2 initial pull
**Status:** DONE (initial pull; transcript steps QUEUED)
**Trigger:** Zac: initial pull of stills and clips before the transcript
**Classification:** Review (intake pull)
**Actions taken:** wwd-pictures: 19 PNG in USE (1 poster, 18 stills), check line passed. wwd-clip-scout: 4 official Disney+ videos, 5 clips 36.59 s, frame-verified. Title corrected: S3 is The Titan's Curse, not Sea of Monsters.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E1-2-Initial-Pull-Report.md, D:\WKP Reports\WWD Pull Reports\2026-11-23 - Percy Jackson S3 Eps 1 and 2 Initial Pull Report.docx
**Flags for Zac:** BLOCKED: IMDb/TMDb API/Fandom/TV Insider walls; scratch delete denied (D:\WKP\scratch\percy-s3\). Disney+ corner marks on all clips (wwd-rights). Transcript needed for the rest. No calendar events requested. fact-research to confirm the title before the package.

### 2026-11-23 - Percy Jackson S3 Eps 1 and 2 picture fit and timeline placements (step 4)
**Status:** DONE (placements built; Atlas, S3 Oracle, sea cow, Young Annabeth still missing)
**Trigger:** wwd-director handoff after Zac's edited-cut transcript (31:58)
**Actions taken:** wwd-pictures read all 972 lines, pulled 10 gap fills from the Disney press kit (S1 guest-star gallery for Chiron, Clarisse, Mr. D, Hermes, Hades, Ares, Zeus, Poseidon, Luke; S3 Artemis portrait), converted to 1920x1080 RGBA, tags extended, dup check 406 pairs no twins, built 29 placements plus 5 CAM stops. No spend, no post, no push.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson\Season 3\EP 1 and 2\USE\ (29 PNG, pictures-tags.md, timeline-placements.md); D:\WKP\WWD\reports\Percy-Jackson-S3-E1-2-Picture-Fit.md
**Flags:** S1 stills stand in for S3 characters (director may strike); poster held 7 s of a 14 s intro; in-times are estimates; JARVIS BROWSER PULL LIST at the end of the report (Atlas, Oracle, sea cow, Young Annabeth, S3 frames); delete of 10 raw jpgs in D:\WKP\scratch\percy-s3b\raw\ was denied by the permission layer, Jarvis may clear it; wwd-rights to log Disney press-kit images.

### 2026-11-23 - Percy Jackson S3 Eps 1 and 2 Edit Run Sheet v1 (step 4, wwd-run-sheet)
**Status:** DONE, lint PASS, waiting on wwd-director proofread
**Trigger:** wwd-director handoff, Zac's edited-cut transcript (ends 00:31:58:05)
**Actions taken:** built the sheet from the transcript stamps (30 fps, all search phrases counted once), kept the one clip and spared the dance-floor still on its line, trimmed holds before flagged claims, 13 of 28 picture stops designed with paired Adobe sounds, one gag cue, spoiler and like-and-subscribe markers, generic Next Up card, end card flagged NEEDS WWD-VFX. Patched lint_run_sheet.py so named picture files get the 7 s check.
**Deliverables:** D:\WKP\WWD\reports\Percy-Jackson-S3-E1-2-Edit-Run-Sheet.md, D:\WKP Reports\Asset Placement Run Sheets\2026-11-23 - Percy Jackson S3 Eps 1 and 2 Edit Run Sheet.docx
**Flags:** end card for this show missing (WWD-VFX); intro and outro music not chosen (music); facts file Hades and SEALs timecodes start earlier than it says (22:20:16 and 26:41:12); 20 gaps over 25 s, fills need Jarvis's browser pull; cam sync not confirmed, KingZ cam has a hole at raw 05:40 to 13:33; no rights note found; stray .claude folder in the movie folder.

### 2026-11-23 20:45 - Percy Jackson S3 Eps 1 and 2 post-transcript chain
**Status:** DONE (prep). Waits on Zac's edit and export.
**Trigger:** Zac via Jarvis: edited-cut transcript in (31:58), folder moved to L:\...\Raw Footage\Percey Jackson\Season 3\EP 1 and 2\
**Classification:** Review (transcript supplied)
**Elapsed:** about 55 min wall
**Actions taken:** paths updated in 3 reports, board, TASKS. Speakers decided from the text (Speaker 1 = Winter Wolf: "The King and I", addresses "King"; Speaker 2 = KingZ; Speakers 3 and 4 are one-word glitches). The .mp4 in the folder is 48:25 raw, not the cut, never used for timing. wwd-pictures: 29 pictures, 5 cam stops. wwd-clip-scout: 1 clip 7.00 s (not enough usable shots). fact-research: 69 rows. wwd-run-sheet: 40 stops, lint PASS (lint script edited to check named files, reviewed by me, backward compatible). assistant-editor: 17 sounds pulled. wwd-rights: HIGH 0, MEDIUM 3. wwd-vfx: end card built free. Next Up = generic card.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E1-2-{Edit-Run-Sheet,Picture-Fit,Clip-Placements,Facts,Sound-Pull,Rights-Note}.md; docx in D:\WKP Reports\Asset Placement Run Sheets\, WWD Fact Checks\, WWD Rights Notes\; P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds\; P:\WWD Kit\Cards\End Card - Percy Jackson S3 (MP4).mp4
**Flags for Zac:** see hand-back. Blocked: Atlas, Oracle, sea cow, Chiron/Clarisse/Mr D S3 pictures (Jarvis browser pull list in Picture-Fit report); scratch deletes denied (D:\WKP\scratch\percy-s3 and percy-s3b\raw). Devils-advocate step not run (prep job, no public copy).

### 2026-11-23 21:15 - [wwd-vfx] Percy Jackson intro redesign "Trident Tide"
**Status:** DONE (free build), awaiting Zac's eyes and ears
**Trigger:** Zac: recreate the Season 1 PJ intro, much better; named Final\Percy Jackson Ep 4 recap and review.mp4 as the source.
**Actions taken:** Analyzed Ep 4 intro (frames, ffprobe, loudness -19.6 LUFS first 12 s, speech only, no sound design); checked Ep 1&2 and Ep 3 finals (logo burn sting 0 to 3.4 s, same underwater title); found Seabed UnderWater template .aep (license NOT KNOWN, not opened). Built 6.0 s 1920x1080 30 fps intro in code, mixed owned Adobe sounds, frame-checked the mp4, fixed a blown impact flash and re-rendered. Wrote AE build guide, Firefly cards (lint PASS), docx.
**Deliverables:** P:\WWD Kit\Percy Jackson Intro\ (mp4, mov, plate png, trident png, sound mix wav); D:\WKP\WWD\reports\PJ-Intro-Redesign-2026-11-23.md; D:\WKP\WWD\reports\PJ-Intro-Firefly-Prompts-2026-11-23.md; D:\WKP Reports\WWD Intro Redesign\2026-11-23 - WWD Intro Redesign.docx; script make_pj_intro_new.py
**Flags for Zac:** audio not heard by anyone; AE guide not run in AE; Seabed template license unknown; 30 fps vs the 59.94 finals; Firefly credit cost NOT RETRIEVED; no qa-director pass yet.

### 2026-11-24 - FrostCast Tuesday Intel (window Nov 19-24)
**Status:** DONE
**Trigger:** Zac: run Tuesday Intel by hand from the jsx tool, cross-check last 30 days, PDF.
**Classification:** Status/prep (internal show prep)
**Actions taken:** stage 1 news (15 stories, 15 candidates dropped), stage 2 pulse (6 clusters, RSS views), stage 3 sparks (7, random draw, recent topics avoided), last30days cross-check, fact-research check; fixed Stewart death date, Carroll cause, Hunger Games record claim, Rings renewal, Godzilla gross; reranked by tier.
**Deliverables:** D:\WKP Reports\FrostCast Tuesday Intel\2026-11-24 - FrostCast Tuesday Intel.pdf; D:\WKP\WWD\reports\FrostCast-Tuesday-Intel-2026-11-24.md
**Flags for Zac:** nothing sent or posted; Bond-girl, Red Dead and Doctor Who items are labeled rumor; Harry Potter Christmas Day 2026 confirmed (old 2027 claim stale).

### 2026-11-25 23:10 - FrostCast EP 122 chain (steps 1-5 minus Messenger and Opus, plus library and board)
**Status:** DONE (Messenger send and Opus shorts left to main session by order)
**Trigger:** Zac says EP 122 is downloaded, run chain steps 1 to 5 and 8
**Classification:** FrostCast
**Elapsed:** about 25 min (transcription about 5 min on GPU)
**Actions taken:** found mp4 (74:08, export stable, h264 plus aac); extracted wav in scratch\ep122; transcribe.py --num-speakers 3 detached on GPU; result is Zac and Matt only (Gabby absent, 4 stray Guest/Unknown lines); chapters (14); audio cut doc md plus docx; VIDEO-LIBRARY csv and md row 122; PROJECT-BOARD FrostCast table.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 122\ (transcript .txt, EP122-chapters.txt); L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 122 2026-11-25.md and .docx; D:\WKP Reports\FrostCast\2026-11-25 - FrostCast EP122 Audio Cut.docx
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (main session); Opus shorts manual; on-air numbers unverified (cut doc Flag 6); YouTube ID NOT KNOWN; Zac said on air the next 30 days scale back, EP 123 date not confirmed.

### 2026-11-27 - [wwd-rights] Percy Jackson S3 E1-2 rights refresh (v7)
Note revised in place: WWD\reports\Percy-Jackson-S3-E1-2-Rights-Note.md. HIGH 0, MEDIUM 5, LOW-MEDIUM 3, LOW 1, FLAG 3, PASS 4. Top flags: Tide of Heroes origin NOT KNOWN (blocks upload), Veo intro needs AI box and plan check, subscribe overlay needs CC BY 3.0 credit lines. Attorney question WWD-2026-11-27-01 queued.

### 2026-11-27 17:00 - Percy Jackson S3 Eps 1 and 2 upload package
**Status:** DONE (package built, qa-director ordered; upload blocked on Zac's music source answer)
**Trigger:** Zac: "I need the upload package for Percy Jackson."
**Classification:** Review (edited-cut transcript supplied)
**Elapsed:** about 70 min wall
**Actions taken:** found the video is the team-built Assembly (v7, then v8 after a 1.000 s trim of a leftover wrong-claim echo); raw 48:25 mp4 unused; mapped transcript chapters to the assembly plan and audio-checked 13 of 14 on v7 with faster-whisper; marketing-director (copywriting, social-media, graphic-design) wrote copy, slop_check exit 0; fact-research refresh (3 sources for episode titles, cast pairs, Episodes 3 and 4 titles); wwd-rights refresh on v7 (HIGH 0, MEDIUM 5); assistant-editor v8 render; marketing-director pinned correction draft; I assembled the package, tags 454 chars by len(), 5 hashtags, slop_check exit 0, docx built and copied.
**Deliverables:** WWDeports\Percy-Jackson-S3-E1-2-Upload-Package.md, Copy-Final.md, Facts-Refresh-2026-11-27.md, Pinned-Correction-DRAFT.md, Assembly-v8-Cut-List.md; D:\WKP Reports\WWD Upload Packages\Percy Jackson S3 E1 and 2 Upload Package\2026-11-27 - Percy Jackson S3 E1 and 2 Upload Package.docx; copy in the movie folder.
**Flags for Zac:** Tide of Heroes source NOT KNOWN (blocks upload); AI box and Adobe plan for the Veo intro; CC BY credit block for the subscribe overlay; clip C01 corner mark (attorney question WWD-2026-11-27-01); release date; Next Up title unknown (generic card in cut); card and end-tile IDs NOT KNOWN; shorts and AUDIO not built. devils-advocate not run (standard format). No Drive copy, nothing posted or spent.

### 2026-11-29 - Percy Jackson S3 Eps 3 and 4 intake
**Status:** DONE (intake stage; waits on recording and edited-cut transcript)
**Trigger:** Zac: about to record Percy Jackson ep 3 and 4, create folder and get ready
**Classification:** Review intake
**Actions taken:** folder pattern confirmed (EP 3 and 4 existed empty), added USE, USE-extra, clips, export; wwd-pictures pull (16 USE, 17 extra); wwd-clip-scout (7 clips, 51.55 s); rights note started. Next Up card status: only an eps 1-2 era card and a generic one exist, eps 5 and 6 card not built. No calendar tool.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson\Season 3\EP 3 and 4\; WWD\reports\Percy-Jackson-S3-E3-4-Clip-Scout.md, -Rights-Note-START.md
**Flags for Zac:** CALENDAR NEEDED (recording time not known, listing to confirm); Atlas and Aphrodite no stills; Tide of Heroes source still open from eps 1-2.

### 2026-11-30 - WWD Music Prompts (sting, FrostCast countdown, funny song)
**Status:** DONE (prompts only, nothing generated)
**Trigger:** Zac order 2026-11-30, ElevenLabs Music prompts for three WWD pieces
**Classification:** Music request
**Actions taken:** devils-advocate ruled GO WITH CHANGES (license question open, Matt hears it first); script-room wrote lyrics A and B (passes self-run, slop_check 0); music wrote prompts and built doc (slop_check 0).
**Deliverables:** D:\WKP Reports\WWD Music Prompts\2026-11-30 - WWD Music Prompts.docx; md WWD\reports\WWD-Music-Prompts.md; txt D:\WKP\scratch\mail\WWD-Music-Prompts.txt
**Flags for Zac:** Matt hears funny song before it airs; Gabby OK on Oracle lines; ElevenLabs Individual Use question open; countdown length is a proposal (breakdown still with Zac).

### 2026-11-30 - Doctor Doom Expose picture pull (wwd-pictures)
**Status:** DONE with gaps
**Trigger:** wwd-director handoff, Doom-Expose-Job-Brief.md
**Classification:** Picture pull (faceless character expose, no base 18)
**Actions taken:** pulled from Marvel Fandom API, Marvelrivals Fandom, TMDb web pages, Wikimedia Commons; viewed every image; 60 in USE (22 covers, 9 panels, 14 stills, 6 promo, 6 art, 3 cast), 31 spares, 1 twin and 2 superseded files in _unverified; dup check clean.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Doctor Doom Expose\USE\ (+ pictures-tags.md); WWD\reports\Doom-Expose-Picture-Manifest.md; D:\WKP\scratch\doom\urls.txt
**Flags:** no First Steps Doom still, no comic scarred-face panel, IMDb/marvel.com/Comic Vine not usable, scratch originals (raw, tm) left because delete is denied.

## 2026-11-30 wwd-clip-scout, Doctor Doom expose clip stock
**Actions taken:** yt-dlp from official Marvel Entertainment uploads only, 360p scans, 1080p video-only pulls for 10 videos, 20 clips cut and encoded H.264 crf 16 muted, each verified by frames and scene detect.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Doctor Doom Expose\clips\ (20 mp4 + clip-list.md); D:\WKP\WWD\reports\Doom-Expose-Clip-Scout.md
**Flags:** gaps are Doom 2005 and 2015 films, Rivals, Fortnite, Strange, Thanos; three Marvel HQ videos not available; scans in D:\WKP\scratch\doom\ (src1080 2.4 GB) for deletion.

## 2026-11-30 wwd-rights, Doctor Doom expose rights note
**Actions taken:** read STANDARDS, brief, devils-advocate ruling, picture manifest, clip scout, script C draft; ffprobe on 20 clips; CC credits from Commons API; current YouTube and ElevenLabs pages fetched.
**Deliverables:** WWD\reports\Doom-Expose-Rights-Note.md; D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Rights Note.docx
**Flags:** no HIGH on assets on disk, all MEDIUM or lower; script C cues a First Steps mid-credits clip (HIGH, not on disk) and a 2005 film clip (no official source); picture #32 has no source; all 20 clips = 136.2 s so clip budget advised; 4 CC credit lines for Zac; attorney share-alike question.

### 2026-11-30 - Doctor Doom Expose Edit Run Sheet (wwd-run-sheet)
**Status:** DONE, lint PASS
**Trigger:** wwd-director handoff, faceless expose, Script A structure
**Actions taken:** built the sheet from Script A with a generator (parse, search-word uniqueness, hold, path and neighbor checks); pulled and viewed first and last frames of the 10 clips; swapped four card stand-ins and three weak fits for the 9-picture gap fill; ran lint, dHash check, slop_check; made docx and movie-folder copy; patched lint to ignore Out: end of video.
**Deliverables:** WWD\reports\Doom-Expose-Edit-Run-Sheet.md; D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Edit Run Sheet.docx (+ copy in the movie folder)
**Flags:** timecodes are estimates until the voice is recorded; two cards and the end card not built; spares and 7 new pictures not rated by wwd-rights; music files owned but license unproven; Matt must hear the faceless idea before recording; poster 48 date line under a non-film line.

### 2026-11-30 - Doctor Doom faceless character expose (prep)
**Status:** DONE (prep), waits on qa-director final and on Zac and Matt to record
**Trigger:** Zac order 2026-11-30, faceless Doom expose 6 to 8 min, three scripts, full asset pull
**Classification:** Expose (EXPOSE.md; faceless variant is new)
**Elapsed:** about 10 hours wall, two usage-limit stops (script-room cut off twice, resumed from disk)
**Actions taken:** fact-research brief (133 claims, Doomsday opens Fri 18 Dec 2026); devils-advocate FIX FIRST (ship A as a test, Matt must OK, C only as a 45 to 60 s Short, host voices Doom); wwd-pictures 69 pictures in USE plus 32 spares; wwd-clip-scout 20 clips 136.2 s; wwd-rights HIGH 0, advise 8 to 10 clips; script-room 3 scripts two passes each (A 1,019 words, B 966, C 923); wwd-run-sheet 77 stops lint PASS; marketing package idea, 5 titles; music prompt only; media-manager asset list; qa-director ordered.
**Deliverables:** D:\WKP Reports\WWD Doom Expose\ (scripts A, B, C, run sheet, asset list, rights note, package idea); WWD\reports\Doom-Expose-*.md; L:\...\Raw Footage\Doctor Doom Expose\
**Flags for Zac:** Matt hears the faceless idea first; two Doom parody lines need both OKs; paste CC credit line; attorney question (share-alike, Marvel recap clips); delete scratch\doom folders; Doom end card and sound pull not built; spend nothing, post nothing.
2026-11-30 wwd-rights: Doom rights note revised for QA B1, see agent-runs

### 2026-11-30 - [wwd-vfx] Doom expose end card
**Status:** DONE
**Actions taken:** built End Card - Doctor Doom Expose (.mov, MP4, .png) in P:\WWD Kit\Cards\, script make_doom_end_card.py
**Flags for Zac:** audio not heard
2026-12-01 wwd-clip-scout Doom expose extension, 11 clips 78.1 s, see Doom-Expose-Clip-Scout.md

### 2026-12-01 - [wwd-vfx] PJ S3 Eps 3 and 4 kit
**Status:** DONE
**Trigger:** wwd-director job brief 2026-12-01
**Actions taken:** end card reused (frames viewed); built Next Up Percy Jackson S3 Eps 5 and 6 (6.0 s, free); kit path list written
**Deliverables:** P:\WWD Kit\Cards\Next Up - Percy Jackson S3 Eps 5 and 6 (MP4).mp4 and .mov; D:\WKP\WWD\reports\Percy-Jackson-S3-E3-4-Kit-Report.md
**Flags for Zac:** next-review title unconfirmed (use generic card if wrong); audio unheard
2026-12-01 wwd-sound: PJ S3 Eps 3 and 4 sound plan written, 8 gag cues, 8 transitions.
2026-12-01 wwd-rights: Doom expose rights note re-rated (108 pics, 31 clips, scripts A/B/C); HIGH 0; advised 10 clips (max 12) 65-85 s; Script C RDJ question WWD-2026-12-01-01.

### 2026-12-01 - [wwd-rights] PJ S3 Eps 3 and 4 rights note
**Status:** DONE
**Trigger:** wwd-director handoff, SOP row 6
**Actions taken:** full note written in place, START marked superseded
**Deliverables:** D:\WKP\WWDeports\Percy-Jackson-S3-E3-4-Rights-Note.md
**Flags for Zac:** HIGH 0, MEDIUM 5, FLAG 6 (theme origin, AI intro box and tool, intro mp4 audio origin, Adobe Music tree, clip F tie, Like and Subscribe); no export exists

### 2026-12-01 - [wwd-run-sheet] PJ S3 Eps 3 and 4 Edit Run Sheet
**Status:** DONE (lint PASS)
**Trigger:** wwd-director resume handoff, prior run cut off by usage limit, no draft existed
**Actions taken:** built from Picture-Fit, Clip-Placements, Sound-Plan, Music, Kit-Report; 47 of 59 pictures placed, 22 designed transitions, 2 Cross Dissolve; 7 clips, 3 cams, 8 gag cues
**Deliverables:** D:\WKP\WWD\reports\Percy-Jackson-S3-E3-4-Edit-Run-Sheet.md; D:\WKP Reports\Asset Placement Run Sheets\2026-12-01 - Percy Jackson S3 E3 and 4 Edit Run Sheet.docx (copy in the movie folder); D:\WKP\WWD\reports\Percy-Jackson-S3-E3-4-Run-Sheet-Internal-Notes.md
**Flags for Zac:** Still open list in the sheet (theme source, intro AI box and tool, Next Up title, clip F, Atlas still, own Like and Subscribe clip, edited-cut transcript and export)

### 2026-12-01 13:10 - PJ S3 Eps 3 and 4 director roll-up
**Status:** DONE, qa-director pass ordered
**Actions taken:** pictures 16 to 64 in USE, 7 clips placed (51.55 s), music intro 6 s and outro 18 s (owned, theme origin NOT KNOWN), Next Up Eps 5 and 6 built, sound plan 8 gags and 8 paired transitions, sound pull 19 files in P:\WWD Kit\Percy Jackson S3 (The Titan s Curse)\SoundsP 3 and 4\, rights note, run sheet lint PASS 67 stops. Rights and run-sheet benches were cut off by a usage limit and finished on disk. No prep stringout (recording times).
**Flags for Zac:** CALENDAR NEEDED (record time not set); see run sheet Still open list. Scratch deletes denied.

### 2026-12-01 - [wwd-run-sheet] Doom Expose Edit Run Sheet rebuild
**Status:** DONE (lint PASS)
**Trigger:** wwd-director resume order, first run cut off, old sheet was on the rejected script
**Actions taken:** rebuilt in place from Script A (1,173 words); 99 stops, 85 pictures, 10 clips 67.8 s, 47 of 96 designed, 3 Cross Dissolve; sound pull rewritten (35 SFX, none missing); internal notes appended
**Deliverables:** D:\WKP\WWD\reports\Doom-Expose-Edit-Run-Sheet.md; D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Edit Run Sheet.docx (copy in the movie folder); P:\WWD Kit\Doctor Doom Expose\Sounds\sound-pull.md
**Flags for Zac:** nearest-image placements and no-picture lines are listed in Gaps; recheck "less than three weeks" after 3 Dec; music sources have no license proof; Matt must record or Script B

### 2026-12-01 - Doctor Doom expose rewrite to Zac's locked format
**Status:** DONE (prep), QA PASS WITH NOTES, blocker B1 fixed after QA
**Trigger:** Zac rejected scripts A/B/C ("not how an expose is done")
**Actions taken:** format locked in WWD\CLAUDE.md and REFERENCE\LOCKS.md; fact brief 9,095 to 25,224 words (C1 to C304, 63 URLs); pictures 69 to 108; clips 20 to 31 (10 advised); scripts A 1,173 / B 1,135 / C 1,118 spoken words, two passes; rights re-rated (HIGH 0); run sheet rebuilt (99 stops, 85 pictures, 10 clips, lint PASS); package idea rebuilt; ElevenLabs license lines fixed; end card and sound pull confirmed built; qa-director log logs\qa\2026-12-01-doom-expose-rewrite.md.
**Flags for Zac:** Matt must OK faceless idea; Script C parody and RDJ-voice attorney question (WWD-2026-12-01-01); music license proof; "less than three weeks" true only through Dec 3; Wikipedia-only lines (SW2015 #4, #9, healthcare) hedged; Marvel HQ animated Doom videos blocked in yt-dlp; FrostCast EP 122 YouTube ID NOT KNOWN for card 3.

### 2026-12-01 - DECISION: Doom expose goes with Script C (Doom narrates, AI voice)
**Status:** IN PROGRESS
**Trigger:** Zac 2026-12-01 "this one b" (notes describe the Doom-narrates version). His decision overrides the devils-advocate note.
**Decision:** Script C goes ahead full length with an ElevenLabs AI voice for Doom (original voice, no actor imitation). Scripts A and B parked.
**Actions taken:** ordered script-room to edit Script C in place (deeper backstory with Doom commenting on each version, wrap to Avengers: Doomsday Dec 18 with recomputed weeks-away line, Doom line that WWD is his favorite show; 6 to 8 min; two passes, clearance, slop_check; docx same name). Ordered wwd-vfx to write the Doom ElevenLabs voice sheet (no generation, no credits).
**Deliverables:** pending, `D:\WKP Reports\WWD Doom Expose\`
**Flags for Zac:** none yet
**Update 2026-12-01 (later):** DONE. Script C edited in place (1,082 spoken words, about 6:46), Percy Jackson S3 Eps 3 and 4 review line added to the WWD line, two passes logged, slop_check exit 0, docx overwritten. ElevenLabs Doom voice sheet built (docs only, no credits). Flags: Eps 3 and 4 review not yet recorded or posted so the line holds only once it is out; WWD endorsement line clearance STOP S1 (Matt OK and non-affiliation label owed, keep out of Shorts, title, description); accent vs Romani wording open.

### 2026-12-01 21:50 - Percy Jackson S3 Eps 3 and 4 upload package
**Status:** DONE (built on the recording transcript, no edited cut yet)
**Trigger:** Zac order: build the upload package now, no edited-cut transcript or export
**Classification:** Review
**Elapsed:** about 15 min
**Actions taken:** read 49:00 recording transcript; built package in locked upload order (2 titles, description with 14 chapters, tags 498 chars verified, 5 hashtags, thumbnail brief, 3 cards before 3:00, end screen, post sequence with FB/IG V1 and V2, Shorts 1 to 5 with 3 time options each); copy through script-room and marketing-director (edited in place); slop_check exit 0, zero em dashes; docx built from a fence-free copy, no backticks in XML. No fact check (Zac rule). devils-advocate not run (template reuse).
**Deliverables:** md D:\WKP\WWDeports\Percy-Jackson-S3-E3-4-Upload-Package.md; notes ...-Package-Internal-Notes.md; docx D:\WKP Reports\WWD Upload Packages\Percy Jackson S3 E3 and 4 Upload Package\2026-12-01 - Percy Jackson S3 E3 and 4 Upload Package.docx plus copy in the movie folder
**Flags for Zac:** chapters, cards and end card keyed to the recording, re-key when the edit lands (internal notes only); Next Up Eps 5 and 6 low confidence; card 3 FrostCast EP 122 ID NOT KNOWN; outro theme origin; AI box; Shorts and audio not built; nothing posted; calendar NOT VERIFIED.

### 2026-12-02 - FrostCast EP 123 show prep
**Status:** DONE
**Trigger:** Zac: run wwd-show-prep on the EP 123 topic-list picture, add Batman and Spider-Man swap, note Michael Caine
**Classification:** FrostCast (show prep, pre-record)
**Elapsed:** about 25 min
**Actions taken:** read FrostCast EP 123.jpg (8 topics, Caine already item 1); 3 parallel fact-research runs (topics 1-3, 4-6, 7-9); built the sheet with talking points per host, quick hits and questions; slop_check clean; docx built; board row updated.
**Deliverables:** md D:\WKP\WWD\reports\FrostCast-EP123-Show-Prep.md; internal notes (sources, unverified list) ...-Show-Prep-Internal-Notes.md; docx D:\WKP Reports\FrostCast Show Prep\2026-12-02 - FrostCast EP 123 Show Prep.docx; copy L:\Winter Wolfs Den review show\Frost-Cast\FrostCast Show docs\FrostCast EP 123 Show Prep.docx
**Flags for Zac:** RLM "muted fan interest" quote not found; Hexed matched Wish (premise corrected); "Superhero reversals" read as studio flips; Doomsday $200M is tracker data. No devils-advocate run (internal prep).

| 2026-12-02 | wwd-rights | Doom Expose rights note updated for Script C draft 07: HIGH 0, MEDIUM 10, LOW 7. Notes in WWDeports\Doom-Expose-Rights-Note.md and -Internal-Notes.md |

## 2026-12-02 wwd-run-sheet: Doom expose Edit Run Sheet
- Did: md, docx (3 places), Timing List csv, Internal Notes. 184 stops, 151 pictures, 23 clips 156.65 s, 9 cards, 168 designed, 9 plain, 3 Cross Dissolve, 2 hard cut, est 24:27.
- Verified: paths exist, gapless, no file twice, all beats covered, no em dashes (scripts). Lint: only picture-over-7 s FAILs (83), not applicable to expose.
- Not verified: audio, Premiere, 5 panels by file name.

### 2026-12-02 - Doom expose downstream on draft 07
**Status:** DONE (qa-director pass ordered)
**Trigger:** Zac's five orders: asset check, new run sheet, assembled picture track, Firefly thumbnail, board/log/lessons
**Classification:** Review (character expose, faceless)
**Actions taken:** wwd-pictures (152-beat table, 26 new pulls), wwd-clip-scout (16 new clips, 6 flagged to drop), wwd-vfx (7 text cards, 18 transition pairs), wwd-rights (HIGH 0, MEDIUM 10, LOW 7), wwd-run-sheet (184 stops, 23 clips 156.65 s, est 1466.72 s), assistant-editor (picture track v1, 44,002 frames), graphic-design (3 thumbnail concepts, pick Iron Stare). Side job: EP 123 show prep topic 7 replaced with Zac's Batman and Spider-Man swap. Upload package cancelled by Zac, waits for finished edit.
**Deliverables:** L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom Expose Picture Track v1.mp4 and timing list csv; run sheet, rights note, thumbnail docx in D:\WKP Reports\WWD Doom Expose\ with copies in EXPOSE\Doom\Reports
**Flags for Zac:** 42 pictures hold over 10 s (12 over 12 s), more pictures needed or accept; voice only 3 of the parts on disk; ElevenLabs receipt, music receipts, tick AI box, CC credit lines (Downey, Kebbell, Latveria flag); L: copy of show prep docx locked by Word

### 2026-12-02 23:30 - FrostCast EP 123 chain (steps 1-5 plus 8, no Messenger, no Opus)
**Status:** DONE (Messenger send and Opus shorts left to the main session by order)
**Trigger:** Zac says EP 123 is downloaded, run chain steps 1 to 5 and 8, zero-question rule
**Classification:** FrostCast
**Elapsed:** about 35 min (transcription about 20 min on GPU for 97 min of audio)
**Actions taken:** one mp4 in folder (97:33, size stable since 22:51, no duplicates); wav to scratch\ep123; transcribe.py --num-speakers 3 detached on GPU (clusters mapped Matt 0.89, Zac 0.84, third cluster mapped to Matt; result Zac and Matt only); chapters (14) read from the full transcript; fact-research on 17 claims (scratch\ep123\facts.md); audio cut md plus docx (35 Start blocks, about 60:51 with 16 s cold open); VIDEO-LIBRARY csv and md row 123; PROJECT-BOARD FrostCast rows and note.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 123\ (transcript .txt, EP123-chapters.txt); L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 123 2026-12-02.md and .docx; D:\WKP Reports\FrostCast\2026-12-02 - FrostCast EP123 Audio Cut.docx
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (main session); Opus shorts manual; Buffett, NFL and McKellen death claims cut (not true); Doomsday presale block cut; YouTube ID NOT KNOWN; calendar for EP 124 NOT VERIFIED.

### 2026-12-03 00:10 - Percy Jackson S3 Eps 3 and 4 post-transcript chain (FINAL transcript)
**Status:** DONE for package, facts and rights. QUEUED for Shorts and AUDIO (export still rendering)
**Trigger:** Zac: final transcript is in, run the chain with the zero-question rule
**Classification:** Review
**Elapsed:** about 25 minutes
**Actions taken:** read final transcript (47:57); fact-research (about 60 claims, 5 provably wrong, notes only); wwd-rights refresh (HIGH 0, MEDIUM 5); marketing-director copy through script-room, slop_check exit 0; rebuilt upload package md and both docx in place; pinned correction draft; internal notes.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E3-4-Upload-Package.md, -Fact-Notes.md, -Rights-Note.md, -Copy-FINAL.md, -Pinned-Correction-DRAFT.md, -Package-Internal-Notes.md; docx in D:\WKP Reports\WWD Upload Packages\Percy Jackson S3 E3 and 4 Upload Package\ and the movie folder.
**Flags for Zac:** Main Channel Theme origin; tick AI box; paste card 3 link; Next Up Eps 5 and 6 unconfirmed by name; export render unfinished so Shorts and mp3 wait; run sheet is 40 stops vs 36 cap (applies to next sheet); CALENDAR NEEDED: release entry Thu 2026-12-03 if not present.

### 2026-12-03 - Doom Script C cut to 10 minutes
**Status:** DONE (open items below)
**Trigger:** Zac lock 2026-12-03, Doom expose max 10 minutes; cut Script C in place
**Classification:** Expose (script edit)
**Actions taken:** script-room cut draft 07 to 08 in place, 1,368 spoken words, two writing-room passes logged, fan score 8 of 10. Shorts ideas file written. slop_check clean. docx rebuilt in place.
**Deliverables:** WWD\reports\Doom-Expose-Script-C-Doom-Narrates.md; D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Script C Doom Narrates.docx; WWD\reports\Doom-Expose-Shorts-Ideas.md
**Flags for Zac:** roar decision WWD-2026-12-03-01; pace unmeasured, 4 s over on paper with sting and card; date line holds only through 12-04; Percy clause needs the review live; Matt's OK on the Den plug.

### 2026-12-03 20:15 - Percy Jackson S3 Eps 3 and 4 SHORTS and AUDIO
**Status:** DONE (one blocked step, see flags)
**Trigger:** Zac 2026-12-03: build the Percy Eps 3 and 4 Shorts and AUDIO now, final export WALL-E underthesea.mp4 (2887.0 s)
**Classification:** Review (post-edit shorts)
**Elapsed:** about 60 minutes
**Actions taken:** ffprobe final export (1920x1080 30 fps, 2887.0 s); silence map (842 gaps) and word times; picked 5 clips from the final transcript; built 5 Shorts with build_short.py, two-pass loudnorm; marketing-director copy through copywriting desk, slop_check exit 0 on copy and package; package md updated in place (Shorts blocks, audio, new card rule); AUDIO mp3 extracted.
**Deliverables:** movie folder shorts\clip1 to clip5 (.mp4 plus _cover.png), AUDIO\Percy Jackson Season 3 EP 3 and 4 WALL-E underthesea.mp3; WWD\reports\Percy-Jackson-S3-E3-4-Upload-Package.md; movie-folder docx updated; copy at scratch\percy-e34-shorts\copy-final.md.
**Flags for Zac:** the docx in D:\WKP Reports\WWD Upload Packages\Percy Jackson S3 E3 and 4 Upload Package\ is open in Word (lock file), so it could not be overwritten. Close Word, then copy D:\WKP\scratch\percy-e34-shorts\pkg.docx over it. No qa-director pass run. Nothing posted or scheduled.

### 2026-12-03 21:30 - Doom picture track: Next Up cut, transition glitch fix, Vader alternates
**Status:** DONE
**Trigger:** Zac watched the Doom picture track (9:58): cut Next Up, fix the transition issue near the end, why Darth Vader
**Classification:** Review/expose (post-watch fix)
**Elapsed:** about 35 minutes
**Actions taken:** backup to scratch\doom\backup\2026-12-03-before-nextup-cut; frame-diff over 500 s to end plus frame sheets at every seam stop 80 to 93; removed Next Up stop, stretched logo and Percy plate to cover the still-spoken Percy line, kept track 598.3 s; swapped glitchy xfade approximations (distance, hblur, Flash); re-rendered in place under the same name; timing lists, run sheet md and docx updated; wwd-pictures found Vader alternates.
**Deliverables:** L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom Expose Picture Track v1.mp4 and both Timing List csvs; WWD\reports\Doom-Expose-Edit-Run-Sheet.md; docx in D:\WKP Reports\WWD Doom Expose\ and the Doom movie folder; alternates in D:\WKP\scratch\doom-v3\vader-alts\
**Flags for Zac:** Percy voice line still in Script C so duration did not shrink; Vader card kept, no swap made.

### 2026-12-03 21:55 - [wwd-vfx] Ian photo tear shot
**Status:** DONE
**Trigger:** Zac: rip right down the middle, retargeted to the Ian photo tear as its own shot (no transition, nothing revealed)
**Actions taken:** rip_photo.py built (free); source photo Raw Footage\picture old.png (father holding Brandon as a boy, past only); rendered 16:9 and 9:16, 5 s, 24 fps; mixed owned tear sounds; README for Premiere; media-map line added. No generic Doom version built.
**Deliverables:** P:\WWD Kit\Transitions\Rip Down The Middle\ (4 MP4, wav, README.md); copies and script in D:\WKP\Post-Production\projects\ian-trailer\rip\
**Flags for Zac:** audio not heard by anyone; the tear passes through the dad's right shoulder, the boy stays on the left half; tear shape changes with --seed.

### 2026-12-03 23:20 - Doom expose Percy plug cut and menacing roar
**Status:** DONE
**Trigger:** Zac rulings 2026-12-03: keep "I am Doom" but menacing; cut the whole Percy Jackson plug (Next Up does not belong in an expose); re-time and re-render the picture track.
**Classification:** Review / expose (on-brand, Zac decides alone)
**Elapsed:** about 40 minutes
**Actions taken:** backups to scratch\doom\backup\2026-12-03-percy-cut (track, both timing lists, run sheet md and docx, script md and docx, plan.csv). Script C edited in place: Percy line and "Tell no one." cut, "I am Doom." with low, slow, certain direction, 1,368 to 1,355 words (9:41 at 140 wpm); slop_check exit 0; script-room join check PASS. Picture track: Percy plate stop removed, logo stop extended to 14.0 s, later stops shifted 5.571 s, rebuilt stops 87 to 91, assembled 592.700 s. Run sheet md and docx updated (91 stops). Voice-director note appended to its lessons file.
**Deliverables:** WWD\reports\Doom-Expose-Script-C-Doom-Narrates.md and docx in D:\WKP Reports\WWD Doom Expose\ (copy in EXPOSE\Doom\Reports); run sheet md and docx; L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom Expose Picture Track v1.mp4 and both timing lists.
**Flags for Zac:** logo stop is 14.0 s (over the 10 s limit, slow pull out). ElevenLabs paste text on disk is an older draft, voice-director regenerates. Asset list and rights note still list the Percy card and plate. Nothing posted or spent.

### 2026-12-05 - Doctor Doom Expose full upload package
**Status:** DONE (pre-export; chapters and Shorts re-key after Zac's export)
**Trigger:** Zac 2026-12-05: "need a full upload package for this one" (Doom narrates, Script C)
**Classification:** Review / character expose (on-brand, no Matt OK needed)
**Elapsed:** about 1 hour
**Actions taken:** read board (stale, last 11-27), LOCKS, NAMES; chapters, cards and Short windows keyed to the real voice words (segs.json) and the voice-timed picture track; devils-advocate on 5 Shorts (all GO WITH CHANGES, applied); marketing-director and script-room wrote copy (judgment pass 9 edits, Shorts revised once); graphic-design wrote 4 social Firefly prompts and confirmed the thumbnail prompts; slop_check exit 0; tags 484; description 4,984 chars; docx built, backticks 0, em dash 0.
**Deliverables:** WWD\reports\Doom-Expose-Upload-Package.md; D:\WKP Reports\WWD Upload Packages\Doctor Doom Expose Upload Package\2026-12-05 - Doctor Doom Expose Upload Package.docx; copy in L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\; internal notes WWD\reports\Doom-Expose-Package-Internal-Notes.md
**Flags for Zac:** go-live slot (default Tue 12-08 2 PM), EP 123 link for card 3, AI box, sting and outro receipts, ElevenLabs music tier (Individual Use Only on Creator), Downey clip attorney question WWD-2026-12-01-01, thumbnail build queued (not generated), Shorts built after export. CALENDAR NEEDED: none.

2026-12-07 music: FrostCast 11 s tavern open music brief written to D:\WKP\scratch\frostcast-open\music.md. Pick: incompetech "Midnight Tale" (CC BY 4.0, weekly credit line), pending Zac audition and track page receipt. No spend, no downloads.
- 2026-12-07 wwd-rights: Status done. Trigger: wwd-director handoff, award show reuse. Deliverable: WWD\reports\Award-Show-2026-Rights-Note.md. Flags: template HIGH until cleared, two wavs no license, WWE and winner reels HIGH, DECISIONS WWD-2026-12-07-02.
- 2026-12-07 music: Status done. Trigger: wwd-director handoff, Wolfie Awards music. Deliverable: WWD\reports\Award-Show-2026-Music-Plan.md; cues in P:\WWD Kit\Wolfie Awards 2026\Sounds\. DECISIONS WWD-2026-12-07-03. Flag: today's FrostCast open pick (incompetech Midnight Tale) is Content ID pre-registered, recheck if it plays on a live stream.

### 2026-12-08 07:45 - Award show: analysis, plan, nominee sheet
**Status:** DONE (planning); build not started
**Trigger:** Zac 12-07: analyze the Award Show stuff folder, how do we do better; nominees at the 12-08 meeting.
**Classification:** Review (WWD show planning)
**Elapsed:** about 23:05 to 23:25 on 12-07 (benches, analysis, usage limit hit), then about 25 minutes on 12-08
**Actions taken:** folder analyzed; EP 75 aired show transcribed and probed; graphic-design 11 prompts; animation-director 3D plan; devils-advocate FIX FIRST then follow-up on interview guest; wwd-rights note (two wavs unlicensed, sticker on hold); script-room outline pass 1; music plan plus 7 SFX cues; Gmail receipt search (none for the wavs; Meshy Pro receipt 2025-12-24)
**Deliverables:** D:\WKP Reports\WWD Award Show\ (Nominee Sheet, Plan, Prompts docx); WWDeports\Award-Show-2026-*.md
**Flags for Zac:** CALENDAR NEEDED Tue 12/29 9 PM dry run and Wed 12/30 9 PM show. Script-room pass 2 after he picks the guest, due 12/13. Phone delivery by main session. No qa-director pass. No commit, nothing spent or posted.
- 2026-12-08 wwd-rights: Status done. Trigger: wwd-director handoff, award show winner videos. Actions: winner video spec appended to rights note, row 7 points to it. Deliverable: WWD\reports\Award-Show-2026-Rights-Note.md. Flags: residual MEDIUM only if hosts talk over every clip; 12/23 test stream must carry no winner footage (Music Plan item 6); DECISIONS WWD-2026-12-08-01.
- 2026-12-08 music: award show keep or replace = REPLACE both old wavs (no receipt, live match risk); ElevenLabs theme prompt unchanged; sheet D:\WKP Reports\WWD Award Show\2026-12-08 - Award Show Music.docx. Nothing generated or spent. Open: WWD-2026-12-07-03.

### 2026-12-08 23:05 - EP 124 show prep; award show winner setup and music call
**Status:** DONE, except the award Plan docx rebuild (BLOCKED: file open in Word)
**Trigger:** Zac 12-08 about 10:40 PM, EP 124 topic picture and "Award show is getting ready to go".
**Classification:** FrostCast show prep; WWD show planning
**Elapsed:** about 25 minutes
**Actions taken:** fact-research x3 (topics, headlines, box office); show prep built (7 topics, 4 headlines); music (REPLACE both old wavs, theme prompt, new docx); wwd-rights (winner video spec, WWD-2026-12-08-01); plan md retimed to about 1:50, winner videos only; Award Show 2026 folder tree made; footage-on-disk list in internal notes. Nominee sheet checked once (Pictures, award folders, Downloads, zac-live): not received. Receipts: disk searched, none; email not re-searched, relies on 12-07 search.
**Deliverables:** D:\WKP Reports\FrostCast Show Prep\2026-12-09 - FrostCast EP 124 Show Prep.docx; D:\WKP Reports\WWD Award Show\2026-12-08 - Award Show Music.docx; L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\
**Flags for Zac:** close Word, then Plan docx gets rebuilt from WWD\reports\Award-Show-2026-Plan.md; send sheet photo; ElevenLabs support question and theme by 12/16. Skipped: devils-advocate and qa-director on these items. This log is over 500 lines; archive it when no other WWD run is writing.

### 2026-12-08 23:00 - [wwd-vfx] Frozen Wolfie winner-video kit and assembler
**Status:** DONE (waiting on nominee sheet and Firefly art for real content)
**Trigger:** wwd-director handoff, build what does not depend on the nominee sheet.
**Actions taken:** built ident 3 s, between-clips 10 s, end card 4 s, backup winner card, four-slot nominee card (all blank by default); built assembler; tested with dummy color clips carrying tones (18 s and 20 s footage cases both 45 s; clip and graphic windows -91 dB; 10 s clip, 24 s total, 4 clips, short source, overwrite all refused); frames viewed. Nothing heard.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\Cards and Art\Winner Video Kit\ ; scripts make_wolfie_winner_kit.py and assemble_wolfie_winner.py in the photo-pull skill scripts folder.
**Flags for Zac:** stand-in trophy art. wwd-sound to set the hit level (now peaks -3.5 dB). No qa-director pass. $0, nothing posted.
- 2026-12-08 wwd-vfx update: fixed digits (Cambria Bold), frost no longer crosses typed text, added assemble_wolfie_winner.py --test-only (private-upload check file, silent, clips only, tested -91 dB), shot-change warning proven on a red-to-blue cut. Kit pieces re-rendered. Not done: --sound option.

### 2026-12-08 23:55 - [wwd-clip-scout] Percy Jackson S3 EP 5 and 6 clip stock and placement
**Status:** DONE
**Trigger:** wwd-director handoff, clip stock then placement against the CUT transcript.
**Actions taken:** Disney Plus channel searched (no Ep 5 or 6 clip or trailer; Podcast 305, 306 and Demigod Diaries 305 downloaded); Premiere Ready muted copies; every-frame shot edges; 8 single-shot clips cut and frame-checked; speech-to-text on the two podcasts for identity; CUT transcript read; 5 placed, 3 held.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E5-6-Clip-Scout.md; L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson\Season 3\EP 5 and 6\clips\ (originals, Premiere Ready, Premiere Ready\Cut).
**Flags:** no stock for the fight, joke and cliffhanger beats (gap list in the report); Atlas identity from podcast context; corner marks on every clip (wwd-rights); 34.41 s placed, 57.60 s total. No spend, nothing posted, no push.

## 2026-12-08 wwd-pictures: Percy Jackson S3 EP 5 and 6 picture pull
**Trigger:** wwd-director order, standard set then transcript fit against the CUT transcript.
**Actions taken:** Disney press 305 and 306 galleries, IMDb ep 5 and 6 photos and captions, TMDb, Podcast 305 and 306 frames, Demigod Diaries 305 frames from the clip scout's copy, iTunes covers; resized to 1920x1080 RGBA; dup check; tags; fit table.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E5-6-Picture-Pull.md and -Picture-Fit.md; L:\...\EP 5 and 6\USE (58, with pictures-tags.md) and USE-extra (29).
**Flags:** gaps with no picture: Bessie, flat-top Spartoi, Hades helmet, Zeus, dragon. Scratch cleanup needed (rm denied): D:\WKP\scratch\pj56 (about 1.5 GB) and scratch\pj34\new\dd305, hadesfr. No spend, nothing posted.

### 2026-12-08 - [wwd-run-sheet] Percy Jackson S3 EP 5 and 6 Edit Run Sheet
**Status:** DONE (lint PASS)
**Trigger:** wwd-director order, timeline = Zac's CUT (31:06.5).
**Actions taken:** read lessons, STANDARDS, LOCKS, E3-4 sheet, Picture-Fit, tags, Clip-Scout, CUT timeline xml; re-keyed all times from per-solo word files; built 34 stops (24 pictures, 4 clips, 3 cams) with a generator; lint; docx; internal notes.
**Deliverables:** WWDeports\Percy-Jackson-S3-E5-6-Edit-Run-Sheet.md (+ -Internal-Notes.md); D:\WKP Reports\Asset Placement Run Sheets6-12-08 - Percy Jackson S3 EP 5 and 6 Edit Run Sheet.docx.
**Flags:** Eps 7 and 8 Next Up card not built (generic card used, wwd-vfx order for director); sounds reused from the EP 3 and 4 folder (assistant-editor to copy to an EP 5 and 6 folder if wanted); first picture at 00:40 is a judgment call; Matt's flat-top picture request and spoiler cut-in not built; pages estimated not measured. No spend, nothing posted.

### 2026-12-08 23:55 - Percy Jackson S3 EP 5 and 6: sync, trim, cut transcript, assets, run sheet
**Status:** DONE except sound pull and wwd-rights (usage limit hit 23:50, resets 3:10 AM)
**Trigger:** Zac order 12-08 about 10:40 PM: sync solo audio, cut non-show parts, then the asset pull on the cut
**Classification:** Review (explicit sync and trim order)
**Actions taken:** assistant-editor: sync (WW linear drift +42 ms, KZ steps), XML, preview, cut list, cut.wav. Cut transcript made (404 lines, --num-speakers 2, speaker labels unreliable, use merged.txt). wwd-pictures: 58 USE, 29 USE-extra, 30 placements. wwd-clip-scout: 8 clips, 5 placed. wwd-run-sheet: 34 stops, lint PASS, docx built; bench killed by limit during its final proof, I checked: lint PASS, 0 em dashes.
**Deliverables:** XML and preview in the EP 5 and 6 folder (sync-cut\), cut list docx in D:\WKP Reports\WWD Cut Lists\, run sheet docx in D:\WKP Reports\Asset Placement Run Sheets\, reports in WWD\reports\Percy-*E5-6*
**Flags for Zac:** Premiere import untested; if KZ audio looks early after import slide it 2 frames later; flagged cut candidates in the cut list; Next Up for Eps 7 and 8 not built; sound pull and rights note owed; no devils-advocate or qa-director pass yet.
- 2026-12-09 | wwd-rights | PJ S3 E5-6 rights note written: no HIGH, 0 hard stops, open: theme origin, Veo tool, Like and Subscribe origin, no upload package yet | WWD\reports\Percy-Jackson-S3-E5-6-Rights-Note.md

### 2026-12-09 - [wwd-vfx] Nominee cards for 8 awards
**Status:** DONE
**Trigger:** wwd-director order, fill four-slot Nominee Card per award
**Actions taken:** built 8 cards (png plus 10 s mp4, 1920x1080, 30 fps, silent track) with make_wolfie_nominee_cards.py; viewed 02, 03, 04, 08 pngs and an 08 mp4 frame, no overflow
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\00 Playback\NN Nominees <Short>.png/.mp4; inputs Cards and Art\Nominee Cards\nominee_cards.json
**Flags for Zac:** none beyond: not heard, no qa-director pass

### 2026-12-09 - [wwd-vfx] nominee videos for 8 awards
**Status:** DONE
**Trigger:** wwd-director order
**Actions taken:** nominee videos for 8 awards (16x9 and 4x5), script make_wolfie_nominee_videos.py
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\Social Nominees\n**Flags for Zac:** one title card-only, wwd-rights to check sources

### 2026-12-09 - Award show: nominee sheet received, pulls and drafts
**Status:** DONE (pull and plan stage; first winner cuts due 12/18)
**Trigger:** Zac sent the filled nominee sheet and follow-up orders, 12-09 morning.
**Classification:** Show (2nd Annual Frozen Wolfie Awards)
**Actions taken:** winners marked, names kept only in the L: Award Show 2026 folder. Nominee cards (8) rebuilt alphabetical to remove order tells, plus 4x5 and 16x9 social pictures. 8 nominee videos built (16x9 and 4x5). Winner footage pulled for 8 winner videos plus the Hall of Fame tribute, rights recheck done (local note). Writing room pass 1 of 2 on the skit, bits and templates, guest pitch done. Still prompts finished by graphic-design. Social push drafts done (draft only, nothing posted). Plan md updated with nominees, "ask Warden" lines removed (Zac's call). Plan docx rebuild BLOCKED, Word has it open.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\ (00 Playback, Social Nominees, Winner Videos, Hall of Fame, Scripts); D:\WKP Reports\WWD Award Show\2026-12-09 - Nominee Social Push Drafts.docx; D:\WKP Reports\WWD Award Show\2026-12-07 - Award Show Prompts.docx
**Flags for Zac:** no qa-director pass yet; Word lock on the Plan docx; writing room pass 2 owed; Hall of Fame clips vs stills rights call; 12 Monkeys footage and Hidden Gem timing calls.

### 2026-12-09 - [wwd-vfx] Nominee cards livelier background
**Status:** DONE
**Actions taken:** added --bg stage and --png-only to make_wolfie_nominee_cards.py and make_wolfie_nominee_social.py (stage_bg in make_wolfie_winner_kit.py); rebuilt 8 playback PNGs and 8 4x5 and 8 16x9 social PNGs; old ones in Cards and Art\Nominee Cards\_old2. Videos not rebuilt.
**Flags for Zac:** look approval, then videos

### 2026-12-09 night - [wwd-vfx] Nominee cards and videos, new trophy
**Status:** DONE
**Trigger:** wwd-director order: Zac approved the new crystal trophy; repoint the nominee kit and rebuild.
**Actions taken:** Copied the new main ThreeQuarter and Front transparent stills into Cards and Art\Winner Video Kit\art\ as trophy_crystal_threequarter_transparent.png and trophy_crystal_front_transparent.png (old v1 file kept there; Blender folder untouched). Checked: transparent, plate blank. Repointed TROPHY_RENDER in make_wolfie_winner_kit.py (the nominee card, social and video scripts all import it). Existing cyan halo behind the trophy kept, same on every card; trophy reads on the stage, no extra glow needed. Rebuilt in place, old files to _old6: 8 playback PNGs, 8 playback MP4s, 16 social PNGs (4x5, 16x9), 16 social reveal MP4s (posters only, 14 s). Whoosh gain 0.35 to 0.6. All 24 videos probed: h264, aac, 14.0 s, 1920x1080 or 1080x1350, none 0 bytes. Frames viewed: video 01 both sizes (first poster, mid, final), final frame of 03, 06, 08. Loudness (01, 16x9): -25.5 LUFS integrated, true peak -4.7 dBFS (was -29.0 and -9.2). Could not hear audio.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\00 Playback\ and Social Nominees\ (old in _old6 in each)
**Flags for Zac:** Loudness stays well under -14 (mostly silent video, whoosh only). Nothing posted.

### 2026-12-09 23:10 - FrostCast EP 124 chain (transcript, chapters, audio cut, library, board)
**Status:** DONE (Messenger send and Opus shorts left to Jarvis and Zac)
**Trigger:** Zac: "Frostcast 124 is download into its folder." Zero-question chain.
**Classification:** FrostCast
**Elapsed:** about 30 min (transcribe.py about 15 min on the GPU, --num-speakers 3, Zac and Matt only plus trailer audio as Guest/Unknown)
**Actions taken:** found the one 3.1 GB mp4 in L:\...\Frost-Cast\EP 124 (no duplicate); transcript 1,580 lines; chapters 15; fact-research checked 10 claims; audio cut with 10 cuts, about 75:10 landing; library md and csv row added, board bumped (latest EP 124, next EP 125 Wed 12-16, award show 12-30).
**Deliverables:** transcript `L:\Winter Wolfs Den review show\Frost-Cast\EP 124\RIP Frank Miller _ Godzilla Supernova_ Spaceballs 2_ Spidverser 3 TRAILERS  _ FrostCast Episode 124_transcript.txt` (cp1252 encoding); `...\EP 124\EP124-chapters.txt`; cut md and docx in `L:\Winter Wolfs Den review show\Audio\podcast Frostcast audio files\FrostCast ep 124 2026-12-09`; docx copy `D:\WKP Reports\FrostCast\2026-12-09 - FrostCast EP124 Audio Cut.docx`.
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (path above). Opus Clip step waits on Zac. Calendar for EP 125 not verified. Fact flags in cut doc: Brave and the Bold "dead" (box says limbo), Korea numbers, Killing Joke, David Jonsson spelling, Minus Zero vs Kong. Nothing cut on claims.

### 2026-12-10 - Award show flow, music cues, promo slide
**Status:** DONE (Music docx pending, Word lock)
**Trigger:** Zac described per-award segment flow, asked for promo slide
**Classification:** Review/show (Award Show 2026)
**Actions taken:** wwd-run-sheet updated Plan md+docx and 05 Winner Line Templates with 8-step flow. music updated Music Sheet md (5 cues, build + fanfare prompts), docx pending; music-researcher checked ElevenLabs terms (Pro $99, 600k credits; Individual Use wording unchanged; live/monetized use NOT verified). graphic-design built 00 Promo Slide 16x9 and 4x5 plus caption (slop_check 0).
**Deliverables:** WWD\reports\Award-Show-2026-Plan.md, Music-Sheet.md, Internal-Notes.md; Social Nominees\00 Promo Slide*.png, caption md; scratch\Award-Music-new.docx
**Flags for Zac:** close Word on Music docx; show name; 9 PM date unconfirmed; FB/YT handles; rights on nominee videos and build under winner video; no QA run (budget)
| 2026-12-10 | wwd-rights | E5-6 rights note refreshed vs export, verdict not cleared to publish (4 flags) |

### 2026-12-10 23:30 - Percy Jackson S3 Eps 5 and 6: finished-review chain
**Status:** DONE (qa-director pass pending at time of entry)
**Trigger:** Zac rendered the finished video 12-10 about 10:25 PM, run the chain with no questions
**Classification:** Review
**Elapsed:** about 55 min
**Actions taken:** posted check (WWD channel, no Eps 5-6 found; VidIQ out of credits, Composio search used). Transcribed the FINISHED render (GPU, 2 speakers, 29:06). Order run: rights note refreshed (SOP step 6), fact-research notes, Shorts bench (5 finished), then marketing-director built the package (copywriting, social-media, graphic-design, slop_check exit 0). Audio-only mp3 made early then REMOVED (new Zac lock 12-10, moved to scratch\pj56\AUDIO-moved). Fast QA on the render: 1920x1080 30 fps, AAC 48k stereo, 29:17; loudness -21.4 LUFS integrated, LRA 8.5, peak +2.5 dBFS (standard -14 LUFS, peak -1: FLAG, not fixed); 0 black frames; freezes only on pictures.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E5-6-Upload-Package.md, docx in D:\WKP Reports\WWD Upload Packages\Percy Jackson S3 E5 and 6 Upload Package\ and the movie folder, Rights-Note, Fact-Notes, shorts\ (5 clips and covers), transcript .txt beside the video. Library, board, TASKS rows updated.
**Flags for Zac:** upload and paste the link; Matt makes the thumbnail; name the 3.5 s intro landscape footage (rights: blocks publishing until named), Veo tool, outro theme source, Subscribe animation credit block; four listen spots (00:09:30 dam height, 00:13:42, 00:17:07, 00:23:47); export is quiet and peaks over 0 dBFS; render has no Next Up card. NOTHING posted or scheduled.

### 2026-12-14 wwd-pictures: Percy Jackson S3 Eps 7 and 8 picture pull
**Actions taken:** pulled Disney press 307 and 308 (50 captioned stills), TMDb ep 7 and 8 backdrops, frames from Official Podcast 307 and 308 and Demigod Diaries 307; resized to 1920x1080 RGBA contain/fit; numbered `NNN - name.png`; tags file; dup check; coverage table.
**Deliverables:** `L:\...\Percey Jackson\Season 3\EP 7 and 8\USE\` (57 incl. poster 000, numbers 001 to 056) and `USE-extra\` (24, 057 to 080), `USE\pictures-tags.md`, `WWD\reports\Percy-Jackson-S3-E7-8-Picture-Pull.md` and `-Picture-Fit.md`, sources `scratch\pj_s3_e78_urls.txt`.
**Flags:** IMDb not available (blocked, Chrome extension not connected); gaps with no honest picture: Tyson, Chiron, dragon, Cronos, Beyonder card, constellation, post-credits; scratch originals and videos left (rm denied), path `D:\WKP\scratch\pj78`; run sheet must be keyed to the CUT transcript.

### 2026-12-14 wwd-run-sheet: Percy Jackson S3 Eps 7 and 8 run sheet
**Status:** done, lint PASS (24 stops, 15 pictures, 4 clips 28.95 s, 2 cams, 13 of 15 picture stops designed, 2 Cross Dissolves).
**Actions taken:** keyed to the CUT transcript (30:45); built to the 12-09 density ruling (15 pictures, not 25 to 32); end card names FrostCast Wednesday, no Next Up; modern transitions only, 3 paired sounds.
**Deliverables:** WWD\reports\Percy-Jackson-S3-E7-8-Edit-Run-Sheet.md and -Internal-Notes.md, Word copy in D:\WKP Reports\Asset Placement Run Sheets\, md copy in the movie folder.
**Flags:** keyed to the trim, re-key when Zac's edit lands; sounds cite EP 3 and 4 files until an EP 7 and 8 Sounds folder exists; Premiere and audio not verified.

### 2026-12-14 - Percy Jackson S3 Eps 7 and 8: sync, trim, assets, run sheet, sound pull, rights
**Status:** DONE (built; nothing posted)
**Trigger:** Zac: first transcript is in the folder
**Classification:** Review
**Actions taken:** assistant-editor: txt is a transcript of Zac's trimmed first pass (mix = txt + 512.7 s), cut 30:45, XML, preview, cut transcript. wwd-pictures: 57 USE + 24 extra. wwd-clip-scout: 7 clips, 4 placed. wwd-run-sheet: 24 stops, 15 pictures, lint PASS. assistant-editor: 5-file sound pull. wwd-rights: HIGH 0, MEDIUM 6. I repointed sound paths and rebuilt the docx.
**Deliverables:** cut list docx (WWD Cut Lists), run sheet docx (Asset Placement Run Sheets), WWD\reports\Percy-Jackson-S3-E7-8-*, folder EP 7 and 8 (USE, USE-extra, clips, sync-cut, CUT transcript, XML).
**Flags for Zac:** Premiere import untested; star-comments chunk (mix 40:23 to 40:49) was cut in Zac's own first pass, restore range in cut list; run sheet keyed to my trim, re-key after his edit; Disney+ marks burned into clips; outro theme origin NOT KNOWN; Veo intro AI box; no devils-advocate or qa-director pass; ~1.3 GB scratch in D:\WKP\scratch\pj78 for cleanup (rm denied).

### 2026-12-16 - EP 125 show prep, Percy S3 EP 7 and 8 status, Doomsday and Dune 3 intake, Wednesday chain check
**Status:** DONE (picture intake for both new films still running at time of entry)
**Trigger:** Zac: work ahead for the week, no questions
**Classification:** FrostCast / Review
**Actions taken:** EP 125 show prep built (no Matt topic list on disk: EP 125 folder empty, no EP 125 image in Show docs\Pictures; built from fact-research news hooks). Percy EP 7 and 8 checked: XML parses, 40 clip items no length mismatch or overlap, all 3 media paths exist, 22 paths on run sheet exist, lint PASS. Doomsday and Dune 3 facts via fact-research. Opus key present (user and process env, not printed).
**Deliverables:** WWD\reports\FrostCast-EP125-Show-Prep.md and -Internal-Notes.md, `D:\WKP Reports\FrostCast Show Prep\2026-12-16 - FrostCast EP 125 Show Prep.docx`, WWD\reports\Doomsday-Dune3-Review-Intake.md, scratch\ep125\facts-doomsday-dune3.md
**Flags for Zac:** recheck Rotten Tomatoes and box office before 9 PM; Messenger transcript send to Matt for EP 124 and EP 125 needs Zac's logged-in Facebook and Chrome (not checkable from this bench); CALENDAR NEEDED lines in the intake file; Premiere import of the EP 7 and 8 XML still untested.

### 2026-12-16 23:40 - FrostCast EP 125 chain (steps 1-5 plus 8; Messenger and Opus left to main session)
**Status:** DONE (Messenger send and Opus shorts not done)
**Trigger:** Zac: EP 125 is in the folder, run the Wednesday chain, no questions
**Classification:** FrostCast
**Elapsed:** about 45 min (transcribe 12 min on GPU, --num-speakers 3, Zac and Matt only, Matt split over two clusters)
**Actions taken:** file stable (2,946,883,429 bytes, ffprobe 84:43, h264/aac); transcript 1,623 lines; chapters 16; fact-research brief (no cuts, six hedged errors flagged); audio cut doc (7 cuts, cold open 00:18:29 to 00:18:53, about 67:30); VIDEO-LIBRARY md and csv and PROJECT-BOARD updated (EP 125 recorded, next EP 126 Wed 12-23 9 PM).
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\EP 125\...transcript.txt and EP125-chapters.txt; L:\...\Audio\podcast Frostcast audio files\FrostCast ep 125 2026-12-16.md and .docx; D:\WKP Reports\FrostCast\2026-12-16 - FrostCast EP125 Audio Cut.docx; scratch\ep125\facts.md
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER for EP 125 AND confirm EP 124 (no proof of send on disk; I have no browser tool; main session uses WINDOWS browser, confirm Sent plus filename). Opus Clip: waits for Zac's upload and "done"; then approved-copy plan and dry run. YouTube ID NOT KNOWN. Calendar for EP 126 not verified. Devils-advocate review not run (cut doc is internal).

### 2026-12-16 23:55 - EP 125 Shorts scheduled (Opus P31217049JT3)
**Status:** DONE
**Trigger:** Zac "opus clips are done" (standing go, CLAUDE.md step 7)
**Classification:** FrostCast
**Actions taken:** 43 Opus clips read; picked 23 by time-range dedupe, dropped clips carrying unverified or wrong on-air claims (39rSk5SSfC Aragorn de-aging, 89X7IZKvOb and OdBF8TpaFW 30M per episode, hUTVCJrCGc leak talk, c5SdoZsQdy and 4xyhNxdGhC "tomorrow"); checked the six wrong asides against clip time ranges (none inside a chosen clip; DtvAw6y78m ends about 3 s before the Starfleet January line). Spoiler fence removed per Zac (nothing about Doomsday or Dune is a spoiler), prediction clips placed early by relevance. Copy: script-room unreachable (no Agent or Bash), copywriting desk wrote it, marketing-director judgment pass (2 edits), slop_check exit 0, no em dashes. Dry run 53 rows, 0 problems, then --go: 53 of 53 OK. Verified from Opus API byPage: 53 of 53 found (23 FB, 23 IG, 7 YT), first 2026-12-17 23:00Z (6 PM ET Thu), last 2026-12-23 23:30Z.
**Deliverables:** WWD\opusclip\EP125-approved-copy.json, EP125-order.json, plan-P31217049JT3-checked.csv, schedule-log\P31217049JT3.json
**Flags for Zac:** none blocking. originality and clearance did not run on copy; DtvAw6y78m copy says "this show" (show not named in transcript); qa-director not run.

### 2026-12-22 - [wwd-vfx] Next Up - Dune Part Three
**Status:** DONE
**Trigger:** wwd-director handoff, Next Up card for Dune Part Three
**Actions taken:** make_akt_cards.py next --title "DUNE PART THREE" --sub "COMING TO THE DEN"; probed both files; viewed frames at 3 s and 5.5 s.
**Deliverables:** P:\WWD Kit\Cards\Next Up - Dune Part Three.mov and (MP4).mp4
**Flags for Zac:** audio stream (sword-impact sounds, same as sibling cards) not heard.

## 2026-12-22 wwd-clip-scout: FrostCast 2026 highlight cut list
**Did:** read 2026 FrostCast transcripts (EP 75 to 125 per VIDEO-LIBRARY), picked 20 moments (15:18) from 17 episodes plus 9 ranked alternates (5:15), checked every source mp4 exists and every in and out sits inside its length.
**Deliverables:** D:\WKP Reports\WWD Highlight 2026\2026-12-22 - FrostCast 2026 Highlight Cut List.docx; D:\WKP\WWD\reports\FrostCast-2026-Highlight-Cut-List.md
**Flags:** EP 84, 108, 114 no transcript; EP 100 not on disk; no audio heard; June has no main pick; speaker names inferred outside EP 107 and EP 120 to 125; on-air claims in moments 10, 11 and 13 not checked.

### 2026-12-22 - [wwd-vfx] Awards rename to 2nd Annual Wolfie Awards, Winner Video Kit v2
**Status:** DONE (see agent-runs row)
**Actions taken:** rename on promo slide (16x9, 4x5), caption md, 8 playback cards and videos, social cards and videos; kit ident, between (3 s), end card (5 s), backup rebuilt in the nominee look via make_wolfie_kit_v2.py; NAMES-AND-SPELLING and Plan md updated.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\ (00 Playback, Social Nominees, Cards and Art\Winner Video Kit, KIT-DONE.txt); old versions in _old8 and _old.
**Flags for Zac:** kit Nominee Card still the old flat look; docs still carrying the old name listed in the hand-back. Nothing posted, no credits.

2026-12-22 music: FrostCast 2026 highlight transition sting (2.000 s, hit 1.000 s) built from Adobe SFX plus own synthesis, saved to L: 2026 Highlight\Music and P:\WWD Kit\Music, ElevenLabs prompt beside it. Nothing spent or posted.

### 2026-12-22 14:45 - [wwd-vfx] FrostCast 2026 highlight logo transition
**Status:** DONE
**Trigger:** Zac wants a cool but simple animated logo transition between clips of the 2026 highlight video.
**Actions taken:** Built with make_highlight_transition.py (streak whip in, logo slam on frame 30, three claw light slashes, whip out). Alpha min 255 on frames 24 to 38. Decoded frames viewed. [PROVEN by ffprobe and alphaextract]
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\2026 Highlight\Transition\ (WWD Logo Transition.mov and (MP4).mp4); copies in P:\WWD Kit\Transitions\
**Flags for Zac:** Not tried in Premiere. MP4 has no alpha (navy behind). Sound still to be muxed (music bench sting, assistant-editor).

### 2026-12-22 14:50 - FrostCast 2026 highlight: transition, sting, rough stringout
**Status:** DONE
**Trigger:** Zac: highlight reel with music in the transitions and an animated logo transition between clips.
**Classification:** FrostCast
**Elapsed:** about 30 minutes
**Actions taken:** wwd-vfx built a 2.000 s code-made logo transition (ProRes 4444 alpha plus MP4); music built a 2.000 s owned-audio sting and an ElevenLabs prompt; assistant-editor word-timed 20 moments and assembled a 15:49 stringout (-14.2 LUFS, TP -1.7) with FCP7 XML. Director checked durations, streams, file hashes, cut sheet and six stringout frames.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\2026 Highlight\ (Transition, Music, Stringout); P:\WWD Kit\Transitions\WWD Logo Transition.*; P:\WWD Kit\Music\WWD Highlight Transition Sting.wav
**Flags for Zac:** not heard or watched by anyone; Premiere import untested; ElevenLabs sting optional, generate before 01-01; FrostCast round logo exists (Frost-Cast\Title\FrostCast Logo trans.png) if preferred over the WWD badge. Devils-advocate and qa-director not run (caller: own checks only). Nothing posted, spent or committed.
- 2026-12-22 wwd-sound: Doomsday SFX cues ready (S01 to S27), D:\WKP\scratch\doomsday-rs\sfx-cues.md; run sheet not edited. S01 needs a 2.2 s in-point.

### 2026-12-22 - wwd-run-sheet: Avengers Doomsday run sheet revised in place (intro and sounds)
**Status:** DONE, waiting on wwd-vfx for full intro.mp4 and the final-frame still
**Actions taken:** intro is now one file at stop 1; old intro section removed; 15 sounds placed (8 on transitions, 7 on lines); S28 to S33 copied and measured; 33 stops; lint PASS; docx rebuilt.
**Deliverables:** D:\WKP\WWD\reports\Avengers-Doomsday-Edit-Run-Sheet.md; D:\WKP Reports\Asset Placement Run Sheets\2026-12-22 - Avengers Doomsday Edit Run Sheet.docx
**Flags:** not heard, not tried in Premiere, no qa-director. Nothing posted or spent.

### 2026-12-22 19:55 - Doomsday run sheet: video sounds and single-file intro
**Status:** DONE (full intro.mp4 still being built by wwd-vfx)
**Trigger:** Zac: "Are there no sound effects for the video? or the intro", then "find me that sweet spot"
**Classification:** Review
**Elapsed:** about 20 minutes
**Actions taken:** wwd-sound built the cue list (27 cues, trimmed to 15 after Zac's corrections); wwd-run-sheet revised the sheet in place (33 stops, 15 video sounds, intro is one file), lint PASS.
**Deliverables:** D:\WKP Reports\Asset Placement Run Sheets\2026-12-22 - Avengers Doomsday Edit Run Sheet.docx; WWD\reports\Avengers-Doomsday-Edit-Run-Sheet.md
**Flags for Zac:** music hit times (2, 5, 7 s) were written for the old intro, check against full intro.mp4 before generating music. No sound heard, not tried in Premiere, no qa-director pass.

### 2026-12-22 19:55 - [wwd-vfx] Doomsday full intro
**Status:** DONE
**Trigger:** Zac: words and logo on his intro video, final-frame still, sound where fit
**Actions taken:** Built 8 s full intro (title 3.7 s, REVIEW 4.75 s, SPOILERS 5.55 s, badge 4.0 s, owned SFX). Frames viewed, -14.2 LUFS, TP -2.0. Not heard. No qa-director pass. Script make_doomsday_full_intro.py.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Advengers DoomsDays\full intro.mp4 and full intro - final frame.png
**Flags for Zac:** listen to the mix; no music (file not on disk)
- 2026-12-22 music: Doomsday intro music prompts and cut lines retimed to the 8 s intro. Nothing generated or spent.

### 2026-12-22 21:10 - [wwd-vfx] Doomsday full intro redo (10 s, new sound)
**Status:** BLOCKED (run sheet .docx open in Word; everything else done)
**Trigger:** Zac: sound too comical, build of power then release; slow the video down
**Actions taken:** full intro.mp4 and final frame png replaced in place, picture slowed to 10 s, new SFX (title 4.6, REVIEW 5.95, SPOILERS 6.95). Run sheet .md timing updated. -14.2 LUFS, TP -1.9. Not heard.
**Deliverables:** L:\Winter Wolfs Den review show\Raw Footage\Advengers DoomsDays\full intro.mp4, full intro - final frame.png
**Flags for Zac:** close Word so the docx can be updated; run sheet music file name and -18 dB level need a decision

### 2026-12-23 - FrostCast EP 126 SHOW PREP
**Status:** DONE
**Trigger:** Jarvis relayed: show prep for tonight from Matt's photographed list (7 topics)
**Classification:** FrostCast (show prep)
**Elapsed:** not measured
**Actions taken:** wwd-show-prep format run by wwd-director; web research by news feeds and article pages (Wikipedia rate-limited, AP refused); md written, docx built and read back (0 em dashes). No devils-advocate, writing room or qa-director pass (internal prep).
**Deliverables:** D:\WKP Reports\FrostCast Show Prep\2026-12-23 - FrostCast EP 126 Show Prep.docx; WWD\reports\FrostCast-EP126-Show-Prep.md
**Flags for Zac:** confirm with Matt that "Obsession trailer" means Anything but Ghosts; villain entrance picks are from general knowledge, not checked online; box office through Tuesday 12/22. Jarvis: send the docx to Zac's phone.

### 2026-12-23 12:30 - Wolfie Awards: finish everything that does not need Zac
**Status:** DONE (waiting on Zac's watch, music call, interview)
**Trigger:** Zac: just jump on it and get it done.
**Classification:** Show (Award Show 2026)
**Elapsed:** about 45 min, CPU encodes only
**Actions taken:** inline (no benches, secrecy). Audited disk against plan and sheet. Rebuilt the winner videos so the cards between clips show the award only; added no-music copies and backup cards; built category intros, honor cards, vote and break cards, tribute video, backup cold open, named sound cues; put quiet music under nominee videos (no-music copies kept). Checked frame sheets, durations and loudness; audio not heard. Not done: Firefly cold open prompts, writing room pass 2 on clip lines, qa-director pass, wwd-rights recheck of the new renders.
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\ ; D:\WKP Reports\WWD Award Show\2026-12-23 - Wolfie Awards Ready and Waiting.docx
**Flags for Zac:** music licence for live use unconfirmed; private-upload copyright check; interview.

- 2026-12-23 wwd-rights: Memorial 2026 rights note saved to WWD/reports/Memorial-2026-Rights-Note.md. 26 not-free stills rated 12 HIGH, 11 MEDIUM, 3 LOW; both music tracks not verified. Nothing posted or spent.

### 2026-12-23 - Memorial 2026 rough cut
**Status:** DONE (waiting on Zac)
**Trigger:** Zac: "just jump on it", memorial video as far as possible.
**Classification:** Other WWD video (memorial montage)
**Elapsed:** about one session
**Actions taken:** pictures pulled inline (Wikimedia Commons first, obituary pictures for 26); build script for captions, MP4, XML; wwd-rights note; qa-director pass ordered. Devils-advocate and writing room not run (only names, years, credits on screen).
**Deliverables:** L:\Winter Wolfs Den review show\Frost-Cast\Memorial 2026\ ; D:\WKP Reports\WWD Memorial 2026\2026-12-23 - Memorial Rough Cut.docx
**Flags for Zac:** 26 not-free pictures (12 high risk); music license unproven; Guardian logo on Byrne; upload package and thumbnail owed.

### 2026-12-23 - Memorial picture swap
**Status:** DONE
**Actions taken:** searched free pictures for 26; one swap (Bobby Prince), Byrne logo-free copy; old files in _work\replaced; MP4, XML, docx, rights note updated.
**Flags for Zac:** 25 pictures still not free, 12 high risk; music license unproven.
- 2026-12-23 wwd-rights: Doomsday render rights note written (WWD\reports\Avengers-Doomsday-Rights-Note.md), frames plus audio match; sounds and package not verified.

### 2026-12-24 04:00 - EP 126 Shorts scheduled (Opus P3122403tCgC)
**Status:** DONE
**Trigger:** Zac: "the shorts on opus clips are done and ready for you"
**Classification:** FrostCast
**Elapsed:** about 2 h 45 min wall clock (01:14 to 04:00), most of it waiting on the usage limit
**Actions taken:** 44 Opus clips read, 23 picked; script-room wrote the captions (ended on the limit after writing the file); marketing-director judgment pass (small edits); slop_check clean; dry run 53 rows, 0 problems; --go 53 of 53 OK; verified from the Opus API. Cocaine Bear clip left out (on-air claim is wrong: show only, not fact-checked beyond general knowledge). No Doomsday review project exists on Opus.
**Deliverables:** WWD\opusclip\EP126-approved-copy.json, EP126-order.json, plan-input-P3122403tCgC.csv, plan-P3122403tCgC-checked.csv, schedule-log\P3122403tCgC.json
**Flags for Zac:** none needed. Clips not watched; no qa-director or devils-advocate pass.

### 2026-12-24 04:00 - Doomsday review package and Shorts; FrostCast EP 126 chain
**Status:** DONE (waiting on Zac; Messenger send with Jarvis)
**Trigger:** Zac: "Doomsday review is render and in it folder and forstcast ep 126 is also downloaded lets get them going"
**Classification:** Review + FrostCast
**Elapsed:** started 12-23 22:50, paused at the usage limit, finished 12-24 about 04:10
**Actions taken:** transcripts (Doomsday writer crashed on a cp1252 character at 44:32, tail rebuilt from faster-whisper words; EP 126 clean); wwd-rights note (moderate, record only); marketing-director copy (copywriting desk, graphic-design prompts, slop clean; no script-room pass); 5 Shorts built and frame-checked; upload package md and docx; EP 126 chapters (16), fact-research (Dune budget false, cut), audio cut (about 65:48). No qa-director pass. No devils-advocate.
**Deliverables:** D:\WKP Reports\WWD Upload Packages\Avengers Doomsday Upload Package\ ; L:\...\Raw Footage\Advengers DoomsDays\ (package copy, shorts\, transcript); L:\...\Frost-Cast\EP 126\ (transcript, EP126-chapters.txt); L:\...\Audio\podcast Frostcast audio files\FrostCast ep 126 2026-12-23.md/.docx; D:\WKP Reports\FrostCast\2026-12-23 - FrostCast EP126 Audio Cut.docx
**Flags for Zac:** DELIVER TRANSCRIPT TO MATT VIA MESSENGER (EP 126). Upload Doomsday, tick AI box, send thumbnail ask to Matt. EP 126 Opus Shorts scheduling not run in this job.
