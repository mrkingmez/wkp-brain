# Ian photo tear, W1a couple version: one half falls (2026-12-03)

One shot, not a transition. The whole photo of the young couple at the bonfire (W1a-together, couple only) sits as a printed photo with a white border on a dark surface, slow push in, then it rips from the top down. The halves pull apart, the RIGHT half (the woman's side) falls out of the bottom of the screen, the LEFT half (the man's side, the fire and the truck) hangs on its own for 1.5 s, then the clip simply ENDS. No fade, no cut to black, no transition is built in: you do that in the full video.

## Files (all 5.375 s, 24 fps, H.264 MP4, in this folder and in `P:\WWD Kit\Transitions\Rip Down The Middle\`)
- W1a-Tear-RightFalls-16x9-with-sound.mp4   1920x1080, sound baked in
- W1a-Tear-RightFalls-16x9-silent.mp4       1920x1080, no audio
- W1a-Tear-RightFalls-9x16-with-sound.mp4   1080x1920, sound baked in
- W1a-Tear-RightFalls-9x16-silent.mp4       1080x1920, no audio
- W1a-Tear-RightFalls-sound-mix.wav         just the sound, 5.375 s, 48 kHz stereo, peak about -4 dBFS

Timeline: 0.0 to 1.2 s whole photo, slow push in. 1.2 s the crack starts at the top (tiny shake). About 2.15 s it reaches the bottom. About 2.85 s the right half lets go and drops with a slight tilt, accelerating. 3.83 s (16:9) or 3.79 s (9:16) it is completely off the bottom. The left half hangs from there to the end (about 1.5 s). The clip ends at 5.375 s.
Where the tear lands: it starts at the top 43 px (source pixels) right of true center so it clears the man's face, runs straight down, slides left between his chin and her head, then runs down through the man's jacket just left of her hair. Both faces are whole. The man and the fire are in the left half, the woman is in the right half with his arm around her.
Left-falls version: not built (Zac: either half is fine, one render). Ask and it is one command.

## Drop it into Premiere (every click)
1. Open your Ian trailer project. Top menu: File > Import. Go to `P:\WWD Kit\Transitions\Rip Down The Middle\`, click `W1a-Tear-RightFalls-16x9-with-sound.mp4`, click Open. It appears in the Project panel.
2. Click the Timeline panel, then drag the playhead (the blue line) to where the shot goes.
3. Drag the clip from the Project panel onto track V1 so its left end snaps to the playhead. If Premiere says "Clip Mismatch Warning", click Keep Existing Settings.
4. The clip carries its sound on A1. For your own sound import the silent file instead, then drag `W1a-Tear-RightFalls-sound-mix.wav` onto A2 with its left end on the clip's left end.
5. The clip ends on the hanging half. Put your transition on the right end of the clip yourself: Window menu > Effects, type the transition name in the search box, drag it onto the cut line at the right end of the clip.
6. Vertical trailer: use the 9x16 file in a vertical sequence (File > New > Sequence, Settings tab, Frame Size 1080 horizontal, 1920 vertical).
7. Play with the Spacebar. If it stutters, press Enter once to render.

## Sound (owned, all under `P:\Sounds\Sound FX\Adobe\`, nobody has heard the mix)
- Tear: same two tear files as the first version (see below), start at 1.12 s and 1.20 s.
- Fall: `Foley\Foley Paper Unfold Fast 01.wav` (0.62 s, the whoosh, lowered 9 dB, starts 2.95 s), `Foley\Foley Paper Rustle Short 01.wav` (0.96 s, the flutter, lowered 15 dB, starts 3.25 s).
Spares: `Foley\Foley Paper Unroll Fast 01.wav`, `Foley Paper Shake Short 01.wav`.

## Rebuild or change it
Script: `D:\WKP\Post-Production\projects\ian-trailer\rip\rip_photo_fall.py` (free: Python, numpy, OpenCV, ffmpeg, about 1.5 minutes per size). Options: `--falls R` or `L`, `--seed` (tear shape), `--top-x` and `--low-x` (where the tear runs, in source photo pixels), `--fall-start`, `--fall-time`, `--total`. Photo source: `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Pictures\W1a-together.png`.

---

# Earlier version: father and boy photo, both halves hang (v1, 2026-12-03)

One shot, not a transition. The old photo (the father holding Brandon as a little boy in front of the Mustang, past memory only)
sits whole on a dark surface, then rips right down the middle. The crack starts at the top center and runs to the bottom, the two halves
pull slightly apart and hang there. Nothing is revealed behind it. You cut or fade to black yourself.

## Files (all 5.0 s, 24 fps, H.264 MP4)
- Ian-Photo-Tear-5s-16x9-v1-with-sound.mp4   1920x1080, tear sound baked in
- Ian-Photo-Tear-5s-16x9-v1-silent.mp4       1920x1080, no audio (use your own sound)
- Ian-Photo-Tear-5s-9x16-v1-with-sound.mp4   1080x1920
- Ian-Photo-Tear-5s-9x16-v1-silent.mp4       1080x1920
- Ian-Photo-Tear-sound-mix-v1.wav            just the sound, 5.0 s, 48 kHz stereo, peak about -4 dBFS

Timeline inside the clip: 0.0 to 1.2 s whole photo (very slow push in). 1.2 s crack starts at the top, tiny shake. About 2.1 s the crack
reaches the bottom. About 2.9 s the halves have finished opening. 2.9 to 5.0 s the halves hang with a slow sway.

## Drop it into Premiere (every click)
1. Open your Ian trailer project. Top menu: File > Import. Go to `P:\WWD Kit\Transitions\Rip Down The Middle\`, click `Ian-Photo-Tear-5s-16x9-v1-with-sound.mp4`, click Open. It appears in the Project panel.
2. Find the spot in your timeline where the photo shot goes. Click the Timeline panel, then drag the playhead (the blue line) there.
3. In the Project panel, drag the clip down onto track V1 (or the track you use) so its left end snaps to the playhead. If Premiere asks "Clip Mismatch Warning", click Keep Existing Settings.
4. Sound: the clip carries its own tear sound on A1. If you want your own sound, import the silent file instead, then drag `Ian-Photo-Tear-sound-mix-v1.wav` onto A2 with its left end on the clip's left end.
5. To end it, you choose. Fade to black: Window menu > Effects (if the Effects panel is not open). Type "Dip to Black" in the search box at the top of the Effects panel. Drag Dip to Black onto the RIGHT end of the clip (the cut line at the end). Double click the transition in the timeline and set Duration to 00:00:12 (half a second) or longer if you want it slow.
6. Hard cut to black instead: put the playhead where you want the picture to stop (the halves are hanging from 2.9 s on, so 3.5 s into the clip is a good place), press C for the Razor tool, click the clip at the playhead, press V to go back to the arrow, click the right piece, press Delete. Black follows.
7. 9:16 trailer: use the 9x16 file the same way, in a vertical sequence (File > New > Sequence, Settings tab, Frame Size 1080 horizontal, 1920 vertical).
8. Play it back with the Spacebar. If it stutters, press the Enter key (Return on a Mac) once to render the clip.

## Sound (owned, Adobe library, all under `P:\Sounds\Sound FX\Adobe\`)
- `Emergency Effects\Emergency Package Cardboard Package Tearing Open 01.wav` (1.13 s, the long ragged tear, lowered 10 dB, starts at 1.12 s in the clip)
- `Foley\Foley Cloth Ripping Short 07.wav` (0.28 s, the first snap, lowered 7 dB, starts at 1.20 s)
- Spares if you want a different feel: `Foley\Foley Cloth Rip Slow With Loud End 05.wav` (1.83 s, loud snap at its end, good if you want the hit when the crack reaches the bottom), `Foley\Foley Cloth Ripping Long 06.wav` (2.48 s).
Nobody has heard the mix (analysis only: it peaks at -4.2 dBFS, quiet bed under it). Set the level by ear against your music.

## Rebuild or change it
Script: `D:\WKP\Post-Production\projects\ian-trailer\rip\rip_photo.py` (free: Python, numpy, OpenCV, ffmpeg).
Photo source: `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Raw Footage\picture old.png`. If you age that picture in Photoshop, save it under a new name and tell me, I rerun the script (about 1 minute per size). Options: --seed (different tear shape), --lead (seconds of whole photo before the rip), --total.
Old wide-shot W1 rip files in the same project folder (`rip.py`, `rip_center.py`, `rip_paper_v3.py`) are the earlier transition versions and are untouched.
