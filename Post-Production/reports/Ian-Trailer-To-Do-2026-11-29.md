# Ian Trailer: What You Do Now

**Where it stands:** The silent pieces are done: the five Veo clips, the torn-photo rip, the 15 second end block, the workbench still and the two W1 stills.
**What is missing:** four stills (R3-16x9, R3b-16x9, H1, B1), the Premiere build, sound and music, then the 15 second and vertical versions.
**What is left for you:** 17 steps. Steps 1 and 2 take five minutes. Stop any time, nothing is due.

## Step 1. Make your work folder
1. Right-click the Desktop, New, Folder. Name it **Ian Finish**.
2. Open it. Make four folders inside: **Stills**, **Clips**, **Sounds**, **Export**.
3. DONE when all four folders show.

## Step 2. Copy the pieces in
Open `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\`. Copy (do not move) these.
Into **Clips**:
- `Raw Footage\V1.mp4`
- `Raw Footage\V4.mp4`
- `Rough Cut\Ian-Trailer-W1-Rip-3s-16x9-v3-paper-silent.mp4`
- `Rough Cut\Ian-Trailer-End-15s-16x9-v2-silent.mp4`

Into **Stills**:
- `Pictures\Photograph of a scarred wooden w 704265 zpe.png` (the duffel and gloves, tall picture)

DONE when 4 files sit in Clips and 1 in Stills.

## Step 3. Settle four things (answers already chosen, change one only if you disagree)
1. Kling video test for 600 credits: **NO.** Build the free cut first. You can add it later.
2. Torn-photo rip: **paper version** (the v3 file above).
3. Caption "Back then, he was the Wrench Turner.": **leave it out** unless Ian already said yes.
4. Length: **45 seconds, ending on the end block.** No extra car shot.

DONE when you have read the four answers. Nothing to click.

## Step 4. Make still 1, R3-16x9 (the boy's hand gives the wrench)
1. Open `D:\WKP Reports\Ian Book Trailer\2026-11-25 - Ian Firefly Prompts 16x9 (copy-paste v6).txt`.
2. Go to firefly.adobe.com, sign in, click **Generate image**.
3. Pick the model **Nano Banana**. Set aspect ratio **16:9**. Set variations to **4**. No reference picture. No style preset.
4. Copy the text under `=== R3-16x9 MAIN PROMPT` from the txt file. Paste it in the prompt box.
5. Read the number on the Generate button. Write it on paper. If it looks large, stop and tell Jarvis.
6. Click **Generate**. Once.
7. Look at the four pictures. Pick the one where the BOY holds the wrench, the car is low, and there are exactly two hands, no face, no text.
8. Download it. Save as `Stills\R3-16x9.png`.
9. DONE when the file is saved. None good: change one thing from the REDO lines in the txt file, three tries at most, then tell Jarvis.

## Step 5. Make still 2, R3b-16x9 (the young man's hand gives)
1. Same screen. Same settings (Nano Banana, 16:9, 4 variations).
2. Attach `Stills\R3-16x9.png` as the reference picture.
3. Paste the text under `=== R3b-16x9 MAIN PROMPT`.
4. Read the Generate button number. Write it down. Click **Generate** once.
5. Pick the one where the car, the older palm and the lamp sit in the same place as R3-16x9 and only the giving hand is larger.
6. Save as `Stills\R3b-16x9.png`.
7. DONE when saved.

## Step 6. Make still 3, H1 (the homecoming)
1. Same settings. Attach `Stills\R3b-16x9.png` as the reference.
2. Paste the text under `=== H1 MAIN PROMPT`.
3. Read the button number, write it down, click **Generate** once.
4. Pick the one with exactly three people, the soldier seen from behind, older parents, no child, and a correct flag (13 stripes, stars in a blue canton). Reject any with text or a patch.
5. Save as `Stills\H1.png`.
6. DONE when saved.

## Step 7. Make still 4, B1 (the brotherhood)
1. Same settings. Attach `Stills\H1.png` as the reference.
2. Paste the text under `=== B1 MAIN PROMPT`.
3. Read the button number, write it down, click **Generate** once.
4. Pick the one with exactly two men on a tailgate at dusk, one hand flat on the other's shoulder, no bottle, no logo.
5. Save as `Stills\B1.png`.
6. DONE when saved. You do NOT make W1. The rip clip already has it.

## Step 8. Start the Premiere project
1. Open Premiere. File, New, Project. Name it **Ian Finish**. Save it inside your Ian Finish folder.
2. File, Import (Ctrl+I). Select everything in Clips and Stills. Click Open.
3. Drag `V1.mp4` onto the New Item icon at the bottom right of the Project panel. A sequence appears. Premiere menu names NOT VERIFIED here.
4. Right-click the sequence, Rename: **Ian-45s-16x9**. Delete the V1 clip from the timeline.
5. Check: Sequence menu, Sequence Settings. It must say 1920 by 1080 and 24 frames per second.
6. DONE when the empty sequence is set. Time reads seconds:frames. 12:00 means 12 seconds.

## Step 9. Place the first five shots on track V1 (0:00 to 16:00)
Put each clip right after the one before it.

| Start | Length | Clip | Use from the clip | Into it |
|---|---|---|---|---|
| 0:00 | 3:00 | V1.mp4 | 0:00 to 3:00 | hard start |
| 3:00 | 3:12 | V4.mp4 | 0:19 to 4:07 | Cross Dissolve 1:00 |
| 6:12 | 3:18 | R3-16x9.png | still | Cross Dissolve 0:08 |
| 10:06 | 1:18 | R3b-16x9.png | still | Cross Dissolve 2:00 |
| 12:00 | 4:00 | V1.mp4 | 3:05 to 7:05 | hard cut |

How:
- Still length: right-click the still, Speed/Duration, type the length.
- Cross Dissolve: Effects panel, search Cross Dissolve, drag it between the two clips. Double-click it on the timeline, type the length, Alignment Center at Cut.
- Slow push on R3-16x9: click it, Effect Controls, Motion. Playhead on the first frame, click the stopwatch by Scale, type 100. Playhead on the last frame, type 104. R3b-16x9 goes 104 to 106.
- At 10:06 pause. You must see ONE wrench and ONE palm. Two wrenches means R3b drifted: click R3b, Effect Controls, Motion, Position, nudge 1 or 2 pixels until they line up.

DONE when the playhead at 16:00 sits on the end of the second V1 piece and the hand-off looks like one hand turning into another.

## Step 10. Place the homecoming and the brotherhood (16:00 to 25:00)
All hard cuts, no transitions.

| Start | Length | Clip | Push (Scale) |
|---|---|---|---|
| 16:00 | 3:12 | H1.png | 100 to 106 |
| 19:12 | 2:12 | H1.png again | 122 to 130 |
| 22:00 | 3:00 | B1.png | 100 to 105, and Position x 984 to 936 |

DONE when B1 ends at 25:00.

## Step 11. Place the rip, the duffel and the end block (25:00 to 45:00)
1. Drag `Ian-Trailer-W1-Rip-3s-16x9-v3-paper-silent.mp4` to V1 so it starts at 25:00. Do not trim or stretch it. It ends at 27:23. No transition either side.
2. Drag the duffel still (`Photograph of a scarred wooden w 704265 zpe.png`) to V1 at 28:00, length 2:00. Click it, Effect Controls, Motion, set Scale 250. Effects panel: add **Gaussian Blur** (Blurriness 80, tick Repeat Edge Pixels) and **Brightness & Contrast** (Brightness -40).
3. Hold Alt and drag a copy of the duffel up to V2. On the V2 copy delete the blur and brightness. Set its Scale to 78 at 28:00 and 83.5 at 29:23. Never crop it.
4. Drag `Ian-Trailer-End-15s-16x9-v2-silent.mp4` to V1 at 30:00. Do not trim it.
5. DONE when the last frame sits at 44:23 and the total is 45:00 exactly. Off by a few frames: lengthen or shorten the duffel still.

## Step 12. Add the one caption
1. Click the Type tool (T), click the Program monitor, type **He came home** then Enter, **from the war.**
2. White, bold, about 54 point, soft shadow, in the empty part of the picture. Window menu, Essential Graphics, to set it. NOT VERIFIED on your version.
3. Put it on V3 from 0:07 to 2:16.
4. DONE when it shows over the first clip. No other words go on screen. Do not add a price.

## Step 13. Watch it once
1. Play the whole thing with the sound off.
2. Look at the full frame for readable text, a badge or a name tape. Any one means swap that still for another Firefly variation.
3. DONE when you have watched all 45 seconds and nothing readable shows.

## Step 14. Music and sound
1. Open https://pixabay.com/music/solo-piano-ambient-509927/ ("Ambient" by leberch). Take a full-page screenshot showing the title, the line "Free for use under the Pixabay Content License" and the date. Save in Sounds as `2026-11-29 pixabay-ambient-page.png`.
2. Click **Download**. Pixabay may ask for a free account. NOT TESTED. Save the mp3 in Sounds.
3. Drag it to track A3. Start it at 3:00 with a 1 second fade in. Fade out 44:00 to 45:00. Cut it out from 30:00 to 38:14. By ear: normal 3:00 to 12:00, quiet 12:00 to 28:00.
4. Sound effects: Window menu, Essential Sound or Libraries (Adobe sounds are free to use). Add by ear: ratchet click at 0:00, one wrench clink at 10:06, paper tear at 26:10, duffel set down at 28:00, a quiet fire crackle 24:19 to 28:00. No voices, no crowd.
5. Cannot find the Adobe sounds in ten minutes: stop. Skip this part and send the silent export in step 15. The team mixes it.
6. DONE when the cut has music and you like how it sounds, or you stopped at item 5.

## Step 15. Export
1. File, Export, Media (Ctrl+M).
2. Format **H.264**, preset Match Source.
3. File name `Ian-Trailer-45s-16x9-v1.mp4`. Save in your Export folder.
4. If the Effects tab shows Loudness Normalization, tick it: -14 LUFS, true peak -1. NOT VERIFIED.
5. Click Export.
6. DONE when the file plays.

## Step 16. Send it back for the other three files
1. Copy to the PC: the export, the four stills (R3-16x9, R3b-16x9, H1, B1), your Pixabay screenshot, and a note with the credit number from each Generate button and your balance after.
2. Or email kingzpotus@gmail.com, subject **Ian cut v1**, with a Drive link if the file is too big.
3. Tell Jarvis: "Ian cut v1 is in."
4. DONE when Jarvis confirms. The team then builds the 15 second cut, the two vertical cuts, checks loudness and readable text, and returns all four files.

## Step 17. Deliver to Ian
1. Watch the four files the team returns: 45 s 16:9, 45 s 9:16, 15 s 16:9, 15 s 9:16.
2. Send Ian the four files, a message with which goes where, and the AI label note. Ian posts them. You do not post.
3. Recommended message: "Here is the trailer in four files. YouTube: the 16:9 45 second. TikTok and Facebook: the 9:16 45 second. The 15 second versions are for teasers. Please turn the AI label on for all three. The music is Pixabay, free under its license. If a claim ever lands, I have the license page."
4. DONE when Ian says he has all four. Tell Jarvis.
