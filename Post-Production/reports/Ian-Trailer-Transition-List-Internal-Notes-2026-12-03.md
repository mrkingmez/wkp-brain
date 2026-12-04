# Ian transition list: internal notes (2026-12-03, head-editor)

## Method
- Decompressed `Premerir\ians trailer.prproj` (saved 22:34) with Python gzip to `D:\WKP\scratch\ian-prproj\ians.xml`. One main sequence with a V track of 15 clips and 5 transition items (VideoTransitionTrackItem). Ticks 254016000000 per second, converted to 24 fps timecode.
- Transitions found: Light Leak (AE.AE_Impact_Light_Leaks) 02:07-03:00 and 36:17-37:23, Morph Cut (AE.ADBE MorphCut) 09:09-10:11, Lens Blur (AE.AE_Impact_Lens_Blur) 23:09-24:15, Cross Dissolve (AE.AE_Impact_Dissolve) 48:23-49:21. The Impact ones are a plugin or pack on his machine, not the Premiere built-in Cross Dissolve match name; its owner and license were not checked.
- Render: ffmpeg scene detect (0.12) found cuts at 4.208, 6.958, 9.417, 12.75, 15.792, 20.292, 26.833, 30.5, 34.542, 37.292, 40.042, 43.625, 45.958. The project cut points match. The soft ones (02:17 leak, 24:00 lens blur, 48:23 dissolve) are not detected, as expected. Frames pulled 0.12 s either side of every join and viewed as two contact sheets (`sheet1.png`, `sheet2.png` in the scratch folder). 15:19 is a cut baked inside one clip (946), not a timeline join.
- Correction to my own critique: the R3 to R3b hand-off is a Morph Cut, not a dissolve.
- Add-ons checked by ffprobe and frames: push-in still is 2.75 s (same length as the 04:05 clip, same joins). End card A and B are 9.833 s, which equals 40:01 to the end 49:21, so they replace the three old cards. Card A frame 0 is black and the cover enters in under 0.5 s; the last frame is held, no fade built in.
- Sound names verified present in `data\assets\p-drive-index.csv` (index, not opened or played). Cue timing offsets (6 and 8 frames) are starting values.

## Choices
- Only two new soft transitions (Cross Dissolve at 06:23, Dip to Black at 26:20) so the piece does not repeat the Doom-track mistake (same effect on every join). No Push, Wipe, Zoom, Additive Dissolve or the P:\Tools "Transitions" pack (16 clips, not viewed, assumed flashy).
- 16 Free Transitions (.aep) and Rocketstock pack were not used or viewed. Blood Pour and Rip Down The Middle in WWD Kit are not transitions for this story.
- Premiere menu steps (Window, Effects, drag to cut, double-click for Duration) are standard; I did not verify them on his Premiere version (Adobe docs blocked here). Said so in one line.
- Dip to Black at 26:20 follows a very dark frame (bonfire avg brightness 29 of 255 per the critique), so it will look like a short natural fade.

## Not done
No audio heard, no Premiere project opened in Premiere, no video changed.
