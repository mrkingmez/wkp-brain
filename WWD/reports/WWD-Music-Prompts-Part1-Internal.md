# WWD Music Prompts Part 1: internal notes (music agent, 2026-11-30)

Order: wwd-director, Zac order 2026-11-30. ElevenLabs Music prompts only. Nothing generated, no credits, nothing heard, nothing posted or emailed. Zac-facing text for A and B is in the final handback message; this file holds sources and caveats.

## Sources used
- Prompt rules: Ian-Trailer-Music-Internal-Notes-2026-11-30.md (official ElevenLabs best-practices and composition-plans docs, retrieved 2026-11-30 by this agent): chunks 3 to 120 s, mark silences explicitly, state length, BPM and key, "instrumental only", negative styles liberally, narrate in order. Not re-fetched today.
- Locks: REFERENCE\LOCKS.md line 58 (review intro stomp-and-clap sting 6 s or less, 2026-11-19), WWD\CLAUDE.md (music is intro and outro only, tone must match the movie), memory\feedback-intro-length.md (outro length not given, state it; one generation cut into intro and outro is Zac's preference).
- Catalog: data\assets\music-catalog.md and L: / P: folder listings (2026-11-30).
- ElevenLabs rights (from the Ian notes): plan must be active when the track is made; a paid Creator plan allows online commercial use except film, TV, radio, no attribution (terms retrieved 2026-11-30; "Individual Use Only" labels who holds the plan, it does not remove commercial rights); Free tier is non-commercial or needs attribution, so generate only on the paid plan; Content ID not addressed; the terms say online use and do not name YouTube.

## What exists (owned, license unproven for every row)
- Channel theme: `L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3`, 117.2 s, measured -11.3 LUFS, true peak +0.8 dBTP (hot, over -1 dBTP; trim at least 2 dB). Not heard. Origin unknown (2022-03-24; the file name suggests the channel's own theme, no receipt on disk).
- `L:\...\Audio\Draft Cinematic Intro.wav` 108.8 s, `incoming.m4a` 2.6 s, `mission failed.m4a` 3.3 s, `welcome back.wav` 20.1 s.
- Wolfie fanfare: built into `P:\WWD Kit\Stickers\Wolfie Award Nominee.mov` (made on this PC from owned files per Carrie-Edit-Run-Sheet.md; the earlier plan was a Suno S3 fanfare, I did not find a standalone fanfare audio file, only the sticker). Spec used in the Carrie sheet: bright brass, snare roll, 110 BPM, cheesy, cymbal crash end. The new sting avoids brass fanfare so it does not collide with the Wolfie sticker.
- Owned A Knight's Tale cuts, already built: `D:\WKP\scratch\akt-music\intro-6s.wav` (6.0 s, -14.2 LUFS, TPK -1.6 dBTP) and `outro-18s.wav` (18.0 s, -13.9 LUFS, TPK -1.5 dBTP), made from Adobe loop pack one-shots (Brit Stack chords in E, Horns E, Grind chords, crowd stomp 02). Adobe loop pack license UNPROVEN. These are the intro/outro family Zac last heard of, stomp plus chord plus horn in E, so the new prompt uses E minor and a stomp-clap-hit shape. Zac's verdict on the family is not recorded other than "12 s was too long".
- Percy Jackson 6 s owned mix: `P:\WWD Kit\Percy Jackson Intro\Intro Sound Mix (6 s, owned sounds).wav` (-20.0 LUFS, TPK -1.9).
- Joust logo sting sound pack in `P:\WWD Kit\Joust Logo Sting Sounds\` (numbered cue folders, cue sheet docx): a layered logo-hit pack, built for a different movie. Fire/whoosh layers can sit under a wolf-logo burn if the fallback is needed.
- No standalone burning wolf logo reveal audio found. The burning wolf logo reveal video itself was not located by name (searched kit folder names only); the run sheet or wwd-vfx should confirm the clip length before the sting is cut to it.

## Job A choices
- 6 s hard cap. Shape: 0.0 to 2.0 two stomps, 2.0 to 3.0 clap and breath, 3.0 to 3.5 rising swell, hit at 4.0 on logo landing, ring-out to 6.0 clean. Hit placed at 4.0 not 5 so the tail clears before the first host word; hosts open on speech (A Knight's Tale cut opened at 3 s), so run sheet decides overlap.
- E minor, 100 BPM (stomp-clap sits well, 2 beats = 1.2 s, so stomp at 0.0 and 0.6, clap at 1.2, hit at 3.6 or 4.2; I wrote times in seconds, not beats, because the model's reading of timestamps is UNTESTED).
- Outro: 15 s, same family, resolved ending, plus a one-take plan: a 21 s generation with chunk 1 = intro (0 to 6 s) and chunk 2 = outro (6 to 21 s). Risk: the cut at 6 s lands in the ring-out; the intro must be trimmed at 6.0 s with a 0.3 s fade. If the hit tail bleeds, use the separate generations. Chunk rule (3 s minimum) is met.
- Loudness target for both: -14 LUFS integrated with a trim, true peak -1 dBTP; generated music runs hot, measure after download.
- Prohibited-prompt check: no artist, song or film names in the prompts. "We Will Rock You" stomp-clap pattern is a famous rhythm, so the prompt describes the pattern as "two stomps and a clap" and does not name it. A Zac-facing note is not needed.

## Job B findings
- The pre-show countdown video row in TASKS.md is Blocked on Zac (he is finding the breakdown himself). No countdown file, script or notes found in REFERENCE, WWD\reports or the L: FrostCast and Audio folders (searched file names: nothing with "countdown"). The FrostCast cold open is not shipped, shot list blocked; WWD\CLAUDE.md names no FrostCast music.
- FrostCast EP 122 is in `L:\...\Frost-Cast\EP 122\` (recorded, transcript and chapters present); next recording per the board is Wed 2026-12-02 9 PM (board not re-read here; wwd-director holds the date). Nothing in the EP 122 folder is a countdown.
- Decision made without asking Zac: a countdown pair, not one long track. B1 pre-show countdown bed 60 s (loopable; Zac can loop it for a longer wait, the last 10 s builds to the start), B2 show intro hit 5 s. Reasoning: the lock says no music under talk, so B1 plays only before the hosts speak and B2 is the only music in the recorded episode. A 60 s bed is a guess at the pre-show length, not a measured one, and the real countdown may be 5 min; the loop plan covers that. This is a PROPOSAL; length can change when Zac's breakdown arrives.
- B2 is separate from the review sting (A) so the podcast has its own identity; it shares E minor and the stomp family so the channel sounds like one show.
- Owned fallback for B: `Main Channel Theme.mp3` (cut a 5 s tail or a 60 s section and trim 2 dB for the peak) or `Draft Cinematic Intro.wav`. Neither heard. License unproven.

## Open and untested
- ElevenLabs spend still needs Zac's yes (WWD-2026-11-19-02). Rights settled as above (paid Creator, online commercial use). Nothing here is DECISION QUEUED new; no new ID created.
- How ElevenLabs reads in-prompt timestamps: UNTESTED. If the hit lands off, trim in Premiere.
- No qa-director pass.

# Part 2 (music agent, 2026-11-30): funny song prompts and the Zac doc

Deliverable: `D:\WKP\WWD\reports\WWD-Music-Prompts.md`, docx `D:\WKP Reports\WWD Music Prompts\2026-11-30 - WWD Music Prompts.docx`, txt `D:\WKP\scratch\mail\WWD-Music-Prompts.txt`. Nothing generated, nothing heard, no credits, no email, no posting.

## Part 1 prompt texts were NOT on disk
This file never held the A1, A2, A3, B1, B2 texts (it says they were in the Part 1 handback message). I could not read them. I REWROTE all five from the shapes recorded in the Part 1 section above (E minor, 100 BPM, 6 s hit at 4.0, 15 s outro, 21 s one-take with a cut at 6.0, 60 s bed with hard cut, 5 s hit). If wwd-director holds the original Part 1 texts, swap them into sections 1 and 2 of the md and rebuild the docx. B2 hit time moved to 2.4 s (spec said 3.6 or 4.2 for a 5 s hit, that leaves under 1.5 s of ring-out, so I pulled it earlier). Sourced rules unchanged: Ian internal notes (chunks 3 s or longer).

## How ElevenLabs Music takes lyrics (retrieved 2026-11-30)
- Best practices (official, https://elevenlabs.io/docs/overview/capabilities/music/best-practices): "write your own lyrics for more creative control"; lyrics go with the prompt, the model uses lyrics plus the stated length to place vocals; timing cues like "lyrics begin at 15 seconds"; "instrumental only" to drop vocals. No lyric length cap or character limit stated. Does not show section-tag syntax for the prompt box.
- Composition plan (official, https://elevenlabs.io/docs/eleven-api/guides/how-to/music/composition-plans.md): NO separate lyrics field. Lyrics are plain text inside each chunk `text` field: section name in square brackets, lyric lines separated by line breaks, inline directions in curly braces, phonetic sounds in parentheses like (ooh). Vocal style belongs in `positive_styles`, styles must be English. Chunks 3 to 120 s, 30 max, text prompt and plan are exclusive.
- Chosen paste format: text prompt box, style paragraph first, then "Lyrics:" with the lyrics in section-tag form exactly as the writing room wrote them. UNTESTED that the prompt box honors square-bracket section tags (the docs show them only in the plan `text` field). If the take ignores the structure, the fallback is the composition plan with one chunk per section, lyrics in `text`, vocal style in `positive_styles`. I did not write the plan version.
- Source conflict: the UI editor help page uses square brackets for instrument cues, the API docs reserve curly braces for those. Not tested.
- No prompt character limit found. If the box rejects the length, drop the Avoid sentence first, then the timings.

## Singing problems (lyrics NOT edited)
- Parenthetical markers "(small)", "(small voice)", "(Wolf)", "(KingZ)", "(spoken, Wolf)" sit inside the lyrics. The model may sing them aloud. The prompt tells it not to, but it is the main risk. Chorus A line "(small) Does it hold up? (Wolf) Nope. (KingZ) It's wonderful!" mixes three voices in one line, hard for a single take.
- A Verse 2 has five lines, rhyme pattern breaks (done / scene / serene), and line 3 ("not close to done,") has no rhyme partner. The singer may rush or drop it. Writing room's own note says this is deliberate.
- A Verse 1 "forged in snow / that we know" and B markers trailing the line ("Short answer: nope! (Wolf)") put the voice tag after the words, easy to read as lyrics.
- "Worcester" is mispronounced often by singers, the prompt gives WUS-ter. B Verse 1 line 3 is a long line (about 15 syllables) at 112 BPM.
- Timing is a guess: about 215 sung words in A and about 210 in B against a 2:00 cap, NOT timed by ear. The 6-second spoken tag and 8 s spoken outro are tight. If the model runs over 2:00, it breaks the length; the A and B timings in the prompts total exactly 2:00.
- Clean 30 to 45 s chorus: A first chorus 36 s (0:46 to 1:22), B first chorus 30 s (0:29 to 0:59). Timestamp reading UNTESTED, find the stop by ear in Premiere.

## Rights and gates
- ElevenLabs license answered 2026-11-30 (paid Creator allows online commercial use, no attribution; generate only on the paid plan). Plan must be active when the track is made, keep proof of plan and creation date. YouTube synthetic-content box and "Song made with ElevenLabs Music" in the description per ruling item 9.
- Prompts name no artist, band, song or real voice, "generic" voices only. The Part 1 stomp-stomp-clap pattern is described, not named.
- Owned fallbacks, license unproven: akt-music cuts (Adobe loop pack), Main Channel Theme.mp3 (hot, trim 2 dB). Not heard.
- Gates: slop_check exit 0 on the md. No qa-director pass, no devils-advocate re-read of the prompts. Oracle lines need Gabby's yes, both songs need Matt.
