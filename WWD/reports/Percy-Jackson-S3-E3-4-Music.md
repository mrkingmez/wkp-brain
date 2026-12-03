# Percy Jackson S3 Eps 3 and 4: music (intro sting and outro only)

Job: wwd-director brief 2026-12-01. Music is intro and outro only, never under talk. Nothing generated, nothing spent. Nobody heard any file (no audio hearing); numbers are ffmpeg measurements on 2026-12-01.

## Picks

### INTRO sting: owned, ready, no change needed
- File: `P:\WWD Kit\Percy Jackson Intro\Intro Sound Mix (6 s, owned sounds).wav`
- Length 6.000 s, -20.0 LUFS, true peak -1.9 dBFS. Already inside the 6 s rule, and it is the same intro the series already uses, so no trim.
- Place: start at frame 1 with the Firefly title video `Intro - Percy Jackson S3 Firefly Title (silent MP4).mp4` (8.0 s, series intro kit) or the 6 s `Intro - Percy Jackson Trident Tide (MP4).mp4`. If the title video is used as the opener, the sting is 6 s and ends 2 s before the video ends; fade the last 0.35 s.
- Level on the timeline: sting plays before the first spoken word, so it can sit at 0 dB (-20 LUFS is already quiet against the -14 LUFS target). If the first spoken word starts inside the 6 s, duck it 20 dB under the voice from that word. Not tested in a cut.
- Working copy: `D:\WKP\scratch\pj34\music\PJ34-intro-6s-copy.wav` (stream copy, byte-identical audio).
- Rights: OWNED, license unproven for the parts. Built from owned sounds (Adobe SFX library, which Zac cleared as free to use 2026-11-17, plus Adobe music one-shots, no license file on disk). Receipt on disk: none for the Adobe music one-shots. Component list is in `D:\WKP\WWD\reports\PJ-Intro-Redesign-2026-11-23.md` section 5. Content ID risk: low (one-shots, no tune).

### OUTRO (18 s, same length as the EP 1 and 2 plan: 6 s Next Up card plus 12 s End card): owned
- File: `L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3` (117.16 s, file date 2022-03-24, the WWD channel theme).
- Trim: IN 0:00.0, OUT 0:18.0 (starts at full level on the first frame, with no silent lead, so start it exactly on the first frame of the Next Up card). Source runs hot (-11.3 LUFS, peak +0.5 to +0.8 dBFS), so take -3 dB and fade out the last 2.0 s (16.0 to 18.0).
- Result measured: 18.000 s, -16.1 LUFS, true peak -2.4 dBFS. Place it at that level over the cards only; no talk is on screen then. If the last host words run into the card, start the music on the first frame after the last word.
- Ready cut: `D:\WKP\scratch\pj34\music\PJ34-outro-18s.wav` (48 kHz stereo). Original is untouched.
- Rights: OWNED, license unproven. It is Zac's own channel theme per the catalog and WWD kit notes, but origin is NOT KNOWN on disk (tool, plan, library). The EP 1 and 2 rights note already asks Zac where it came from. wwd-rights: carry the same open question, status "owned, origin unrecorded".

## Do NOT use
- "Tide of Heroes" (`D:\WKP\scratch\pj-music\tide-of-heroes.wav`): origin NOT KNOWN, an open upload-blocking flag on EP 1 and 2. Not reused here.
- `D:\WKP\scratch\pj-music\intro-6s.wav` and `outro.wav` (EP 1 and 2 assembly): the cut list says they were generated in ElevenLabs by Jarvis, with the Individual Use terms question still open. Not reused. Per the ElevenLabs terms retrieved 2026-11-30 (Individual Use Only for Creator and Pro, online commercial use allowed except film, TV, radio), keep them out until Zac rules.
- Adobe stand-ins `HornsE05`, `OrchHits01-C`, `HornsFrenchEnding01` (EP 1 and 2 sound pull music candidates): usable as owned fallbacks, license unproven (Adobe Music tree has no license file on disk). Fallback outro: `HornsFrenchEnding01.wav` (9.0 s) is shorter than 18 s, so the theme is the better pick.

## Rights table for wwd-rights
| Item | Path | Status | Receipt | Risk |
|---|---|---|---|---|
| Intro sting | P:\WWD Kit\Percy Jackson Intro\Intro Sound Mix (6 s, owned sounds).wav | owned, license unproven for Adobe music one-shots; Adobe SFX parts free per Zac 2026-11-17 | none on disk | low |
| Outro | L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3 (0 to 18 s) | owned, origin NOT KNOWN | none on disk | low to medium until Zac names the source |
| Suno prompt below | not generated | not cleared: Suno rights need a paid plan on the day of the Download | none | do not use until generated on Pro or Premier and receipt saved |

## Fallback and optional Suno prompt (written only, NOT generated, no spend)
Only needed if Zac decides the channel theme is wrong for this video or its origin turns out to be a problem. Owned picks above mean this video does not wait on it. Needs Zac's yes and a paid Suno plan on the day (commercial rights only for tracks made on Pro or Premier; Download rights then persist per Suno terms retrieved 2026-11-22; no copyright guarantee, Content ID can still flag).

Outro, instrumental, 18 s target (ask for about 30 s, cut to 18 s with a 2 s fade).

Style box:
`instrumental, playful heroic fantasy adventure, bright orchestral with light percussion and a warm brass melody, sea breeze feeling, 112 BPM, major key, quick confident build, short triumphant ending, no vocals`

Lyrics box (section tags only):
```
[Instrumental]
[Intro: light strings and snare, 4 bars]
[Main theme: brass melody over driving strings]
[Short outro: big final chord and stop]
```

Exclude box: `vocals, lyrics, choir singing, dubstep, trap drums, lofi, heavy metal, sad, horror, comedy cartoon sounds`

Sliders to try: Weirdness about 30 percent, Style Influence about 70 percent. Bolder variant: swap the style line to `cinematic sea adventure, rolling taiko and low strings, rising horns, mythic and driving, 100 BPM, minor to major lift`, Weirdness 45 percent.

Try plan: 2 or 3 tries, pick the one whose first 2 s starts at full level (the card needs a clean first frame) and ends on a resolved chord. Check length, measure ebur128, save proof of plan and creation date before use. Never prompt for a living artist, a named song or the show's score; none is named here.

## Check line
Verified by ffprobe and ebur128 on 2026-12-01: intro sound mix 6.000 s -20.0 LUFS peak -1.9; theme outro cut 18.000 s -16.1 LUFS peak -2.4; both files exist on P: and L:; read EP 1 and 2 sound pull, rights note and assembly cut list. NOT verified: any listening, how the theme sounds against these cards, Main Channel Theme origin, Adobe music one-shot license, Suno anything (nothing generated), how the E3-4 run sheet places music (no EP 3 and 4 run sheet read).
