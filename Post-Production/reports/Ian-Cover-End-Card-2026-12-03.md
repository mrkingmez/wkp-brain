# Ian "The Wrench Turner" trailer v1: cover end card, two options (2026-12-03)

Made by motion-graphics for Zac. Nothing posted, nothing spent, v1 file not touched.

## What you get

The book cover is on screen from 00:00:40:01 to 00:00:43:15 (about 3.6 s). Then Ian's author card (to about 00:00:46:00), then his book banner to the end (49.875 s). Both options cover those three stretches.

PLATE DESIGN (one plate style in every place): an original generic Texas-style license plate. Off-white face with an embossed border, a blue banner across the top reading TEXAS with a red stripe under it and one small lone star, big embossed blue block letters AVAILABLE NOW (stacked, AVAILABLE over NOW, on the small plates), a bottom strip reading ON AMAZON in the spot where a plate carries its motto, four bolt holes, scuffs, scratches and grime for the garage. No real sticker, registration number or county mark. No plain steel plates are left in either option.

OPTION A: PLATE SLAM
- Cover drops in with a heavy thud, screen shake, sparks off both edges, light sweep across the cover.
- The Texas plate (AVAILABLE NOW, ON AMAZON in its bottom strip) slams in on the left with the same thud and sparks. The old right-hand ON AMAZON steel plate is gone: I merged it into the plate's bottom strip, so the words read once, not twice.
- The plate slides out before the cut to the author card, so the author card stays clean.
- When the banner arrives (00:00:46:00) the same plate design, wide version, slams in along the bottom third and stays to the end, reading AVAILABLE NOW with ON AMAZON in its strip. It covers the lower part of Ian's book row for the last 3.9 s (the bottom of the book covers, not the QR code or the web address). Unavoidable: a plate big enough to read on a phone does not fit in the 134 px of empty black under the banner.

OPTION B: HANGING PLATE AND BUTTON CLICK
- Cover settles in softly with a light sweep.
- The Texas plate drops in on a rope and two strings to its top bolt holes and swings, then hangs.
- A button "Get it on Amazon" pops in on the right and pulses. A cursor glides in and clicks it (ripple, spark).
- When the banner arrives, the same wide plate slams in along the bottom left and stays to the end, with the pulsing button beside it.

Both: warm amber light (#E8A33D on the button and sweep), film grain, font Barlow Condensed (SIL Open Font License, free for video, license file kept at `D:\WKP\scratch\ian-cover\fonts\OFL.txt`). The cover is Ian's own file, used as supplied (`...\Client info to create this book Trailer\book cover.jpg`, 1365x2048), not altered. No Amazon logo, no smile mark, no price, no rating, no review quotes. "Amazon" is plain type.

Motion-graphics pick: A for the trailer's tone (garage, hard hits). B is friendlier and clearer as a "tap to buy" cue. Zac decides.

## Files

Folder: `D:\WKP\Post-Production\projects\ian-trailer\v1-fixes\renders\` and a copy in `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Final\Add-ons\`

16:9, 1920x1080, 24 fps, 9.833 s (236 frames), ProRes 4444 with alpha, no sound:
- `Ian-Cover-EndCard-A-16x9-v1.mov`
- `Ian-Cover-EndCard-B-16x9-v1.mov`
Sound only (48 kHz stereo WAV, same length, starts at frame 0 of the .mov):
- `Ian-Cover-EndCard-A-16x9-hits-v1.wav`
- `Ian-Cover-EndCard-B-16x9-hits-v1.wav`
Check copies (H.264, last 9.8 s of v1 with the card laid on top and the hits mixed in; for watching only, do not edit with them):
- `PREVIEW-over-trailer-A-16x9-v1.mp4`
- `PREVIEW-over-trailer-B-16x9-v1.mp4`

9:16, 1080x1920, 24 fps, 6.0 s (144 frames), ProRes 4444 (full opaque frame, black background), plus WAV and a with-sound preview. File names are the same as the first build and were overwritten in place:
- `Ian-Cover-EndCard-A-9x16-v1.mov`, `...-A-9x16-hits-v1.wav`, `PREVIEW-A-9x16-with-sound-v1.mp4`
- `Ian-Cover-EndCard-B-9x16-v1.mov`, `...-B-9x16-hits-v1.wav`, `PREVIEW-B-9x16-with-sound-v1.mp4`
The 9:16 trailer does not exist yet, so the vertical card is a standalone 6 s end piece (cover, plate, and in B the button). No "TAP THE LINK" and no arrow (removed on Zac's order). Trim the end if the vertical cut is shorter. Everything sits above the bottom 20 percent of the frame, clear of platform buttons (rule of thumb, not checked against current platform specs).

Source code (to re-render or change words): `...\v1-fixes\build\cover_endcard.py` and `mix_sound.py`. Tools: Python, Pillow, numpy, ffmpeg. Free.

## Sounds (owned, all under `P:\Sounds\Sound FX\Adobe\`)
- Cover thud: `Impacts\Impact Metal Bang 16.wav` (A)
- Plate slam, first plate and bottom plate: `Impacts\Impact Hammer Hit Sheet Metal Single 01.wav` (A), and the bottom plate in B (quieter)
- Light sweep: `Production Elements\Production Element Title Transition Feedback Sweep 01.wav` (A and B)
- Plate drop (quiet): `Impacts\Impact Metal Bang 17.wav` (B)
- Button pop and click: `Industry\Industry Belt Tool Belt Latch Snapping Quick 02.wav` and `Foley\Foley Wood Click 01.wav` (B)
Each hit is lined up by its first loud sample, so the hit lands on the frame of the impact. Nobody has heard the mixes. Adobe SFX license: Zac's note says free to use (TASKS 2026-11-17); the license PDF sits in the Adobe folders.

## Put it in Premiere (every click)
Same steps for either option. Do this on a COPY of your trailer project. Do not save over the v1 project.
1. Open Premiere. File > Open Project, pick the copy of the trailer project, click Open.
2. File > Import. Go to `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Final\Add-ons\`. Click `Ian-Cover-EndCard-A-16x9-v1.mov`, hold Ctrl and click `Ian-Cover-EndCard-A-16x9-hits-v1.wav`, click Open. (For option B pick the two B files.)
3. In the Timeline panel, find the cover frame. Click the ruler, then type `00:00:40:01` and press Enter. The blue playhead jumps there. This is the frame where the cover first appears.
4. In the Project panel, drag the .mov onto track V2 (the row above your trailer video). Let go with its left edge on the blue playhead line. It snaps when close. If Premiere asks about a clip mismatch, click Keep Existing Settings.
5. Drag the .wav onto track A2 (the row under your trailer audio) with its left edge on the same playhead line. If A2 has your music, use the next empty audio track, A3.
6. Check the clip ends at the end of the trailer. The card is 9.833 s and the trailer is 49.875 s long, so it ends within one frame of the end. If it runs past, click the Razor tool (C key), click the clip at the end of the trailer, press V, click the extra piece, press Delete.
7. Press the Spacebar to play from 00:00:40:01. Press Enter once first if it stutters. You should see the cover drop, the Texas plate (A slams, B hangs and swings), the button in B, and the wide plate along the bottom at the banner.
8. Sound too loud or quiet: click the .wav on A2, open the Effect Controls panel (Window > Effect Controls), open Volume > Level, and type a number. Try -3 or -6. Your music may need a short dip: that is your call.
9. Export as usual: File > Export > Media. Save under a NEW name, for example `Ian's Trailer Wrench Turner v2.mp4`. Never overwrite v1.

Leave V1 as it is. The card has a black background in the cover stretch, so it covers the old cover with a matching one.

If the cover cut is moved: the card is built for the cover on screen 3.6 s, the author card to 46.0 s and the banner from 46.0 s to the end (cuts measured from v1 with scene detection: 40.04 s, 43.63 s, 45.96 s). If the cuts move, the bottom line (A) and the bottom line (B) must move with them: slide the .mov so its frame 142 lands on the frame where the banner starts, or ask motion-graphics to re-render.

## On-screen words (flag: NEEDS WRITING ROOM)
- A: TEXAS (plate banner) / AVAILABLE NOW / ON AMAZON (bottom strip of the plate, twice: first plate and end plate)
- B: TEXAS / AVAILABLE NOW / ON AMAZON / Get it on Amazon
Zac's wording plus the plate's own TEXAS banner. I could not reach script-room from this run, so these words have not been through the writing room or `slop_check`. No em dashes.
Book title and author on the cover image read THE WRENCH TURNER and IAN GRIFFIN, same as the memory note from the Amazon page (read in Chrome 2026-11-25: The Wrench Turner by Ian Griffin, ASIN B0HJSGYL84). I tried a live fetch of the Amazon page today and got HTTP 503 and have no Chrome tool in this run, so the live-page spelling check is NOT done today. The graphic prints no title text of its own, so there is nothing new to misspell.
"TAP THE LINK" only works if the post really has a link. Ian's call where he posts.

## What I viewed
Frames from the real renders, laid over the real trailer (16:9): A and B at 0.4, 1.0, 2.0, 3.3, 4.5, 5.5, 6.5 and 8.0 s; 9:16 A and B at 1.0, 2.5 and 5.0 s. Two phone-size sheets at 360 px wide (16:9 A at 1.0 and 8.0 s, B at 2.0 and 8.0 s; all six 9:16 frames). At 360 px, AVAILABLE NOW, TEXAS and the button read clearly. The small ON AMAZON strip text reads, but it is the smallest text in the piece: about 7 px cap height on the 16:9 first plate and hanging plate, about 10 px on the wide end plate, about 18 px on the 9:16 plate in A. The hanging plate in B 9:16 is smaller (strip about 5 px at 360), readable only because it is high contrast. Frames checked for no leftover "TAP THE LINK" or arrow in either 9:16 file: none.
Fixed in this pass: stacked NOW first touched the red line, so letter heights were reduced. Not done: no motion check at real speed (stills only); no sound heard; not opened in Premiere or After Effects; 9:16 not tried over a real vertical trailer.

## Known notes
- Ian's banner and author card carry their own QR code, handles and email. I left them alone.
- The cover is shown full frame height in the trailer at 720 px wide. The card keeps that exact size and place so the swap does not jump.
- Option A: the first plate leaves before the cut. Option B: the hanging plate and the button leave at the cut because the video behind changes. Both come back as the wide plate along the bottom at the banner.
