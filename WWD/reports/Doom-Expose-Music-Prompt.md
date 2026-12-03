# Doctor Doom Expose: music prompt (internal, music, 2026-11-30)

Prompt only. Nothing generated, no credits spent, nothing heard (I cannot hear audio). Spend on any generation is Zac's yes.

## Rule note
WWD lock (2026-10-17): music is intro and outro only, no bed under talk. This expose is faceless and Zac asked for a bed, so (c) is an OPTIONAL low bed for devils-advocate and Zac to rule on. Cut (a) and (b) first; they fit the lock either way.

## Owned first (check these before any generation)
All from `data\assets\music-catalog.md`. Names only, NOT heard. Loudness not measured (measure with ebur128 before use). Rights: "owned, license unproven" (Storyblocks-style IDs with no plan proof on disk; "unknown" files have no source record).
- `dark-skies-of-doom_Gkbb9NEu.mp3` (199.9 s, Storyblocks-style ID). Best name match for a bed or outro source. Cut 20 s outro and a low bed from it.
- `cinematic-drums-choir-voices_MyYKaSSO.mp3` (31.0 s) and the two `_fJj56rB_` copies (34.0 s, unknown source). Name says choir, fits a 6 s sting or 20 s outro cut.
- `the-age-epic-full-01_f1YwY8N_.mp3` (134.0 s, unknown) and `orchestral-debut_GJF-kSNu.mp3` (196.3 s) for a longer slow-build bed candidate.
- `L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3` (117.2 s): channel theme, use if Zac wants brand continuity over a Doom-specific cue.
- Owned fallback rule: build a 6 s sting and 20 s outro from the choir file with ffmpeg so the job never waits on a spend. Copy picks to `P:\WWD Kit\Doctor Doom Expose\Sounds\`.

## Shared style spine (paste in every prompt)
Dark regal cinematic orchestral, low brass and mixed choir, cold menace, D minor, 60 BPM, instrumental, no vocals with words, no lyrics. Original theme, no quotation of any existing film or TV score or superhero theme.

## (a) 6 second intro sting
Prompt: "Instrumental cinematic sting, 6 seconds. One deep low brass chord swells from silence over 3 seconds, a hushed mixed choir enters on a sustained D minor chord with no words, one hard timpani hit at 4 seconds, then a clean cut to silence at 6 seconds. Regal, cold, menacing. D minor, 60 BPM. No melody, no vocals with lyrics, original, not resembling any existing film or superhero theme."
Note: ElevenLabs composition-plan chunks must be 3 s or longer; for the hard stop use a 3 s plan (swell, hit) plus 3 s of tail, or trim with ffmpeg afterward (more reliable).

## (b) 20 second outro
Prompt: "Instrumental cinematic outro, 20 seconds. Slow regal motif on low brass over sustained choir pads, cold and commanding, no words. Seconds 0 to 12 hold steady and low. Seconds 12 to 18 the choir and brass rise into a final full chord. Final chord rings and fades to silence by 20 seconds. D minor, 60 BPM. Original theme, no vocals with lyrics, not resembling any existing film or superhero theme."

## (c) Optional low bed (needs a ruling, see Rule note)
Prompt: "Instrumental dark ambient cinematic bed, 90 seconds, loopable. Very low sustained strings and distant choir pad, a slow pulse of low brass every 8 seconds, cold and tense, very sparse. No melody, no drums, no vocals with lyrics, no sudden hits, steady dynamics so voice sits over it. D minor, 60 BPM. Original, not resembling any existing film or superhero theme."
Mix note for wwd-sound: if used, set about 18 to 20 dB under the voice, fade under the cold open and out before the verdict. Measure with ebur128; target video loudness -14 LUFS, -1 dBTP.

## Exclude and bolder variant
Exclude: lyrics, vocals with words, drums kit, electric guitar, synth lead, trailer risers, any named composer, film, character theme.
Bolder (b): swap "low brass" for "low brass and pipe organ" and end on an unresolved minor chord with no final ring.

## Try plan
2 or 3 tries per cue (one generation each, never retried blindly). Pick by ear (Zac auditions). Keep proof of plan and creation date.

## Rights, one line
ElevenLabs Music terms (retrieved 2026-11-30, https://elevenlabs.io/music-terms): a paid Creator plan allows online commercial use (not film, TV, radio, Studio Games), no attribution. The Free tier is non-commercial or needs attribution, so generate only on the paid plan, with the plan active when the track is made. Keep proof of plan and creation date. No indemnity; you clear the output and owe any AI disclosure. License answered (Zac 2026-12-01): paid plan, online commercial use OK. Buying the plan is still your money yes.
