# Doctor Doom Expose: Who Is Doctor Doom? (Doom narrates) - Edit Run Sheet

**Built on the 10-minute Script C (Doom narrates), for wwd-director.** Faceless character expose: the voice is the spine, pictures and clips ride on it, full frame on V1, nothing on camera.

**Every time on this sheet is an ESTIMATE.** Keyed to the voice file at 140 words a minute from the real word count of each line (1,368 spoken words, voice 0:06 to 9:52 after the 6 s sting, end card to 9:58). The pauses written in the script are not counted, so the real voice will run longer. When the real voice exists: lay it on A1, let Premiere transcribe it, search each stop's words, and slide the stop to where the words land.

Script: `D:\WKP\WWD\reports\Doom-Expose-Script-C-Doom-Narrates.md`. Picture track already assembled, silent: `L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom Expose Picture Track v1.mp4`.

Folders. Movie folder `L:\Winter Wolfs Den review show\EXPOSE\Doom\`. Pictures `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\`, spare pictures `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\_spare\`. Clips `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\`. Cards `L:\Winter Wolfs Den review show\EXPOSE\Doom\Cards\`. Sounds `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\`. Timing list `L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom-Expose-Timing-List.csv` (it also lists two or three alternate pictures for every beat that fits loosely).

## Rules in force

- Every picture MOVES (push in, pull out, pan, drift), never a static photo, and the move changes from stop to stop. A faceless expose may hold a moving picture up to 10 s, aim 5 to 8 s.
- No picture and no file is used twice. No actor name tags. Every picture and clip carries our own caption naming the issue or film.
- Clips: 11 clips, 74.0 s in all, each 6.0 to 7.2 s, muted, at least one full spoken line between any two. Rights asked for about 20 clips in a 24 minute cut, so a 10 minute cut sits well inside that.
- Nothing over the intro sting: the 6 s sting plays alone, the voice starts at 0:06.
- Music at the 6 s sting and the outro only. No bed under the voice. Sound effects ride on the transitions, plus one spoken moment marked Sound effect.
- Transitions: 83 of 91 picture, clip and card stops open on a designed Modern transition with its own paired owned sound, never the same move twice in a row. Plain Film Dissolve, Dip To Black and Cross Dissolve only on heavy beats (a father dying, a mother in Hell, a love lost, a child lost). Cross Dissolve on 2 stops. Hard cut on 1 stop (the first clip straight off the sting).
- No em dashes, no verdicts or scores on any card, no bleeping.

## Paste into the video description

`This video is a parody character profile of Doctor Doom, voiced as Doom by an original AI voice, and it is commentary and criticism. Comic covers and panels, film and trailer images and clips, game art and posters belong to Marvel, Disney and their partners and are shown briefly, one at a time, to comment on and illustrate what is said about them. Recap and trailer clips have their audio removed. We do not claim ownership of them and are not affiliated with or endorsed by Marvel or Disney. If you own something shown here and want it handled differently, contact us.`

Credit line for the Creative Commons item (add to the description): `Robert Downey Jr. photo by nagi usano, CC BY-SA 2.0, D23 Expo 2019.`

## Before you start (about 15 minutes)

1. **Import.** In Premiere drag these folders into the Project panel: `USE` (with its `_spare` subfolder), `clips`, `Cards`, `Sounds`. Also import the voice track when it exists, the sting `08 - intro sting 6s (cut from cinematic-drums-choir-voices).wav` and the outro `77 - outro 20s (cut from dark-skies-of-doom).wav` (both in `Sounds`).
2. **Tracks.** V1 pictures, clips and cards, full frame. A1 the voice. A2 the sting and the outro. A3 and A4 the transition sounds and the one sound effect, alternating so two sounds never sit on one track.
3. **Easiest build.** The finished silent picture track is `Doom Expose Picture Track v1.mp4` in `export`: drop it on V1, lay the real voice on A1, and slide the cuts to the voice with the Timing List open. If you build by hand instead, work down this sheet in order.
4. **Find each spot.** Once the real voice is transcribed, press Ctrl+F in the Transcript panel, type the stop's search words, click the line, and the playhead jumps to it.
5. **Pictures.** Drag the picture onto V1, set its length to the stop's end minus its start, then in Effect Controls > Motion set Scale and Position as the Motion line says (keyframe the start at the stop's first frame, the end at its last frame).
6. **Transitions.** Effects panel > search the move's name (for example `Zoom Blur Impacts`) > drag it onto the cut at the start of the stop, set the frame length in the stop's In line. Drop the stop's sound on A3 or A4 at the first frame of the transition, level as written. Levels are starting levels, set them by ear against the voice.
7. **Music.** Sting on A2 from 0:00, it is 6.0 s. The voice and the first clip start at 0:06. The outro starts on the end card, fade the last 3 s.
8. **Loudness.** Finish at -14 LUFS, -1 dBTP (Window > Essential Sound, or your usual chain).

## Transition kit

All moves are Premiere built-ins from the Modern Transitions set, no extra downloads. Each has its own owned sound (Adobe Production Elements copies in the `Sounds` folder, rimshot from the Adobe drum one-shots).

| Move | Click path in the Effects panel | Frames | Paired sound file | Level | Uses |
|---|---|---|---|---|---|
| Directional Blur Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Directional Blur Impacts | 8f | 02 - Whoosh Fly By 01.wav | -20 dB | 3 |
| Chaos Impacts | Video Transitions > Modern Transitions > Essentials > Chaos Impacts | 10f | 60 - Data Transmission Computer 01.wav | -22 dB | 3 |
| Flash Impacts | Video Transitions > Modern Transitions > Essentials > Flash Impacts | 10f | 74 - Burst 03.wav | -22 dB | 3 |
| Panel Wipe Impacts | Video Transitions > Modern Transitions > Transformers > Panel Wipe Impacts | 12f | 03 - Hit Impact Short 02.wav | -20 dB | 3 |
| Page Peel Impacts | Video Transitions > Modern Transitions > Transformers > Page Peel Impacts | 16f | 06 - Whoosh Short 01.wav | -20 dB | 3 |
| Clock Wipe Impacts | Video Transitions > Modern Transitions > Essentials > Clock Wipe Impacts | 14f | 13 - Whoosh Short 03.wav | -22 dB | 3 |
| Zoom Blur Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Zoom Blur Impacts | 10f | 20 - Hit Impact Short 03.wav | -20 dB | 3 |
| Stretch Impacts | Video Transitions > Modern Transitions > Essentials > Stretch Impacts | 8f | 04 - Hit Impact Metal 01.wav | -20 dB | 3 |
| Split Impacts | Video Transitions > Modern Transitions > Transformers > Split Impacts | 12f | 26 - Whoosh Multiple 03.wav | -22 dB | 3 |
| Mirror Impacts | Video Transitions > Modern Transitions > Transformers > Mirror Impacts | 12f | 27 - Whoosh Warble 03.wav | -22 dB | 3 |
| Ray Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Ray Impacts | 12f | 35 - Crystal Glow 02.wav | -22 dB | 3 |
| Burn Chroma Impacts | Video Transitions > Modern Transitions > Essentials > Burn Chroma Impacts | 12f | 22 - Whoosh Fire 02.wav | -20 dB | 2 |
| Flare Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Flare Impacts | 12f | 19 - Metallic Hit 01.wav | -20 dB | 2 |
| Neon Wipe Impacts | Video Transitions > Modern Transitions > Essentials > Neon Wipe Impacts | 12f | 29 - Laser Short 01.wav | -22 dB | 2 |
| Slice Impacts | Video Transitions > Modern Transitions > Transformers > Slice Impacts | 12f | 33 - Metallic Blast 01.wav | -22 dB | 2 |
| Luma Fade Impacts | Video Transitions > Modern Transitions > Essentials > Luma Fade Impacts | 18f | 24 - Stab Dark Short 01.wav | -22 dB | 2 |
| Slide Impacts | Video Transitions > Modern Transitions > Transformers > Slide Impacts | 12f | 10 - Whoosh Medium 02.wav | -20 dB | 2 |
| Mosaic Impacts | Video Transitions > Modern Transitions > Essentials > Mosaic Impacts | 12f | 62 - Electrical Zap 02.wav | -22 dB | 2 |
| Star Wipe Impacts | Video Transitions > Modern Transitions > Essentials > Star Wipe Impacts | 12f | 68 - Crystal Glow 03.wav | -22 dB | 2 |
| Burn Alpha Impacts | Video Transitions > Modern Transitions > Essentials > Burn Alpha Impacts | 12f | 40 - Whoosh Fire 03.wav | -20 dB | 2 |
| Blur Dissolve Impacts | Video Transitions > Modern Transitions > Essentials > Blur Dissolve Impacts | 16f | 66 - Descend 01.wav | -22 dB | 2 |
| Push Impacts | Video Transitions > Modern Transitions > Essentials > Push Impacts | 10f | 51 - Whoosh Medium 01.wav | -20 dB | 2 |
| Roll Impacts | Video Transitions > Modern Transitions > Essentials > Roll Impacts | 10f | 16 - Whoosh Fly By 02.wav | -20 dB | 2 |
| Light Sweep Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Light Sweep Impacts | 12f | 75 - Whoosh Laser 03.wav | -22 dB | 2 |
| Solarize Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Solarize Impacts | 12f | 73 - Feedback Sweep 01.wav | -22 dB | 2 |
| Radial Blur Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Radial Blur Impacts | 10f | 53 - Hit Impact Short 01.wav | -20 dB | 2 |
| Glow Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Glow Impacts | 14f | 48 - Bell Hit 02.wav | -22 dB | 2 |
| Light Leak Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Light Leak Impacts | 14f | 70 - Ascend 02.wav | -22 dB | 2 |
| Louver Impacts | Video Transitions > Modern Transitions > Transformers > Louver Impacts | 12f | 64 - Metallic Hit 03.wav | -22 dB | 2 |
| Travel Motion Impacts | Video Transitions > Modern Transitions > Animation > Travel Motion Impacts | 10f | 50 - Burst 01.wav | -22 dB | 2 |
| Flip Motion Impacts | Video Transitions > Modern Transitions > Animation > Flip Motion Impacts | 10f | 14 - Hit Impact Ping 02.wav | -20 dB | 2 |
| Fold Motion Impacts | Video Transitions > Modern Transitions > Animation > Fold Motion Impacts | 12f | 32 - Delay Short 02.wav | -22 dB | 2 |
| Block Motion Impacts | Video Transitions > Modern Transitions > Animation > Block Motion Impacts | 10f | 30 - Hit Impact Metal 03.wav | -20 dB | 2 |
| Phosphor Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Phosphor Impacts | 12f | 09 - Swell 02.wav | -22 dB | 2 |
| Wave Impacts | Video Transitions > Modern Transitions > Transformers > Wave Impacts | 12f | 42 - Hit Impact Ping 01.wav | -22 dB | 2 |
| Chroma Leak Impacts | Video Transitions > Modern Transitions > Lights & Blurs > Chroma Leak Impacts | 14f | 46 - Stab Dark Short 03.wav | -22 dB | 2 |

Heavy beats use Film Dissolve (20f), Dip To Black (16f) or Cross Dissolve (24f) (Effects panel > Video Transitions > Dissolve), silent.

## Stops

### 1. 0:00 - 0:06  |  INTRO STING (6 s, music, nothing on screen over it)  |  search: "With my new"
Said: nothing. The voice starts at 0:06.
Sound: owned music, the 6 s cut is ready: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\08 - intro sting 6s (cut from cinematic-drums-choir-voices).wav` (6.000 s). Put it on A2 at full level from 0:00. V1 holds black for these 6 s, no picture, no clip, no title over it.
No transition. Hard cut out to stop 2.

### 2. 0:06 - 0:13  |  USE VIDEO (clip 01, Robert Downey Jr. at the Marvel Hall H reveal, SDCC 2024)  |  search: "With my new"
Said: Doom: "With my new big movie coming, let me introduce myself. You will ..."
**USE VIDEO:** `Doom-01-reveal-RDJ-unmasked.mp4` from `00:00:00:00` to `00:00:06:12` (6.51 s, muted). Caption: Robert Downey Jr. at the Marvel Hall H reveal, SDCC 2024
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-01-reveal-RDJ-unmasked.mp4`. Source: Marvel Entertainment, Every MCU Reveal at SDCC 2024 (official recap, 2024-07-29) (id nf1Xv-qTsuw), in 00:15:45:01 to 00:15:51:13.
Hard cut in, hard cut out. Why: cold open straight off the sting.

### 3. 0:13 - 0:17  |  PNG 48 (Avengers: Doomsday (2026) poster)  |  search: "Doomsday opens Friday"
Said: Doom: "Doomsday opens Friday, December eighteenth. Less than three weeks from now. The ..."
Picture `USE\doom-doomsday-poster-mask-eyes.png` to 0:17 (4.6 s). Motion: push in, 100% to 114%. Caption: Avengers: Doomsday (2026) poster
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doomsday-poster-mask-eyes.png`
In: Directional Blur Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Directional Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\02 - Whoosh Fly By 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 4. 0:17 - 0:22  |  PNG 57 (Robert Downey Jr. at the 2019 Disney Legends ceremony, D23 Expo)  |  search: "The Russo brothers"
Said: Doom: "The Russo brothers direct, and Robert Downey Junior wears my mask. A ..."
Picture `USE\doom-cast-robert-downey-jr-d23-2019.png` to 0:22 (4.7 s). Motion: pan left to right, held at 112%. Caption: Robert Downey Jr. at the 2019 Disney Legends ceremony, D23 Expo
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-cast-robert-downey-jr-d23-2019.png`
In: Chaos Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Chaos Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\60 - Data Transmission Computer 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 5. 0:22 - 0:29  |  USE VIDEO (clip 02, Robert Downey Jr. at the Marvel Hall H reveal, SDCC 2024)  |  search: "A fine actor"
Said: Doom: "A fine actor. He has played a genius before. This time, he ..."
**USE VIDEO:** `Doom-02-reveal-RDJ-glasses-arms.mp4` from `00:00:00:00` to `00:00:06:19` (6.80 s, muted). Caption: Robert Downey Jr. at the Marvel Hall H reveal, SDCC 2024
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-02-reveal-RDJ-glasses-arms.mp4`. Source: same (id nf1Xv-qTsuw), in 00:15:54:01 to 00:16:00:20.
In: Flash Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Flash Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\74 - Burst 03.wav` at -22 dB, whole file, placed on the first frame of the transition.
Sound effect: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\12 - Rimshot01.wav` at -6 dB on the word "real" in "plays a real one", Doom's own joke, once in the video.

### 6. 0:29 - 0:37  |  PNG 43 (Avengers: Doomsday (2026) promo frame)  |  search: "So Before the"
Said: Doom: "So. Before the crowds arrive, let us take a look into who ..."
Picture `USE\doom-doomsday-teaser-hood-face.png` to 0:37 (8.6 s). Motion: pull out, 121% to 100%. Caption: Avengers: Doomsday (2026) promo frame
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doomsday-teaser-hood-face.png`
In: Panel Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Panel Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\03 - Hit Impact Short 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 7. 0:37 - 0:44  |  PNG 39 (Fantastic Four (2015 film))  |  search: "My name is"
Said: Doom: "My name is Victor von Doom. I was born in Latveria, to ..."
Picture `USE\doom-ff2015-file-latveria.png` to 0:44 (6.4 s). Motion: drift toward upper right, 104% to 118%. Caption: Fantastic Four (2015 film)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff2015-file-latveria.png`
In: Page Peel Impacts 16f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Page Peel Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\06 - Whoosh Short 01.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-latveria-flag.png`; `doom-latveria-map-atlas.png`; `doom-ff2015-doom-face.png`

### 8. 0:44 - 0:52  |  PNG 1 (Fantastic Four #5, July 1962 (Lee and Kirby))  |  search: "Two men put"
Said: Doom: "Two men put me on paper first, Stan Lee and Jack Kirby, ..."
Picture `USE\doom-ff5-cover.png` to 0:52 (8.1 s). Motion: pan right to left, held at 112%. Caption: Fantastic Four #5, July 1962 (Lee and Kirby)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff5-cover.png`
In: Clock Wipe Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Clock Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\13 - Whoosh Short 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 9. 0:52 - 0:58  |  USE VIDEO (clip 21, Fantastic Four #5 (1962), Marvel Recap)  |  search: "Lee chose the"
Said: Doom: "Lee chose the name because it was simple, and it sounded like ..."
**USE VIDEO:** `Doom-21-origin-FF5-debut-net.mp4` from `00:00:00:00` to `00:00:06:02` (6.09 s, muted). Caption: Fantastic Four #5 (1962), Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-21-origin-FF5-debut-net.mp4`. Source: Marvel Entertainment, 60 Years of Fantastic Four History in 90 Minutes, Marvel Recap (official) (id dZBgbT_jtmQ), in 00:10:50:19 to 00:10:56:21.
In: Zoom Blur Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Zoom Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\20 - Hit Impact Short 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 10. 0:58 - 1:06  |  PNG 85 (Fantastic Four #5, July 1962)  |  search: "looked at me"
Said: Doom: "looked at me and drew Death in an iron mask. Both were ..."
Picture `USE\doom-panel-ff5-prisoners-splash.png` to 1:06 (7.6 s). Motion: push in, 100% to 118%. Caption: Fantastic Four #5, July 1962
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ff5-prisoners-splash.png`
In: Stretch Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Stretch Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\04 - Hit Impact Metal 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 11. 1:06 - 1:11  |  PNG 13 (Doctor Doom #1, Dec 2019)  |  search: "Doom has more"
Said: Doom: "Doom has more than one origin. Every storyteller wants a piece of ..."
Picture `USE\doom-doctor-doom-2019-1-cover.png` to 1:11 (5.6 s). Motion: drift toward lower left, 104% to 114%. Caption: Doctor Doom #1, Dec 2019
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doctor-doom-2019-1-cover.png`
In: Split Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Split Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\26 - Whoosh Multiple 03.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff23-cover.png`; `doom-secretwars2015-1-cover.png`; `doom-super-villain-team-up-1-cover.png`

### 12. 1:11 - 1:18  |  PNG 6 (Fantastic Four Annual #2, Sept 1964)  |  search: "My father Werner"
Said: Doom: "My father, Werner, was a healer. Baron Fortunov summoned him to save ..."
Picture `USE\doom-ffannual2-cover.png` to 1:18 (6.4 s). Motion: pan up to down, held at 112%. Caption: Fantastic Four Annual #2, Sept 1964
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ffannual2-cover.png`
In: Mirror Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Mirror Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\27 - Whoosh Warble 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 13. 1:18 - 1:27  |  PNG 24 (Books of Doom #1)  |  search: "She died anyway"
Said: Doom: "She died anyway, and the Baron blamed my father. So we ran. ..."
Picture `USE\doom-panel-father-werner-books-of-doom-1.png` to 1:27 (9.0 s). Motion: pull out, 121% to 100%. Caption: Books of Doom #1
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-father-werner-books-of-doom-1.png`
In: Cross Dissolve 24f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Cross Dissolve. Silent. Why: a heavy beat, slow and plain.

### 14. 1:27 - 1:34  |  USE VIDEO (clip 03, Books of Doom, Marvel Recap)  |  search: "My mother was"
Said: Doom: "My mother was already gone. Cynthia. A witch. She bargained her soul ..."
**USE VIDEO:** `Doom-03-origin-Cynthia.mp4` from `00:00:00:00` to `00:00:07:05` (7.22 s, muted). Caption: Books of Doom, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-03-origin-Cynthia.mp4`. Source: Marvel Entertainment, Marvel Recap Doctor Doom Part 1 (official) (id 3g3uC58lpRE), in 00:04:08:01 to 00:04:15:06.
In: Ray Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Ray Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\35 - Crystal Glow 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 15. 1:34 - 1:38  |  PNG 23 (Books of Doom #2)  |  search: "people I have"
Said: Doom: "people. I have paid for that bargain every year since. I won ..."
Picture `USE\doom-panel-mother-cynthia-mephisto-books-of-doom-2.png` to 1:38 (4.4 s). Motion: pan down to up, held at 112%. Caption: Books of Doom #2
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-mother-cynthia-mephisto-books-of-doom-2.png`
In: Film Dissolve 20f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Film Dissolve. Silent. Why: a heavy beat, slow and plain.

### 16. 1:38 - 1:44  |  PNG 10 (Fantastic Four #200, Nov 1978)  |  search: "I won a"
Said: Doom: "I won a scholarship to an American university, and there I met ..."
Picture `USE\doom-ff200-cover.png` to 1:44 (6.0 s). Motion: push in, 100% to 118%. Caption: Fantastic Four #200, Nov 1978
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff200-cover.png`
In: Burn Chroma Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Burn Chroma Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\22 - Whoosh Fire 02.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff288-cover.png`; `doom-ff86-cover.png`; `doom-ultimate-doom-4-cover.png`

### 17. 1:44 - 1:49  |  PNG 4 (Fantastic Four #16, July 1963)  |  search: "I built a"
Said: Doom: "I built a machine to reach my mother among the dead. Reed ..."
Picture `USE\doom-ff16-cover.png` to 1:49 (4.7 s). Motion: pan left to right, held at 112%. Caption: Fantastic Four #16, July 1963
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff16-cover.png`
In: Flare Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Flare Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\19 - Metallic Hit 01.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-time-platform-legacy-of-doom.png`; `doom-panel-ultimate-uff12-reed.png`; `doom-ff57-cover.png`

### 18. 1:49 - 1:57  |  PNG 86 (Fantastic Four Annual #2, Sept 1964)  |  search: "Reed came into"
Said: Doom: "Reed came into my laboratory uninvited, looked at my papers, and said ..."
Picture `USE\doom-panel-ffannual2-college-experiment.png` to 1:57 (8.6 s). Motion: pull out, 121% to 100%. Caption: Fantastic Four Annual #2, Sept 1964
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ffannual2-college-experiment.png`
In: Neon Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Neon Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\29 - Laser Short 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 19. 1:57 - 2:03  |  PNG 5 (Fantastic Four #23, Feb 1964)  |  search: "Reed says he"
Said: Doom: "Reed says he only pointed out a mistake. Doom has never accepted ..."
Picture `USE\doom-ff23-cover.png` to 2:03 (5.6 s). Motion: drift toward upper right, 104% to 114%. Caption: Fantastic Four #23, Feb 1964
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff23-cover.png`
In: Slice Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Slice Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\33 - Metallic Blast 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff10-cover.png`; `doom-panel-axe-judgment-day4-reed-smarter.png`; `doom-ultimate-doom-1-cover.png`

### 20. 2:03 - 2:07  |  PNG 90 (Secret Wars (2015) #3)  |  search: "The blast scarred"
Said: Doom: "The blast scarred my face, and I left the university. I walked ..."
Picture `USE\doom-panel-sw2015-3-scarred-face.png` to 2:07 (4.3 s). Motion: pan right to left, held at 112%. Caption: Secret Wars (2015) #3
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-sw2015-3-scarred-face.png`
In: Luma Fade Impacts 18f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Luma Fade Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\24 - Stab Dark Short 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 21. 2:07 - 2:11  |  PNG 87 (Books of Doom #4 (2006))  |  search: "I walked to"
Said: Doom: "I walked to Tibet. I found an order of monks, and I ..."
Picture `USE\doom-panel-books4-tibet-snow.png` to 2:11 (3.3 s). Motion: push in, 100% to 114%. Caption: Books of Doom #4 (2006)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-books4-tibet-snow.png`
In: Slide Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Slide Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\10 - Whoosh Medium 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 22. 2:11 - 2:18  |  USE VIDEO (clip 05, Doctor Doom origin, Marvel Recap)  |  search: "of monks and"
Said: Doom: "of monks, and I made them mine. They forged my armor, and ..."
**USE VIDEO:** `Doom-05-armor-mask-forged.mp4` from `00:00:00:00` to `00:00:06:23` (6.97 s, muted). Caption: Doctor Doom origin, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-05-armor-mask-forged.mp4`. Source: same (id 3g3uC58lpRE), in 00:10:41:09 to 00:10:48:08.
In: Mosaic Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Mosaic Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\62 - Electrical Zap 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 23. 2:18 - 2:24  |  PICTURE (Books of Doom #6)  |  search: "Then I went"
Said: Doom: "Then I went home and took Latveria from the man who blamed ..."
Picture `USE\doom-panel-books6-latveria-march.png` to 2:24 (6.0 s). Motion: drift toward lower left, 104% to 118%. Caption: Books of Doom #6
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-books6-latveria-march.png`
In: Star Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Star Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\68 - Crystal Glow 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 24. 2:24 - 2:30  |  USE VIDEO (clip 08, Triumph and Torment, Marvel Recap)  |  search: "And every year"
Said: Doom: "And every year, I fought the Devil for my mother's soul. And ..."
**USE VIDEO:** `Doom-08-mephisto-mother.mp4` from `00:00:00:00` to `00:00:06:21` (6.86 s, muted). Caption: Triumph and Torment, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-08-mephisto-mother.mp4`. Source: Marvel Entertainment, Marvel Recap Doctor Doom Part 2 (official) (id s7ar4QqzAZs), in 00:04:57:22 to 00:05:04:17.
In: Film Dissolve 20f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Film Dissolve. Silent. Why: a heavy beat, slow and plain.

### 25. 2:30 - 2:36  |  PNG 17 (Triumph and Torment graphic novel; cover is a recent edition (Fandom upload 2026), original year not retrieved)  |  search: "Then nineteen eightynine"
Said: Doom: "Then, nineteen eighty-nine. Doctor Strange won a contest of the world's great ..."
Picture `USE\doom-strange-triumph-torment-cover.png` to 2:36 (5.6 s). Motion: pan up to down, held at 112%. Caption: Triumph and Torment graphic novel; cover is a recent edition (Fandom upload 2026), original year not retrieved
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-strange-triumph-torment-cover.png`
In: Burn Alpha Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Burn Alpha Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\40 - Whoosh Fire 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 26. 2:36 - 2:43  |  PNG 69 (Infamous Iron Man #12 (2017))  |  search: "I came second"
Said: Doom: "I came second, and the winner owed me a boon. Strange came ..."
Picture `USE\doom-panel-infamous12-mephisto.png` to 2:43 (7.3 s). Motion: pull out, 118% to 100%. Caption: Infamous Iron Man #12 (2017)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-infamous12-mephisto.png`
In: Blur Dissolve Impacts 16f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Blur Dissolve Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\66 - Descend 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-what-if-22-cover.png`; `doom-panel-ig4-cosmic-beings.png`; `doom-panel-secretwars2015-2-god-emperor-throne.png`

### 27. 2:43 - 2:50  |  PNG 66 (Infamous Iron Man #5 (2017))  |  search: "I won I"
Said: Doom: "I won. I freed her. I lost her love forever. The truest ..."
Picture `USE\doom-panel-infamous5-cynthia-simulacrum.png` to 2:50 (6.9 s). Motion: pan down to up, held at 112%. Caption: Infamous Iron Man #5 (2017)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-infamous5-cynthia-simulacrum.png`
In: Dip To Black 16f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Dip To Black. Silent. Why: a heavy beat, slow and plain.
If this picture does not fit the line, swap in: `doom-what-if-22-cover.png`; `doom-panel-books3-valeria-adult.png`; `doom-panel-doctordoom3-armor-flames.png`

### 28. 2:50 - 2:58  |  PNG 14 (Books of Doom #1, Jan 2006 (Brubaker, Raimondi))  |  search: "Years later Ed"
Said: Doom: "Years later, Ed Brubaker let me tell all of it again, in ..."
Picture `USE\doom-books-of-doom-1-cover.png` to 2:58 (7.7 s). Motion: push in, 100% to 118%. Caption: Books of Doom #1, Jan 2006 (Brubaker, Raimondi)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-books-of-doom-1-cover.png`
In: Push Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Push Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\51 - Whoosh Medium 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 29. 2:58 - 3:04  |  PICTURE (Books of Doom #3 (2006))  |  search: "It remembers a"
Said: Doom: "It remembers a girl I left behind, when I was young. Valeria. ..."
Picture `USE\doom-panel-books3-valeria-adult.png` to 3:04 (6.4 s). Motion: pan left to right, held at 112%. Caption: Books of Doom #3 (2006)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-books3-valeria-adult.png`
In: Roll Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Roll Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\16 - Whoosh Fly By 02.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-books1-valeria.png`; `doom-panel-owud2-doom-valeria.png`; `doom-panel-books6-latveria-march.png`

### 30. 3:04 - 3:13  |  PNG 31 (Fantastic Four (2005 film))  |  search: "Then Hollywood Julian"
Said: Doom: "Then Hollywood. Julian McMahon wore my mask first, in a film that ..."
Picture `USE\doom-ff2005-masked-hooded.png` to 3:13 (8.6 s). Motion: pull out, 121% to 100%. Caption: Fantastic Four (2005 film)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff2005-masked-hooded.png`
In: Light Sweep Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Light Sweep Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\75 - Whoosh Laser 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 31. 3:13 - 3:18  |  PNG 37 (Fantastic Four (2015 film), Doctor Doom)  |  search: "Toby Kebbell wore"
Said: Doom: "Toby Kebbell wore it next. I do not discuss that one. In ..."
Picture `USE\doom-ff2015-doom-face.png` to 3:18 (4.7 s). Motion: drift toward upper right, 104% to 114%. Caption: Fantastic Four (2015 film), Doctor Doom
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff2015-doom-face.png`
In: Solarize Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Solarize Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\73 - Feedback Sweep 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 32. 3:18 - 3:24  |  PNG 108 (The Fantastic Four: First Steps (2025) mid-credits scene)  |  search: "In the midcredits"
Said: Doom: "In the mid-credits scene of First Steps, a man in a green ..."
Picture `USE\doom-still-first-steps-doom-child.png` to 3:24 (6.9 s). Motion: pan right to left, held at 112%. Caption: The Fantastic Four: First Steps (2025) mid-credits scene
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-still-first-steps-doom-child.png`
In: Radial Blur Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Radial Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\53 - Hit Impact Short 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 33. 3:24 - 3:33  |  PNG 58 (Map of Europe with Latveria marked in red and its flag in the corner)  |  search: "Your Entertainment Weekly"
Said: Doom: "Your Entertainment Weekly calls this Doom a sorcerer of Latveria, and says ..."
Picture `USE\doom-latveria-map-atlas.png` to 3:33 (8.6 s). Motion: push in, 100% to 121%. Caption: Map of Europe with Latveria marked in red and its flag in the corner
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-latveria-map-atlas.png`
In: Glow Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Glow Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\48 - Bell Hit 02.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-latveria-flag.png`; `doom-ff2015-doom-closeup.png`; `doom-ffrotss-street.png`

### 34. 3:33 - 3:37  |  PICTURE (The Ultimates vol 3 #4 (2024))  |  search: "Close friends I"
Said: Doom: "Close friends. I will allow it. For the film. Now. What Doom ..."
Picture `USE\doom-panel-ultimates3-4-doom-mask-reed.png` to 3:37 (3.9 s). Motion: drift toward lower left, 104% to 114%. Caption: The Ultimates vol 3 #4 (2024)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ultimates3-4-doom-mask-reed.png`
In: Light Leak Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Light Leak Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\70 - Ascend 02.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-ultimate-uff12-reed.png`; `doom-ultimate-doom-4-cover.png`; `doom-ff10-cover.png`

### 35. 3:37 - 3:41  |  PNG 7 (Fantastic Four #57, Dec 1966)  |  search: "Now What Doom"
Said: Doom: "Now. What Doom can do. Begin with the brain. Reed Richards is ..."
Picture `USE\doom-ff57-cover.png` to 3:41 (3.9 s). Motion: pan up to down, held at 112%. Caption: Fantastic Four #57, Dec 1966
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff57-cover.png`
In: Louver Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Louver Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\64 - Metallic Hit 03.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff16-cover.png`; `doom-panel-time-platform-legacy-of-doom.png`; `doom-panel-ultimate-uff7-hooded.png`

### 36. 3:41 - 3:50  |  PNG 70 (Fantastic Four #1, Nov 1961 (Lee and Kirby))  |  search: "Reed Richards is"
Said: Doom: "Reed Richards is the only man I have ever met who could ..."
Picture `USE\doom-ff1-cover.png` to 3:50 (9.4 s). Motion: pull out, 121% to 100%. Caption: Fantastic Four #1, Nov 1961 (Lee and Kirby)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff1-cover.png`
In: Travel Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Travel Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\50 - Burst 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 37. 3:50 - 3:55  |  PNG 78 (Tales of Suspense #39, Mar 1963)  |  search: "Tony Stark's genius"
Said: Doom: "Tony Stark's genius? I deny it. He builds suits. I build nations. ..."
Picture `USE\doom-ironman-tos39-cover.png` to 3:55 (5.1 s). Motion: pan down to up, held at 112%. Caption: Tales of Suspense #39, Mar 1963
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ironman-tos39-cover.png`
In: Flip Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Flip Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\14 - Hit Impact Ping 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 38. 3:55 - 4:00  |  PNG 83 (Doomwar #2, 2010 (Maberry))  |  search: "Then magic My"
Said: Doom: "Then, magic. My sorcery is the equal of my science. Doctor Strange ..."
Picture `USE\doom-doomwar-2-cover.png` to 4:00 (4.3 s). Motion: push in, 100% to 114%. Caption: Doomwar #2, 2010 (Maberry)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doomwar-2-cover.png`
In: Fold Motion Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Fold Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\32 - Delay Short 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 39. 4:00 - 4:06  |  PNG 81 (Doctor Strange, Sorcerer Supreme #1, 1988; month not retrieved)  |  search: "Doctor Strange once"
Said: Doom: "Doctor Strange once worried that I would be chosen as the next ..."
Picture `USE\doom-doctor-strange-ss1-cover.png` to 4:06 (6.0 s). Motion: pan left to right, held at 112%. Caption: Doctor Strange, Sorcerer Supreme #1, 1988; month not retrieved
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doctor-strange-ss1-cover.png`
In: Block Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Block Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\30 - Hit Impact Metal 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 40. 4:06 - 4:15  |  PICTURE (Blood Hunt #5 (2024))  |  search: "In the Blood"
Said: Doom: "In the Blood Hunt, the dark spilled out across the world, and ..."
Picture `USE\doom-panel-bloodhunt5-doom-hood-face.png` to 4:15 (9.4 s). Motion: pull out, 121% to 100%. Caption: Blood Hunt #5 (2024)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-bloodhunt5-doom-hood-face.png`
In: Phosphor Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Phosphor Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\09 - Swell 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 41. 4:15 - 4:24  |  PICTURE (Secret Wars (2015) #2)  |  search: "I offered My"
Said: Doom: "I offered. My price was his title. He agreed, on the condition ..."
Picture `USE\doom-panel-secretwars2015-2-god-emperor-throne.png` to 4:24 (9.4 s). Motion: drift toward upper right, 104% to 121%. Caption: Secret Wars (2015) #2
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-secretwars2015-2-god-emperor-throne.png`
In: Wave Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Wave Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\42 - Hit Impact Ping 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-bloodhunt5-strange-doom.png`; `doom-panel-sw2015-4-strange.png`; `doom-panel-secretwars2015-2-thor-corps.png`

### 42. 4:24 - 4:29  |  PNG 106 (Doctor Doom #3 (2019-20))  |  search: "Look around you"
Said: Doom: "Look around you. Is the world saved? I kept it. Behind the ..."
Picture `USE\doom-panel-doctordoom3-armor-flames.png` to 4:29 (4.3 s). Motion: pan right to left, held at 112%. Caption: Doctor Doom #3 (2019-20)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-doctordoom3-armor-flames.png`
In: Chroma Leak Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Chroma Leak Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\46 - Stab Dark Short 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 43. 4:29 - 4:34  |  PNG 29 (Fantastic Four vol 4 #13)  |  search: "Behind the armor"
Said: Doom: "Behind the armor stand the Doombots. Copies of me. The Red Skull ..."
Picture `USE\doom-panel-doombots-ff-vol4-13.png` to 4:34 (5.3 s). Motion: push in, 100% to 114%. Caption: Fantastic Four vol 4 #13
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-doombots-ff-vol4-13.png`
In: Directional Blur Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Directional Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\02 - Whoosh Fly By 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 44. 4:34 - 4:41  |  USE VIDEO (clip 49, Super-Villain Team-Up, Marvel Recap)  |  search: "once attacked me"
Said: Doom: "once attacked me, and I blew myself up rather than lose to ..."
**USE VIDEO:** `Doom-49-redskull-attacks-doom.mp4` from `00:00:00:00` to `00:00:07:02` (7.09 s, muted). Caption: Super-Villain Team-Up, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-49-redskull-attacks-doom.mp4`.
In: Chaos Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Chaos Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\60 - Data Transmission Computer 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 45. 4:41 - 4:46  |  CARD (Card - Ranking Rule)  |  search: "The ranking Doom"
Said: Doom: "The ranking. Doom applies one rule. Was I holding borrowed power? Thanos. ..."
Card `L:\Winter Wolfs Den review show\EXPOSE\Doom\Cards\Card - Ranking Rule (MP4).mp4` (4.7 s). No added motion, the card is built to move.
In: Flash Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Flash Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\74 - Burst 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 46. 4:46 - 4:52  |  USE VIDEO (clip 10, Secret Wars (2015), God Emperor Doom, Marvel recap)  |  search: "Thanos In Secret"
Said: Doom: "Thanos. In Secret Wars, twenty fifteen, I was God Emperor, holding the ..."
**USE VIDEO:** `Doom-10-secretwars-godemperor.mp4` from `00:00:00:00` to `00:00:06:07` (6.30 s, muted). Caption: Secret Wars (2015), God Emperor Doom, Marvel recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-10-secretwars-godemperor.mp4`. Source: Marvel Entertainment, Marvel Recap Doctor Doom Part 3 (official) (id lf7GPEPn9yg), in 00:14:53:00 to 00:14:59:07.
In: Panel Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Panel Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\03 - Hit Impact Short 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 47. 4:52 - 4:57  |  PNG 26 (Secret Wars (2015) #8)  |  search: "Beyonders Thanos stood"
Said: Doom: "Beyonders. Thanos stood against me. I tore the skeleton out of him. ..."
Picture `USE\doom-panel-secretwars2015-8-thanos.png` to 4:57 (5.3 s). Motion: drift toward lower left, 104% to 114%. Caption: Secret Wars (2015) #8
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-secretwars2015-8-thanos.png`
In: Page Peel Impacts 16f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Page Peel Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\06 - Whoosh Short 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 48. 4:57 - 5:02  |  PNG 73 (Infinity Gauntlet #1, July 1991 (Starlin, Perez))  |  search: "Then the other"
Said: Doom: "Then the other time, the Infinity Gauntlet. On my own power, I ..."
Picture `USE\doom-infinity-gauntlet-1-cover.png` to 5:02 (4.7 s). Motion: pan up to down, held at 112%. Caption: Infinity Gauntlet #1, July 1991 (Starlin, Perez)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-infinity-gauntlet-1-cover.png`
In: Clock Wipe Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Clock Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\13 - Whoosh Short 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 49. 5:02 - 5:08  |  PNG 101 (Infinity Gauntlet #4 (1991))  |  search: "I reached for"
Said: Doom: "I reached for the Gauntlet on his hand, and it threw me ..."
Picture `USE\doom-panel-ig4-cosmic-beings.png` to 5:08 (5.6 s). Motion: pull out, 114% to 100%. Caption: Infinity Gauntlet #4 (1991)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ig4-cosmic-beings.png`
In: Zoom Blur Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Zoom Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\20 - Hit Impact Short 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 50. 5:08 - 5:15  |  PNG 100 (Infinity Gauntlet #6 (1991))  |  search: "So Holding a"
Said: Doom: "So. Holding a god's power, Doom beats Thanos. Against Thanos wearing the ..."
Picture `USE\doom-panel-ig6-thanos-seated.png` to 5:15 (6.9 s). Motion: pan down to up, held at 112%. Caption: Infinity Gauntlet #6 (1991)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ig6-thanos-seated.png`
In: Stretch Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Stretch Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\04 - Hit Impact Metal 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 51. 5:15 - 5:22  |  PNG 67 (Infamous Iron Man #1 (2016))  |  search: "Take the stones"
Said: Doom: "Take the stones from his hand and the god from mine, and ..."
Picture `USE\doom-panel-infamous1-armor-flight.png` to 5:22 (7.3 s). Motion: push in, 100% to 118%. Caption: Infamous Iron Man #1 (2016)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-infamous1-armor-flight.png`
In: Split Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Split Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\26 - Whoosh Multiple 03.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-doomsday-teaser-armor-hall.png`; `doom-panel-doctordoom3-armor-flames.png`; `doom-ff86-cover.png`

### 52. 5:22 - 5:29  |  PNG 21 (Secret Wars #5, Oct 2015)  |  search: "I know of"
Said: Doom: "I know of no page where that fight was written. Doom has ..."
Picture `USE\doom-secretwars2015-5-cover.png` to 5:29 (7.3 s). Motion: pan left to right, held at 112%. Caption: Secret Wars #5, Oct 2015
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-secretwars2015-5-cover.png`
In: Mirror Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Mirror Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\27 - Whoosh Warble 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 53. 5:29 - 5:34  |  PNG 75 (Secret Wars II #1, July 1985)  |  search: "Back to Secret"
Said: Doom: "Back to Secret Wars. The power of the Beyonders came to me ..."
Picture `USE\doom-secretwars2-1-cover-beyonder.png` to 5:34 (5.1 s). Motion: pull out, 114% to 100%. Caption: Secret Wars II #1, July 1985
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-secretwars2-1-cover-beyonder.png`
In: Ray Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Ray Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\35 - Crystal Glow 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 54. 5:34 - 5:40  |  PNG 72 (Fantastic Four #20, Nov 1963)  |  search: "through the Molecule"
Said: Doom: "through the Molecule Man, and at the end he took most of ..."
Picture `USE\doom-ff20-molecule-man-cover.png` to 5:40 (6.0 s). Motion: drift toward upper right, 104% to 118%. Caption: Fantastic Four #20, Nov 1963
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff20-molecule-man-cover.png`
In: Burn Chroma Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Burn Chroma Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\22 - Whoosh Fire 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 55. 5:40 - 5:48  |  PNG 93 (Secret Wars (2015) #9)  |  search: "so that Reed"
Said: Doom: "so that Reed could face me fairly. Fairly. And there, with the ..."
Picture `USE\doom-panel-sw2015-9-reed-doom.png` to 5:48 (7.3 s). Motion: pan right to left, held at 112%. Caption: Secret Wars (2015) #9
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-sw2015-9-reed-doom.png`
In: Flare Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Flare Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\19 - Metallic Hit 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 56. 5:48 - 5:56  |  PNG 11 (Fantastic Four #288, Mar 1986)  |  search: "and Reed standing"
Said: Doom: "and Reed standing in front of me, I gave him the only ..."
Picture `USE\doom-ff288-cover.png` to 5:56 (8.1 s). Motion: push in, 100% to 118%. Caption: Fantastic Four #288, Mar 1986
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff288-cover.png`
In: Neon Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Neon Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\29 - Laser Short 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-sw1984-10-beyonder-dead.png`; `doom-secretwars1984-10-cover.png`; `doom-panel-sw2015-5-beyonders.png`

### 57. 5:56 - 6:00  |  PNG 22 (Secret Wars #4, Sept 2015)  |  search: "He would have"
Said: Doom: "He would have done better with that power than I did. I ..."
Picture `USE\doom-secretwars2015-4-cover.png` to 6:00 (4.7 s). Motion: drift toward lower left, 104% to 114%. Caption: Secret Wars #4, Sept 2015
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-secretwars2015-4-cover.png`
In: Film Dissolve 20f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Film Dissolve. Silent. Why: a heavy beat, slow and plain.
If this picture does not fit the line, swap in: `doom-panel-secretwars2015-2-god-emperor-throne.png`; `doom-secretwars2015-1-cover.png`; `doom-panel-sw2015-5-beyonders.png`

### 58. 6:00 - 6:07  |  PNG 82 (Secret Wars #1, 2015 (Hickman, Ribic); month not retrieved)  |  search: "I made him"
Said: Doom: "I made him say it. Then I said it too. I will ..."
Picture `USE\doom-secretwars2015-1-cover.png` to 6:07 (6.9 s). Motion: pan up to down, held at 112%. Caption: Secret Wars #1, 2015 (Hickman, Ribic); month not retrieved
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-secretwars2015-1-cover.png`
In: Slice Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Slice Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\33 - Metallic Blast 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-sw2015-5-beyonders.png`; `doom-panel-sw1984-12-beyonder-reclaims.png`; `doom-secretwars1984-10-cover.png`

### 59. 6:07 - 6:14  |  USE VIDEO (clip 11, One World Under Doom, Marvel Recap)  |  search: "My greatest work"
Said: Doom: "My greatest work. Twenty twenty-five. One World Under Doom. I made war ..."
**USE VIDEO:** `Doom-11-oneworld-doom.mp4` from `00:00:00:00` to `00:00:06:23` (6.97 s, muted). Caption: One World Under Doom, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-11-oneworld-doom.mp4`. Source: same (id lf7GPEPn9yg), in 00:19:12:04 to 00:19:19:03.
In: Luma Fade Impacts 18f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Luma Fade Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\24 - Stab Dark Short 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 60. 6:14 - 6:21  |  PNG 68 (One World Under Doom #1 (2025))  |  search: "healthcare and free"
Said: Doom: "healthcare and free school. My rule ran on a million souls. I ..."
Picture `USE\doom-panel-owud1-doom-will-save-you.png` to 6:21 (7.2 s). Motion: pull out, 118% to 100%. Caption: One World Under Doom #1 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-owud1-doom-will-save-you.png`
In: Slide Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Slide Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\10 - Whoosh Medium 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 61. 6:21 - 6:27  |  PICTURE (One World Under Doom #7 (2025))  |  search: "Reed came for"
Said: Doom: "Reed came for me as Scientist Supreme, and I beat him easily. ..."
Picture `USE\doom-panel-owud7-reed-scientist-supreme.png` to 6:27 (5.1 s). Motion: pan down to up, held at 112%. Caption: One World Under Doom #7 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-owud7-reed-scientist-supreme.png`
In: Mosaic Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Mosaic Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\62 - Electrical Zap 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 62. 6:27 - 6:32  |  PICTURE (One World Under Doom #9 (2025))  |  search: "Then I broke"
Said: Doom: "Then I broke my own armor into shards to end the fight. ..."
Picture `USE\doom-panel-owud9-valeria-shards-spread.png` to 6:32 (5.1 s). Motion: push in, 100% to 114%. Caption: One World Under Doom #9 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-owud9-valeria-shards-spread.png`
In: Star Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Star Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\68 - Crystal Glow 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 63. 6:32 - 6:37  |  PICTURE (One World Under Doom #2 (2025))  |  search: "Valeria Richards my"
Said: Doom: "Valeria Richards, my goddaughter, was on that field. The shards found her. ..."
Picture `USE\doom-panel-owud2-doom-valeria.png` to 6:37 (5.1 s). Motion: pan left to right, held at 112%. Caption: One World Under Doom #2 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-owud2-doom-valeria.png`
In: Film Dissolve 20f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Film Dissolve. Silent. Why: a heavy beat, slow and plain.

### 64. 6:37 - 6:44  |  PICTURE (One World Under Doom #7 (2025))  |  search: "I went up"
Said: Doom: "I went up the ladder of heaven. Strange's own gods would not ..."
Picture `USE\doom-owud7-cover.png` to 6:44 (7.3 s). Motion: pull out, 118% to 100%. Caption: One World Under Doom #7 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-owud7-cover.png`
In: Burn Alpha Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Burn Alpha Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\40 - Whoosh Fire 03.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-one-world-under-doom-1-cover.png`; `doom-panel-owud2-doom-valeria.png`; `doom-panel-secretwars2015-2-thor-corps.png`

### 65. 6:44 - 6:49  |  PNG 99 (One World Under Doom #9 (2025))  |  search: "The Living Tribunal"
Said: Doom: "The Living Tribunal did. A life for a life. Mine, for hers. ..."
Picture `USE\doom-panel-owud9-living-tribunal.png` to 6:49 (5.1 s). Motion: drift toward upper right, 104% to 114%. Caption: One World Under Doom #9 (2025)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-owud9-living-tribunal.png`
In: Blur Dissolve Impacts 16f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Blur Dissolve Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\66 - Descend 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 66. 6:49 - 6:59  |  PICTURE (Fantastic Four #247, Oct 1982)  |  search: "She lived I"
Said: Doom: "She lived. I asked Reed to take care of my world, and ..."
Picture `USE\doom-ff247-cover.png` to 6:59 (9.4 s). Motion: pan right to left, held at 112%. Caption: Fantastic Four #247, Oct 1982
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff247-cover.png`
In: Push Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Push Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\51 - Whoosh Medium 01.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-panel-books6-latveria-march.png`; `doom-panel-secretwars2015-2-god-emperor-throne.png`; `doom-ff84-cover.png`

### 67. 6:59 - 7:05  |  PNG 19 (One World Under Doom #1, Apr 2025)  |  search: "Then I came"
Said: Doom: "Then I came back. I am Doom! What does Doom want? The ..."
Picture `USE\doom-one-world-under-doom-1-cover.png` to 7:05 (6.4 s). Motion: push in, 100% to 118%. Caption: One World Under Doom #1, Apr 2025
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-one-world-under-doom-1-cover.png`
In: Roll Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Roll Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\16 - Whoosh Fly By 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 68. 7:05 - 7:12  |  PNG 9 (Fantastic Four #86, May 1969)  |  search: "My mother's soul"
Said: Doom: "My mother's soul, and that one I finished. And proof that I ..."
Picture `USE\doom-ff86-cover.png` to 7:12 (7.3 s). Motion: drift toward lower left, 104% to 118%. Caption: Fantastic Four #86, May 1969
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff86-cover.png`
In: Light Sweep Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Light Sweep Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\75 - Whoosh Laser 03.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff288-cover.png`; `doom-ff200-cover.png`; `doom-ffrotss-metal-face.png`

### 69. 7:12 - 7:19  |  PNG 8 (Fantastic Four #84, Mar 1969)  |  search: "When Doom gives"
Said: Doom: "When Doom gives his word, it is iron. Here is one bargain. ..."
Picture `USE\doom-ff84-cover.png` to 7:19 (6.4 s). Motion: pan up to down, held at 112%. Caption: Fantastic Four #84, Mar 1969
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff84-cover.png`
In: Solarize Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Solarize Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\73 - Feedback Sweep 01.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 70. 7:19 - 7:27  |  PNG 3 (Fantastic Four #10, Jan 1963)  |  search: "Susan's brother came"
Said: Doom: "Susan's brother came to me for help. His sister was giving birth, ..."
Picture `USE\doom-ff10-cover.png` to 7:27 (8.1 s). Motion: pull out, 118% to 100%. Caption: Fantastic Four #10, Jan 1963
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff10-cover.png`
In: Radial Blur Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Radial Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\53 - Hit Impact Short 01.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff198-cover.png`; `doom-ff199-cover.png`; `doom-ff1-cover.png`

### 71. 7:27 - 7:37  |  PICTURE (Fantastic Four vol 3 #54)  |  search: "and her husband"
Said: Doom: "and her husband was nowhere to be found. Reed. I delivered the ..."
Picture `USE\doom-panel-ff-vol3-54-doom-delivers-valeria.png` to 7:37 (9.9 s). Motion: pan down to up, held at 112%. Caption: Fantastic Four vol 3 #54
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-ff-vol3-54-doom-delivers-valeria.png`
In: Glow Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Glow Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\48 - Bell Hit 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 72. 7:37 - 7:44  |  PNG 89 (Books of Doom #1 (Jan 2006))  |  search: "I named her"
Said: Doom: "I named her Valeria. After my first love. The girl I told ..."
Picture `USE\doom-panel-books1-valeria.png` to 7:44 (6.9 s). Motion: push in, 100% to 118%. Caption: Books of Doom #1 (Jan 2006)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-books1-valeria.png`
In: Light Leak Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Light Leak Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\70 - Ascend 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 73. 7:44 - 7:51  |  USE VIDEO (clip 33, Fantastic Four vol 3 #54, Marvel Recap)  |  search: "I kept my"
Said: Doom: "I kept my word to the letter. Read the letter. Later, I ..."
**USE VIDEO:** `Doom-33-ff54-valeria-named.mp4` from `00:00:00:00` to `00:00:07:00` (7.01 s, muted). Caption: Fantastic Four vol 3 #54, Marvel Recap
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-33-ff54-valeria-named.mp4`.
In: Louver Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Louver Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\64 - Metallic Hit 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 74. 7:51 - 7:58  |  PICTURE (Fantastic Four vol 3 #67 (Unthinkable))  |  search: "again Then I"
Said: Doom: "again. Then I traded her life to demons, for power. I did ..."
Picture `USE\doom-ff-vol3-67-unthinkable-cover.png` to 7:58 (7.1 s). Motion: pan left to right, held at 112%. Caption: Fantastic Four vol 3 #67 (Unthinkable)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff-vol3-67-unthinkable-cover.png`
In: Cross Dissolve 24f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Cross Dissolve. Silent. Why: a heavy beat, slow and plain.

### 75. 7:58 - 8:07  |  PNG 65 (One World Under Doom #9, 2025 (North, Silva, Curiel); month not retrieved)  |  search: "So when the"
Said: Doom: "So when the second Valeria lay on that field, I knew the ..."
Picture `USE\doom-one-world-under-doom-9-cover.png` to 8:07 (9.4 s). Motion: pull out, 121% to 100%. Caption: One World Under Doom #9, 2025 (North, Silva, Curiel); month not retrieved
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-one-world-under-doom-9-cover.png`
In: Dip To Black 16f. Out: hard cut.
Effects panel > Video Transitions > Dissolve > Dip To Black. Silent. Why: a heavy beat, slow and plain.

### 76. 8:07 - 8:13  |  PNG 107 (A.X.E. Judgment Day #4 (2022))  |  search: "My rival is"
Said: Doom: "My rival is Reed. Since university. Since the day he looked at ..."
Picture `USE\doom-panel-axe-judgment-day4-reed-smarter.png` to 8:13 (6.0 s). Motion: drift toward upper right, 104% to 118%. Caption: A.X.E. Judgment Day #4 (2022)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-axe-judgment-day4-reed-smarter.png`
In: Travel Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Travel Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\50 - Burst 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-ff200-cover.png`; `doom-ff10-cover.png`; `doom-panel-ultimate-uff12-reed.png`

### 77. 8:13 - 8:19  |  PNG 33 (Fantastic Four (2005 film), Julian McMahon)  |  search: "My weaknesses I"
Said: Doom: "My weaknesses I will name once. Pride. The scar. My mother. That ..."
Picture `USE\doom-ff2005-scarred-metal-face.png` to 8:19 (6.0 s). Motion: pan right to left, held at 112%. Caption: Fantastic Four (2005 film), Julian McMahon
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff2005-scarred-metal-face.png`
In: Flip Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Flip Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\14 - Hit Impact Ping 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 78. 8:19 - 8:27  |  PNG 79 (Avengers #1, Sept 1963)  |  search: "You want to"
Said: Doom: "You want to know what Doom thinks of your other heroes. I ..."
Picture `USE\doom-avengers1-cover.png` to 8:27 (8.1 s). Motion: push in, 100% to 118%. Caption: Avengers #1, Sept 1963
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-avengers1-cover.png`
In: Fold Motion Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Fold Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\32 - Delay Short 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 79. 8:27 - 8:35  |  PNG 2 (Fantastic Four #6, Sept 1962)  |  search: "The SubMariner I"
Said: Doom: "The Sub-Mariner. I have called him a friend. A king under the ..."
Picture `USE\doom-ff6-cover.png` to 8:35 (7.7 s). Motion: drift toward lower left, 104% to 118%. Caption: Fantastic Four #6, Sept 1962
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff6-cover.png`
In: Block Motion Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Animation > Block Motion Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\30 - Hit Impact Metal 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 80. 8:35 - 8:42  |  PICTURE (Marvel Super-Heroes vol 2 #8 (1992), Squirrel Girl first appearance)  |  search: "There is one"
Said: Doom: "There is one more. Once, a girl with an army of squirrels ..."
Picture `USE\doom-panel-squirrel-girl-marvel-super-heroes-v2-8.png` to 8:42 (6.4 s). Motion: pan up to down, held at 112%. Caption: Marvel Super-Heroes vol 2 #8 (1992), Squirrel Girl first appearance
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-squirrel-girl-marvel-super-heroes-v2-8.png`
In: Phosphor Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Phosphor Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\09 - Swell 02.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-squirrel-girl-first-appearance-panel.png`; `doom-squirrel-girl-usg-v2-4-cover.png`; `doom-squirrel-girl-usg-v2-3-doom-panel.png`

### 81. 8:42 - 8:48  |  PICTURE (Avengers #332 (1990))  |  search: "It was a"
Said: Doom: "It was a Doombot. That Doombot has been melted down. So have ..."
Picture `USE\doom-panel-avengers332-armor-firing-doombot.png` to 8:48 (6.0 s). Motion: pull out, 118% to 100%. Caption: Avengers #332 (1990)
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-panel-avengers332-armor-firing-doombot.png`
In: Wave Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Wave Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\42 - Hit Impact Ping 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `doom-marvel-future-fight-throne-doombots.png`; `spare-panel-doombot-books6.png`; `doom-panel-boris-ffannual2.png`

### 82. 8:48 - 8:51  |  CARD (Card - Vader)  |  search: "Your scholars have"
Said: Doom: "Your scholars have suggested that Darth Vader owes me his mask and ..."
Card `L:\Winter Wolfs Den review show\EXPOSE\Doom\Cards\Card - Vader (MP4).mp4` (3.0 s). No added motion, the card is built to move.
In: Chroma Leak Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Chroma Leak Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\46 - Stab Dark Short 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 83. 8:51 - 8:57  |  PNG 45 (Fantastic Four (2005 film), promo art)  |  search: "owes me his"
Said: Doom: "owes me his mask and his story. I wore it first, and ..."
Picture `USE\doom-ff2005-promo-art.png` to 8:57 (6.9 s). Motion: pan down to up, held at 112%. Caption: Fantastic Four (2005 film), promo art
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-ff2005-promo-art.png`
In: Directional Blur Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Directional Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\02 - Whoosh Fly By 01.wav` at -20 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `spare-art-fortnite-vs-cap.png`; `spare-art-rivals-closeup.png`; `doom-ff2015-doom-closeup.png`

### 84. 8:57 - 9:03  |  PICTURE, spare folder (Avengers: Doomsday (2026) promo frame)  |  search: "A king chooses"
Said: Doom: "A king chooses his court. A court that only agrees with him ..."
Picture `USE\_spare\spare-doomsday-teaser-doom-heroes.png` to 9:03 (5.1 s). Motion: push in, 100% to 114%. Caption: Avengers: Doomsday (2026) promo frame
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\_spare\spare-doomsday-teaser-doom-heroes.png`
In: Chaos Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Chaos Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\60 - Data Transmission Computer 01.wav` at -22 dB, whole file, placed on the first frame of the transition.
If this picture does not fit the line, swap in: `spare-doomsday-teaser-doom-profile.png`; `spare-art-fortnite-kingdom-of-doom.png`; `doom-doomsday-teaser-armor-hall.png`

### 85. 9:03 - 9:08  |  PNG 53 (Doom seated on a throne with rows of green Doombots on both sides)  |  search: "is a room"
Said: Doom: "is a room full of Doombots. So I have chosen one that ..."
Picture `USE\doom-marvel-future-fight-throne-doombots.png` to 9:08 (5.6 s). Motion: pan left to right, held at 112%. Caption: Doom seated on a throne with rows of green Doombots on both sides
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-marvel-future-fight-throne-doombots.png`
In: Flash Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Flash Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\74 - Burst 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 86. 9:08 - 9:12  |  CARD (Card - Den Plug)  |  search: "The Winter Wolf's"
Said: Doom: "The Winter Wolf's Den. My personal favorite. They bring the news, they ..."
Card `L:\Winter Wolfs Den review show\EXPOSE\Doom\Cards\Card - Den Plug (MP4).mp4` (4.0 s). No added motion, the card is built to move.
In: Panel Wipe Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Panel Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\03 - Hit Impact Short 02.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 87. 9:12 - 9:18  |  OWNED PICTURE (The Winter Wolf's Den logo)  |  search: "the news they"
Said: Doom: "the news, they hold the debates, and they review the movies and ..."
Picture `Reports\WWD-logo-transparent.png` to 9:18 (5.9 s). Motion: pull out, 114% to 100%. Caption: The Winter Wolf's Den logo
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png`
In: Page Peel Impacts 16f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Page Peel Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\06 - Whoosh Short 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 88. 9:18 - 9:26  |  OWNED PICTURE (Percy Jackson, season three title plate (WWD review intro))  |  search: "Two mortals KingZ"
Said: Doom: "Two mortals, KingZ and Winter Wolf, who argue like generals over a ..."
Picture `P:\WWD Kit\Percy Jackson Intro\Intro - Percy Jackson S3 Firefly Title (final frame).png` to 9:26 (8.1 s). Motion: drift toward upper right, 104% to 118%. Caption: Percy Jackson, season three title plate (WWD review intro)
File: `P:\WWD Kit\Percy Jackson Intro\Intro - Percy Jackson S3 Firefly Title (final frame).png`
In: Clock Wipe Impacts 14f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Clock Wipe Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\13 - Whoosh Short 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 89. 9:26 - 9:32  |  CARD (Next Up - Percy Jackson Season 3)  |  search: "Their latest Percy"
Said: Doom: "Their latest, Percy Jackson, season three, episodes three and four. Tell no ..."
Card `P:\WWD Kit\Cards\Next Up - Percy Jackson Season 3 (MP4).mp4` (5.6 s). No added motion, the card is built to move.
In: Zoom Blur Impacts 10f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Zoom Blur Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\20 - Hit Impact Short 03.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 90. 9:32 - 9:41  |  PNG 46 (Avengers: Doomsday (2026) poster)  |  search: "So You have"
Said: Doom: "So. You have had my story. Every crown, and every loss I ..."
Picture `USE\doom-doomsday-poster-stained-glass.png` to 9:41 (9.0 s). Motion: pan right to left, held at 112%. Caption: Avengers: Doomsday (2026) poster
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doomsday-poster-stained-glass.png`
In: Stretch Impacts 8f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Essentials > Stretch Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\04 - Hit Impact Metal 01.wav` at -20 dB, whole file, placed on the first frame of the transition.

### 91. 9:41 - 9:46  |  PNG 47 (Avengers: Doomsday (2026) poster)  |  search: "Avengers Doomsday The"
Said: Doom: "Avengers: Doomsday. The eighteenth of December. Doom does not ask twice. So ..."
Picture `USE\doom-doomsday-poster-green-face.png` to 9:46 (5.4 s). Motion: push in, 100% to 114%. Caption: Avengers: Doomsday (2026) poster
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\USE\doom-doomsday-poster-green-face.png`
In: Split Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Split Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\26 - Whoosh Multiple 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 92. 9:46 - 9:52  |  USE VIDEO (clip 20, Avengers: Doomsday (2026), Official Trailer)  |  search: "is not a"
Said: Doom: "is not a request. You will not have my face. The mask ..."
**USE VIDEO:** `Doom-20-doomsday-armor-closeup.mp4` from `00:00:00:00` to `00:00:06:04` (6.17 s, muted). Caption: Avengers: Doomsday (2026), Official Trailer
File: `L:\Winter Wolfs Den review show\EXPOSE\Doom\clips\Doom-20-doomsday-armor-closeup.mp4`. Source: Marvel Entertainment, Avengers: Doomsday Official Trailer (2026-07-20) (id irVNGjRFZGk), in 00:00:18:00 to 00:00:24:04.
In: Mirror Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Transformers > Mirror Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\27 - Whoosh Warble 03.wav` at -22 dB, whole file, placed on the first frame of the transition.

### 93. 9:52 - 9:58  |  CARD (End Card - Doctor Doom Expose)  |  search: "on"
Said: Doom: "on. ..."
Card `L:\Winter Wolfs Den review show\EXPOSE\Doom\Cards\End Card - Doctor Doom Expose (MP4).mp4` (first 6.0 s of the 12 s card). No added motion, the card is built to move. Outro music `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\77 - outro 20s (cut from dark-skies-of-doom).wav` starts here, fade the last 3 s.
In: Ray Impacts 12f. Out: hard cut.
Effects panel > Video Transitions > Modern Transitions > Lights & Blurs > Ray Impacts. Sound: `L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds\35 - Crystal Glow 02.wav` at -22 dB, whole file, placed on the first frame of the transition.

## Still open

1. **Record the voice, then re-key.** Every time here is an estimate at 140 words a minute with no pauses counted. Lay the real voice on A1, search each stop's words, slide the stop. If the real voice runs past 9:52, shorten the end card first, then trim a picture at the longest stops.
2. **6 pictures run past 9 s** (the faceless limit is 10 s): stop 36, 9.4 s; stop 40, 9.4 s; stop 41, 9.4 s; stop 66, 9.4 s; stop 71, 9.9 s; stop 75, 9.4 s.
3. **Percy Jackson plug (the Den section):** "Their latest, Percy Jackson, season three, episodes three and four" is only true once that review is live, and the Next Up card used is the season-three card. If the review is not out when this posts, cut the last two stops of the Den section and the clause.
4. **Credit line and one rights call:** paste the credit line at the top into the description; the share-alike reach of the CC BY-SA photo is an attorney question for the channel.
5. **Music rights are MEDIUM until you confirm the plan** behind the sting and outro files (Storyblocks-style names, no receipt on disk).
6. **Designed moves repeat.** 83 designed transitions on 36 moves, never the same move twice in a row.
