# Percy Jackson S3 Eps 3 and 4: Kit Report (wwd-vfx, 2026-12-01)

Internal bench report for wwd-director and wwd-run-sheet. Not Zac-facing.

## 1. End card (existing, reused)

`P:\WWD Kit\Cards\End Card - Percy Jackson S3 (MP4).mp4` (also `.mov`, `.png` beside it). ffprobe: h264, 1920x1080, 12.000 s, aac audio. Frames pulled at 1, 5.5 and 11.8 s and viewed. Text on card: "LOOK TO THE STARS", "THANKS FOR WATCHING", "LATEST UPLOAD", "BEST FOR YOU", "SUBSCRIBE", "NEXT: FROSTCAST, EVERY WEDNESDAY 9 PM ET", "THE WINTER WOLF'S DEN". No episode number, no title, no actor, no studio mark, no rating. Generic enough for Eps 3 and 4. VERDICT: reuse as is, no rebuild. (Frame at 11.8 s is the fade-out, text dimmed, that is by design.) Audio not heard by me.

## 2. Next Up cards

- `Next Up - Percy Jackson Season 3 (MP4).mp4` says "PERCY JACKSON / SEASON 3 EPISODE 1". DO NOT USE on this video. It names an old episode.
- `Next Up - Next Review (MP4).mp4` (6.0 s, h264 1920x1080, aac, frame at 3 s viewed): "NEXT UP / NEW REVIEW / COMING TO THE DEN". Safe fallback.
- NEW, built free (no credits): `P:\WWD Kit\Cards\Next Up - Percy Jackson S3 Eps 5 and 6 (MP4).mp4` plus `.mov` (same name). Text: "NEXT UP / PERCY JACKSON / SEASON 3 EPISODES 5 AND 6 / THE WINTER WOLF'S DEN". Text only, no verdict, no Disney mark, rating or date. ffprobe: h264, 1920x1080, 6.000 s, aac 6.000 s (mean -36.8 dB, peak -5.7 dB by volumedetect; short stinger cues, not heard by me). Frames at 0.2 s (fade in, dim), 3 s (full) and 5.8 s (fade out) viewed. Sub line fits, nothing touches the border bars.
- Recipe: `D:\WKP\.claude\skills\wwd-review-photo-pull\scripts\make_akt_cards.py next --title "PERCY JACKSON" --sub "SEASON 3 EPISODES 5 AND 6" --name "Percy Jackson S3 Eps 5 and 6"`. I used this builder, not make_arcade_kit.py `--only continue`, because the existing Percy Next Up cards and the A Knight's Tale set come from it, so the checkerboard look matches the Percy series cards. Built in `D:\WKP\scratch\pj34\kit\out\` first, copied with an exists check, nothing overwritten.
- CONFIDENCE: LOW on the title. The hosts did not name the next review in this recording (transcript ends with the sign-off at 00:48 and chip banter). Eps 5 and 6 follows the two-episodes-per-review cadence (hosts mention an eight-episode season, line 455) but nobody has said it. If Zac or Matt names something else, rebuild in minutes (same command, new title and sub). If unsure at export, use the generic Next Review card.
- Order PROPOSED: Next Up card, then the end card.

## 3. Kit pieces with exact paths (for wwd-run-sheet)

Stickers (`.mov` plus `.png` each, in `P:\WWD Kit\Stickers\`):
- `P:\WWD Kit\Stickers\Recommend Watch.mov`
- `P:\WWD Kit\Stickers\Save Yourself the Time.mov`
- `P:\WWD Kit\Stickers\Dumpster Fire.mov`
- `P:\WWD Kit\Stickers\Wolfie Award Nominee.mov`

Sticker lines in the transcript: I searched the recording transcript for recommend, worth a watch, go watch, skip, waste, dumpster, trash, garbage, award, nominee, wolfie, save yourself. NO host says any of the four sticker lines. Nearest hits are plain talk ("not a bad couple of episodes effects wise", line 1079; "this one look really good", line 251, about the Nemean Lion effects) which are opinions, not the sticker phrases. Rule: place none of the four. The hosts give mixed views, so a sticker would be a verdict the hosts did not state.

Transitions: `P:\WWD Kit\Transitions\` holds only `Blood Pour.mov`, which is horror and does NOT fit family fantasy. The modern and cross dissolve transitions are Premiere or pack items under `P:\Tools`, not in the Transitions kit folder; wwd-run-sheet should take them from the E1-2 run sheet and the media map (`D:\WKP\data\assets\media-map.md`) and not from this folder. I did not search P:\Tools this job.

Percy Jackson Intro files, `P:\WWD Kit\Percy Jackson Intro\`:
- `Intro - Percy Jackson S3 Firefly Title (MP4).mp4` (approved current intro, with sound)
- `Intro - Percy Jackson S3 Firefly Title (silent MP4).mp4`
- `Intro - Percy Jackson S3 Firefly Title (music alt A MP4).mp4`
- `Intro - Percy Jackson Trident Tide (MP4).mp4` and `Intro - Percy Jackson Trident Tide.mov` (code-built older intro)
- `Intro Sound Mix (6 s, owned sounds).wav`
- `Firefly source - approved Veo 3.1 clip (no title).mp4`, `Intro - Percy Jackson S3 Firefly Title (final frame).png`, `Intro Lockup Plate (last frame).png`, `PJ Trident Head.png`
I did not ffprobe the intro files this job (not asked); durations are in the E1-2 run sheet.

Host Tags, `P:\WWD Kit\Host Tags\`: `Host Tag - KING-Z.mov`, `Host Tag - Winter Wolf.mov`, plus green MP4 copies `Host Tag - KING-Z (MP4 green).mp4`, `Host Tag - Winter Wolf (MP4 green).mp4`. Handles only, no real names. Note the standing rule: no on-screen actor name tags (these are host tags, not actor tags).

Sounds folder already present from Eps 1 and 2: `P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds\` (cue files named for Eps 1 and 2 stops, plus `Spares\` with two rimshots). Eps 3 and 4 cue pull is wwd-sound and assistant-editor's job, not touched by me.

## 4. Not done, for the record
- No audio listened to (cannot).
- Intro and transition files not probed.
- Scratch folder `D:\WKP\scratch\pj34\kit\` left in place (deletes are often denied).

CHECK LINE: End card reused after frames at 1, 5.5, 11.8 s viewed and ffprobe 12.0 s with no episode text; new Next Up Eps 5 and 6 built free with make_akt_cards.py, ffprobe 6.0 s 1080p with audio, frames at 0.2, 3, 5.8 s viewed, title is a LOW-confidence guess (hosts named nothing) with generic Next Review card as fallback; zero sticker phrases said by hosts, so no stickers placed; nothing heard, intro and transitions not probed.
