---
name: wwd-review-pipeline
description: >-
  End-to-end Winter Wolf's Den review video pipeline. Triggered when Zac/KingZ says he
  finished a review video for a named film or show. Locates the movie folder under
  L:\Winter Wolfs Den review show\Raw Footage, reads the Adobe Premiere Pro transcript,
  and produces the complete upload package (SEO/GEO title, description, chapter list,
  backend tags under 500 characters, hashtags, thumbnail concept, cards, end screen,
  Facebook and Instagram posts, posting schedule), extracts an audio-only version to
  \AUDIO, builds up to five finished vertical Shorts/Reels (burned-in captions, hook
  text, cover frame, per shorts-factory.md) in \shorts, and writes a per-clip title and
  caption document for YouTube, Instagram, and Facebook. Trigger phrases include "I just
  finished [title]", "run the review pipeline on [title]", "work up [title]",
  "review pipeline", "cut shorts for [title]".
---

# WWD Review Video Pipeline

Full pipeline for a Winter Wolf's Den review video, from finished Premiere export to
ready-to-paste upload package plus cut Shorts.

**This skill needs real local filesystem access, ffmpeg, ffprobe, and Python.** It runs
in Claude Code or Cowork. It cannot run in plain claude.ai chat.

---

## 0. Trigger and Inputs

**Trigger:** Zac names a film or show and says he finished the review video for it.
Examples: "I just finished Weapons", "run the review pipeline on Predator Badlands",
"work up The Long Walk for a review."

**Only required input:** the movie title.

**Optional input:** an explicit folder path. If Zac gives a path, use it and skip the
search in Section 1.

**Do not ask clarifying questions before starting.** Locate, verify, and run. Surface
anything ambiguous in the Flags section of the finished package, not as a blocking
question up front. The only reason to stop is a missing transcript or a missing video
file, both covered in Section 1.

---

## 1. Locate the Project Folder

Default root:

```
L:\Winter Wolfs Den review show\Raw Footage
```

The movie folder is often nested one level deep inside a recording-session folder
(example: `Raw Footage\Mass recording 30 Aug\Good Boy (2025)\`). Search recursively,
do not assume it sits at the root.

**Matching rules:**
- Match case-insensitively on the movie title.
- Tolerate a trailing year in parentheses: `Good Boy (2025)` matches "Good Boy".
- Tolerate punctuation differences (colons, apostrophes, ampersands vs "and").
- If the `L:` drive is unreachable, say so once and stop. Do not silently fall back to
  a local path for this pipeline, the source video has to be real.
- If two or more folders match, list them with their last-modified dates and let Zac
  pick. Do not guess.

**Inventory the folder before doing anything else.** Log to the package:
- The transcript file (Premiere export, usually `.txt`, sometimes `.srt` or `.csv`).
- The finished video export (usually a single `.mp4`).
- Any `USE\` folder from a prior `wwd-review-photo-pull` run.
- Any raw dual-stream files (`.m4v` + `.aac`).

**Hard rules on source selection:**
- **Always cut Shorts from the finished single-file `.mp4` export.** Never from raw
  `.m4v` / `.aac` pairs. Those are bare elementary streams with no container timestamps
  and no audio track, and they have broken this pipeline before.
- **Check whether Premiere or Media Encoder is still writing.** If a `._00_` or similar
  temp file exists alongside the `.mp4`, or if `ffprobe` duration changes between two
  reads 30 seconds apart, the export is still running. Poll until the file size is
  stable for two consecutive checks, then proceed.
- Run `ffprobe` on the final `.mp4` and record exact duration, resolution, fps, and
  audio codec in the package header.

**Stop conditions:**
- No transcript found: stop, say which folder was searched, ask Zac to drop the
  Premiere transcript in.
- No finished `.mp4` found: produce the upload package from the transcript anyway, skip
  Sections 4 through 7 (audio and shorts), and flag it clearly at the top.

---

## 2. Read the Transcript (Whole Thing, No Skimming)

Read the entire transcript before generating a single line of output. Use only the
transcript. No memory of the film, no prior conversations, no invented moments.

### 2a. Timecode format trap, read this every run

Adobe Premiere transcripts export timecode as **MM:SS:FF** (minutes, seconds, frames),
not HH:MM:SS. A 16 minute video will show a line at `12:51:25`, which is 12 minutes
51 seconds and 25 frames, not 12 hours.

Convert to seconds before any ffmpeg call:

```
seconds = MM*60 + SS + (FF / fps)
```

Pull `fps` from ffprobe on the actual export (WWD reviews are 30fps). Verify the
conversion by checking that the last transcript timecode lands within a few seconds of
the ffprobe duration. If it does not, the assumption is wrong, stop and say so.

Chapter markers in the description use **HH:MM:SS**, converted from the above.

### 2b. Speaker audit, do this before writing any host-specific line

Multicam review transcript mapping when diarization is present:
- Speaker 1 = Matt / Winter Wolf
- Speaker 2 = Zac / KingZ
- Speaker 3 = Gabby / Oracle
- Speaker 4 and up = guest or other crew

**If every line reads the same speaker label, there is zero diarization.** In that case:
- Attribute nothing to a specific host anywhere in the package.
- Never write "the two hosts" for a back-and-forth, it may be one host self-correcting.
- Put an ATTRIBUTION FLAG block at the top of the package saying so.

### 2c. Extraction pass

Pull and hold before writing:
- Total runtime.
- Primary franchise / IP / film keywords.
- The 5 to 10 most repeated phrases.
- Every major topic shift in chronological order with its timecode.
- The strongest verdicts, hot takes, disagreements, and surprising facts.
- Which segments got the most runtime.
- Any hard numbers spoken on air (budget, box office, scores, runtimes, dates).
- Any name or term that reads like a transcription garble. Flag it, never publish it.
  Precedent: "grease creature" and a name garbled as "Carrie Fisher" both had to be
  held on the Good Boy run.

---

## 3. Build the Upload Package

Write to the movie folder as `[Movie Title] - Upload Package.md`, plus `.docx`.
**Also save the .docx to the one reports folder (LOCKED 2026-10-19, Zac asked why packages were not there):** D:\WKP Reports\WWD Upload Packages\[Movie Title] Upload Package\<YYYY-MM-DD> - [Movie Title] Upload Package.docx. The movie folder keeps its copy for the editor, the reports folder is where Zac looks. The .md source stays in the repo at WWD\reports\[Movie-Title]-Upload-Package.md. Do both every run, then say both paths in the chat summary.

**One document, locked 2026-10-18 (Zac).** The shorts captions doc is merged into this
package. There is no separate `Shorts Captions` file anymore. Everything about one short
(file, cover, hook, all three platforms' copy, posting window, checks) sits together in
that short's own block in Section 7. Never split a short's info across sections.
Section order: header, 1 Title, 2 Full Description (chapters inside it), 4 Tags,
5 Hashtags, 6 Thumbnail, 7 Shorts (complete blocks), 8 Facebook, 9 Instagram, 10 Cards
and End Screen, 11 Posting Windows plus checklist, 12 Flags, 13 Fair Use (always last).
Keep giving two titles, Zac sometimes combines them. Every public piece stays SEO and
GEO friendly (keyword first, answer-shaped lines, named entities).

## UPLOAD ORDER FORMAT, LOCKED 2026-11-02 (Zac). Applies to every package from now on.
This replaces the section order above and overrides Sections 7, 8, 9, 10 and 11 where they
disagree. It does NOT reopen packages already shipped (Vision Quest 5 and 6 is done and posted,
shorts included, leave it alone). Zac follows the package top to bottom while uploading, so the
document runs in the exact order he does the work, and nothing he needs is in a different section.

ORDER: header, 1 Title, 2 Full Description (chapters inside), 3 Tags, 4 Hashtags, 5 Thumbnail,
6 Cards (exactly 3), 7 End Screen, 8 POST SEQUENCE, 9 Flags, 10 Fair Use (always last).

**6 Cards: ALWAYS exactly 3.** Card 3 is ALWAYS FrostCast (the flagship show). Cards 1 and 2 are
the best related videos that REALLY EXIST. All three sit before 00:05:00 (Zac 2026-12-03: before the 5 minute mark) and NONE in the intro: first card no earlier than about 00:01:30, spaced about a minute apart, each on a line that fits the linked video (average watch time),
tied to something said in that window. wwd-director must know every video and playlist on the
channel: the source of truth is WWD\data\video-inventory.md (refresh from VidIQ each run).
NEVER tell Zac to put a card or end-screen tile on a video or playlist that is not in that
inventory. Do not mention playlists unless one is verified there. If fewer than two real related
videos exist, use the best-performing real videos and say which, never a placeholder.

**8 POST SEQUENCE is one list in the order he posts. Every item carries its own time options
right there, never in a separate section:**
1. Full video publish: 3 time options.
2. Facebook post (copy + Firefly prompt + hashtags): 3 time options.
3. Instagram post (copy + Firefly prompt + hashtags): 3 time options.
4. Short 1 to 5, each as one complete block (file, cover, hook, checks, YouTube/IG/FB copy,
   3 time options, tick boxes). Spoiler shorts last.
There is no separate "Posting Windows" section and no separate shorts section.

**Time options (Zac is usually late posting):** give THREE concrete options per post, a best
slot, a good slot, and a late-but-still-fine fallback, each as a day and clock time ET, plus one
line on why. The times come from research, not generic advice: the channel's own numbers
(VidIQ audience and video data, D:\WKP\data\, WWD\data\post-times.md) first, outside
sources second, and the basis is stated. If the research file is older than 30 days, refresh it
before building the package and say so. Never give a single time.

### Package header

Source transcript filename and line count, ffprobe readout of the export, speaker-audit
result, and this line:

```
Voices in all copy: Winter Wolf (sharp, verdict-first) and KingZ (warm, connective).
Handles only. No review score stated. No em dashes.
```

### Section 1. SEO Title

Deliver a **Primary** and one **Alt**, plus two lines on why the primary won.

- Hard cap 100 characters. 60 is display truncation, not a cap. Aim under 70.
- **Primary keyword verbatim in the first 5 words.** Non-negotiable, this is the
  TubeBuddy 80%+ requirement.
- Front-load the film or franchise name. Include the year when the title collides with
  other releases.
- Emotionally charged, never a promise the video does not pay off.
- Include one high-intent phrase: Review, Breakdown, Ending Explained, Honest Take.
- **GEO layer:** the title should read as an answer to a question a person would type
  or ask out loud. "Good Boy (2025) Review: The $70K Horror Movie Filmed From a Dog's
  POV" answers "what is Good Boy about and why does it matter" in one line.

Good: `Good Boy (2025) Review: The $70K Horror Movie Filmed From a Dog's POV`
Bad: `Our Thoughts on the Movie`

### Section 2. Description

Structure, in this order:

1. **Answer-first opening paragraph.** Two to four sentences. Lead with the single
   strongest concrete fact from the transcript. The primary keyword appears verbatim in
   the first sentence. Written so an AI answer engine could lift it as a standalone
   answer to "what is [film] about" or "is [film] worth watching."
2. **Spoiler note**, if the review goes deep on a reveal. Say roughly where it starts
   and give the reader an exit chapter.
3. **QUICK ANSWERS block.** Three to five short Q and A lines pulled from the
   transcript. This is the GEO workhorse, it is what Google AI Overviews, Ask YouTube,
   ChatGPT Search, and Perplexity actually pull from. Format:
   ```
   QUICK ANSWERS
   Is Good Boy actually scary? ...
   How long is Good Boy? ...
   Where can I watch Good Boy? ...
   ```
   Every answer must be a fact stated in the transcript. Never fill a gap from outside
   knowledge without flagging it.
4. **Entity-loaded bullets.** The major discussion topics, using transcript language.
   Named entities carry weight here: film title, director, cast, studio, streamer,
   franchise, year.
5. **One comment-driving question.**
6. **CHAPTERS block.** Built per the rules below, written right here in the description.
7. **Hashtags.** See Section 5 below.
8. **Fair use disclaimer**, the Section 13 block, pasted as the last thing in the
   description.

Write the whole description as ONE paste-ready block, so Zac copies it once. Never state
a final review score in the description. Tease only.

**No separate chapter section (2026-10-18, Zac).** The chapters live only inside the full
description. There is no Section 3 anymore. Chapter rules:

**The first line is always this literal line, no exceptions:**

```
00:00:00 - Start
```

Then the first real theme-based chapter at the first actual topic shift, and onward.

- Format `HH:MM:SS - Title`, converted from the Premiere MM:SS:FF timecodes.
- Minimum 8, maximum 14 total including the Start line.
- Group by theme, not every small transition. Heavy discussion blocks get more runtime
  before the next marker.
- Chapter titles are answer-phrased and searchable, each one reads like a mini clickable
  episode. `What The Movie Is Really About` beats `More Discussion`.
- Include the IP name in at least the first two or three chapter titles.
- Never invent a timestamp. Every marker traces to a real transcript line.

### Section 4. Backend Tags

Comma-separated, hidden tags. **Target 450 to 500 characters total, hard cap 500.**

Composition:
- Exact-match short phrases only. No descriptive sentences as tags.
- Standalone tags for: film title, film title + year, actor name, character name,
  director name, franchise, studio or streamer, year.
- IP + review / recap / breakdown / ending explained combinations.
- Long-tail variations a real person would type.

**Verify the character count with Python before writing it into the package.** Do not
eyeball it. Do not estimate.

```python
tags = "tag one, tag two, tag three"
print(len(tags))
```

Print the verified count into the package: `(Verified: 487 characters.)` If it lands
outside 450 to 500, cut the lowest-intent tags and re-count until it fits. Log what was
cut and why.

### Section 5. Hashtags

**HARD RULE (Zac, 2026-10-19): exactly 5 hashtags on YouTube, never more.** YouTube
penalizes channels that use more than five. Every one must be a high-volume tag that
gets new viewers: franchise/IP name, the movie, MovieReview, a big star name, genre.
**Never channel-branded tags** (#FrostCast, #WinterWolf, #WinterWolfsDen): nobody
searches them, they earn no views. Same five in the description and the package.
Instagram and Facebook posts keep their own counts in Sections 8 and 9.

**Never use #WinterWolfsDen.** The channel is too small for a branded tag to carry any
weight, it wastes a slot. (The Good Boy package used it. That was wrong, do not copy it
forward.) `#FrostCast` is fine on FrostCast content only, not on review videos.

### Section 6. Thumbnail Concept

- If a `USE\` folder exists from `wwd-review-photo-pull`, reference the actual filenames
  and say which image goes where. One poster only, never two poster-style key arts.
- Give a concrete composition: base image, secondary image, text stack with the actual
  words baked in, color grade.
- **Text must be real text, never a blank placeholder banner.**
- Pull the text stack from the strongest number or verdict in the transcript.
- Never state a review score on the thumbnail.

### Section 7. Shorts (one complete block per short)

**Five clips maximum, ship 7 and above, there is no hold verdict.** See
`shorts-factory.md` Section 2 for selection. Each short gets ONE block with everything
about it, in this order, strongest first (same order as the posting order):

```
### Short N: <plain name>  (post Nth, window: <from Section 11>)
File: shorts\clipN_slug.mp4   Cover: shorts\clipN_slug_cover.png
Length / source: 47.2s, 02:21 to 03:07 of the full video
On-screen hook: "FOUR TO EIGHT WORDS"
Opens on: "first five spoken words"   Ends on: "last few words"
Checks: spoiler? swearing? anything to listen for

YouTube title / YouTube description + 3 to 4 hashtags
Instagram caption + 4 to 5 hashtags
Facebook caption

Why it ships: score, hook, mid-clip beat, ending/loop (two or three lines)
Tick: [ ] YT  [ ] IG  [ ] FB
```

Per-platform copy rules are in `shorts-factory.md` Section 11. Never identical copy across
the three.

### Section 8. Facebook Post

- Opening line is a hook built on the strongest concrete fact.
- 3 to 5 sentences. Facebook gets more crew storytelling and breathing room.
- One direct question.
- `[VIDEO LINK]` placeholder.
- 3 to 5 hashtags.
- One Adobe Firefly image prompt in brackets. **Firefly prompt format: subject first,
  descriptors second, style keywords last.** No cinematic instruction language. No actor
  likenesses, no logos, no readable text in the generated image.

### Section 9. Instagram Post

- Hook in line one, Instagram truncates after it.
- 4 to 6 lines max, exits quickly.
- Primary keyword and IP name in the first sentence.
- 5 to 8 hashtags, more than Facebook.
- **Image rules (Zac, 2026-10-19, replaces "square or vertical"):** Instagram only publishes
  photos with an aspect ratio between 4:5 and 1.91:1, and every image in one post must
  share the same ratio. Zac posts the video thumbnail (16:9) together with the Firefly
  picture, so generate the picture horizontal at 16:9 to match the thumbnail. Never ask
  for vertical or square here. State "16:9 horizontal" in the prompt.
- One Firefly prompt, 16:9 horizontal, bold and high contrast, negative space at the
  top for a text overlay.

**Never post identical copy across platforms.** Always split.

### Section 10. Cards and End Screen

**HARD RULE (Zac, 2026-10-19): every card sits inside the first 3 minutes (00:00:00 to
00:03:00).** Most viewers only watch that far, so a card later than that is wasted. Tie each
one to something said in that window (a movie, show or topic the hosts name). Outro
mentions of other videos go on the end screen, never cards.

**Cards:** 2 to 3, placed at natural pause points, with the exact HH:MM:SS timestamp and
a stated destination type (another review on a related film, a playlist, a FrostCast
episode covering the same IP). If the actual destination video cannot be verified, say
so and mark it for Zac or Matt to fill in rather than inventing a title.

**End screen:** last 15 to 20 seconds, starting from the final chapter marker.
- Subscribe element, standard placement
- "Watch Next" tile, most recent review or best-performing related review
- Second tile, relevant playlist if one exists

Flag clearly that channel analytics and current playlist structure are not visible from
this pipeline, so destinations are structural recommendations, not verified links.

### Section 11. Posting Windows (flexible, timed from when the full video goes live)

**Changed 2026-10-18 (Zac): life gets in the way, so no fixed clock times or dates.**
Give windows measured from "the full review goes live" (call it hour 0), built on best
practice. Sources disagree on exact times (checked 2026-10-18: Hopper HQ, SocialPilot,
Blogging Wizard/Statusbrew, Postsyncer), but they agree that timing matters most for the
long video's first day or two, that Shorts reward consistency more than an exact time, and
that the channel's own YouTube Studio "When your viewers are on YouTube" chart beats any
generic number. Default windows:

- **Full review:** whenever it is ready. A weekday late morning or a weekend morning is a
  good default, not a rule.
- **Instagram and Facebook promo posts:** same day, within 1 to 3 hours of hour 0.
- **Short 1:** 24 to 48 hours after hour 0. Leave the long video its first day alone so
  the early clicks go to it.
- **Each next short:** 1 to 2 days after the one before. Keep a steady rhythm; skipping a
  day is fine, posting two the same day is not.
- **Time of day for shorts:** weekday evenings (about 6 to 10 PM ET) or weekend
  afternoons (about noon to 6 PM ET) when it is possible. Any time beats not posting.
- **Same short on Instagram and Facebook:** anytime the same day as the YouTube one.
- **Spoiler shorts:** not before about 72 hours after hour 0.
- V2 follow-up posts the following weekend, a secondary angle, never the same as V1.

End with a short checklist (one line per short in posting order with its window and tick
boxes) plus the click-by-click YouTube Studio and Meta Business Suite steps from
`shorts-factory.md` Section 11. Do not post any short before the full review is live.

### Section 12. Flags and Production Notes

Everything that needed a judgment call, everything unverified, everything that broke.
Transcription garbles held back. Speaker attribution gaps. Runtime discrepancies between
source files. Numbers spoken on air that do not reconcile with each other. Missing files.
Anything Zac or Matt has to decide.

Be direct here. An unflagged assumption that reaches publish is worse than a long flags
section.

### Section 13. Fair Use Disclaimer (always the last section)

Same block on every video, never reworded per upload (source: the End of Oak Street
package). It is also pasted at the very end of the full description in Section 2.

```
FAIR USE DISCLAIMER

Copyright Disclaimer under Section 107 of the Copyright Act of 1976:
Allowance is made for fair use for purposes such as criticism, comment,
news reporting, teaching, scholarship, education and research. Fair use
is a use permitted by copyright statute that might otherwise be infringing.

All footage, images, audio and other material appearing in this video are
the property of their respective owners and are used here for the purpose
of critical review and commentary. No copyright infringement is intended.
Winter Wolf's Den does not claim ownership of any third party material.

This video is transformative in nature. It contains original commentary,
criticism and analysis, and is not intended to substitute for the original
work in any way.

If you are a copyright owner and believe material in this video has been
used improperly, please contact us directly and we will address it promptly.
```

---

## 4. Extract the Audio

Create `[movie folder]\AUDIO\` and extract from the finished `.mp4`:

```bash
ffmpeg -i "Movie Title.mp4" -vn -c:a libmp3lame -b:a 192k "AUDIO/Movie Title.mp3"
```

Verify with ffprobe that the output duration matches the source within 0.5 seconds.
Report the file path and duration in the package.

---

## 5 to 7. Shorts and Reels (Part 2)

**Part 2 lives in `shorts-factory.md` in this skill folder. Read it in full before
cutting anything. It owns clip selection, frame-accurate cut points, vertical reframe,
burned-in captions, hook text, cover frames, rendering, QC, and the captions document.**
It supersedes whatever this file used to say about Shorts, including the old "ship at 6,
5 to 7 keepers, HOLD FOR RE-TRIM, 59-second Instagram cap, 45 to 90 second bands" rules,
all of which were wrong and are retired.

The short version:
- **Five clips maximum, every one finished.** Score 1 to 10, ship only 7 and above. No held
  clips, no re-trim queue. Fewer than five clear 7, ship fewer.
- **Cut points come from silence detection**, not from block-level transcript timecodes.
  `python scripts\build_short.py analyze` once per review, `snap` per clip, `render` per clip.
- **Every clip is built, not cut:** blurred-fill 1080x1920 frame, burned-in Poppins
  captions, timed hook text, film tag, cover PNG plus a one-frame cover prepend, normalized
  audio. Never a center crop.
- **QC is mandatory and includes looking at frames.** ffprobe is not a visual check.
- **Output:** `shorts\clipN_slug.mp4` and `clipN_slug_cover.png`. All captions and
  posting info go in the Upload Package's Section 7 blocks (merged 2026-10-18), not a
  separate captions file.
- Length: working target 30 to 75 seconds, floor 20 seconds. YouTube Shorts and Instagram
  Reels allow 3 minutes now. Facebook Reels length is unverified, assume 90 seconds.

The audio extraction in Section 4 above is the same as shorts-factory.md Section 4. Do it
once.

---
## 8. Output Summary

At the end, report to Zac in chat, short:
- Folder used
- Files written, with full paths
- Clip count (every shipped clip is finished, there is no held category)
- The top 3 flags, nothing else

Do not restate the package contents in chat. He reads the file.

---

## HARD RULES, APPLY TO EVERY OUTPUT

1. **No em dashes anywhere.** Regular hyphens only.
2. **Handles only in anything public facing.** Winter Wolf, KingZ, Oracle, ReelDon.
   Never a real first or last name in a title, description, caption, post, thumbnail, or
   on-screen graphic. Matt requires this for employment reasons.
3. **Never describe WWD as veteran-owned.** Inaccurate, do not use it.
4. **Never use #WinterWolfsDen.**
5. **Never state a final review score** in a description, caption, thumbnail, or promo
   copy. Tease only.
6. **Chapter output always starts with `00:00:00 - Start`.**
7. **Backend tags Python-verified**, 450 to 500 characters, hard cap 500.
8. **Never invent a timestamp, a quote, a number, or a name.** Everything traces to the
   transcript or to the ffprobe readout.
9. **Flag every transcription garble, publish none of them.**
10. **No scripted host lines.** This pipeline writes copy for the channel, not words for
    the hosts to read on camera.
11. **Markdown output is fine, this is internal.** If Zac asks to send any of it to a
    sponsor, partner, or collaborator, convert to PDF or Word first.
12. **Do not ask permission mid-run.** Execute, then flag.
13. **Shorts follow `shorts-factory.md`, including its hard rules:** five clips max, all
    finished, burned-in captions, never center crop, look at the frames before shipping.
14. **Stay on the movie (LOCKED 2026-10-19, Zac).** A review's shorts, titles, hooks, descriptions, chapter titles and tags are about the movie under review. Do not build a short, hook or chapter around a tangent the hosts drifted into (another franchise, a studio's strategy, the DCU, a different movie's rating). Pick the next movie-focused moment instead. Other titles can appear only when a host says them inside a clip about this movie, and never in a title or hook.
15. **Tease, never give the verdict (LOCKED 2026-10-19, Zac).** Facebook posts, Instagram posts and the description opening must make people want to watch, not replace the video. Do not state the hosts' verdict, recommendation, "would watch again" answer or score in any of them. Lead with the hook: the question, the fight, the surprise, the argument between the hosts. The Street Fighter package failed this (the Facebook post handed over the verdict).
16. **Marketing copy goes through the departments before it reaches the report (LOCKED 2026-10-19, Zac).** The description, Facebook post, Instagram post and per-short captions are drafted, then sent to `copywriting` (description) and `social-media` (FB, IG, short captions) via `marketing-director`, then run through `no-ai-slop`, THEN written into the package. Pipeline facts (chapters, tags, header, cards, timings) stay with this skill. Log which agent touched which section. If an agent is unavailable, say so in the package header instead of silently hand-writing it.

---

## Reference: Good Boy (2025)

The Good Boy run is the working reference for output shape. Two known deviations to
correct going forward: it used `#WinterWolfsDen` (banned, see rule 4) and its chapter
list opened on `00:00:00 - Good Boy Cold Open` instead of the required
`00:00:00 - Start` line (see rule 6).
