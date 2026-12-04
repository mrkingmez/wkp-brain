# Ian trailer: smooth move on the father-and-boy still (2026-12-03)

## Zac sheet (what you act on)

**The shot:** the picture of the dad and the boy at the open truck hood, under the caged work light. It starts at Premiere 00:00:04:05 and ends at the next cut, 00:00:06:23. That is 66 frames, 2.75 s. It is the only picture in v1 that sits there; v1 has it dead still.

**Two finished clips (1920x1080, 24 fps, exactly 66 frames, same letterbox bars as v1):**
Folder: `P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Final\Add-ons\`
- A, push in (slow, 10 percent closer, toward the space between the man and the boy): `Ian-Still-FatherSon-A-pushin-2s75-1920x1080-24p-v1-h264.mp4`
- B, gentle drift (a tiny fixed zoom, camera slides down and right): `Ian-Still-FatherSon-B-drift-2s75-1920x1080-24p-v1-h264.mp4`
- Each also comes as ProRes 422 HQ (.mov) if you want the highest quality in Premiere. Use the .mp4 first, it is lighter.
My pick: A, push in. It leans toward the two faces and the hands on the truck.

**Drop one in (easiest, 8 clicks):**
1. In Premiere, File, Import (Ctrl+I). Pick file A (or B). Open.
2. Double-click the clip in the Project panel so it opens in the Source monitor.
3. In the timeline, click the ruler and type 0405 then Enter. The playhead jumps to 00:00:04:05.
4. On the left of the timeline, make sure V1 is the lit (blue) target button. Turn off the source patch on any other video track.
5. Press the Overwrite button under the Source monitor (the icon with the arrow pointing down into a bar). It replaces the still for exactly 66 frames and nothing after it moves.
6. Press the backslash key (\) to zoom the timeline out and check the cut at 00:00:06:23 still lands on the wrench-hand shot.
7. Right-click the new clip, Speed/Duration, and check it reads 00:00:02:18 at 100 percent. It should. (2 s 18 frames = 66 frames.)
8. Save, as a new version name, not over v1.

**Why yours was choppy (likely causes, I could not see your sequence, so check these in order):**
1. **Playback Resolution is below Full.** The little drop-down under the Program monitor (it says 1/2 or 1/4). At 1/2 Premiere draws the slow move on a smaller picture and the picture snaps from pixel to pixel. Set it to Full. This is the most common reason for choppy slow zooms that look fine after export.
2. **Slow move plus not enough pixels.** The still is 1584 x 672. Premiere has to enlarge it to 1920 wide (1.21 times) and then more while it pushes in. A slow move at about 1 pixel per frame shows every tiny jump if the resize is rough.
3. **Maximum Render Quality is off.** With it off, Premiere uses a quicker, rougher resize for moving pictures. Turn it on (steps below), and when you export tick Use Maximum Render Quality.
4. **Linear keyframes.** Linear starts and stops abruptly, so the move looks like it jerks at the ends. Use Ease In and Ease Out.
5. **Position keyframes as well as Scale.** Two moving numbers at once, each rounding on its own, can wobble. For a push in, animate Scale only.
6. **The move was too fast or too short.** A 10 percent push over 2.75 s is gentle. A big push over a short time at 24 fps shows judder.
7. Less likely: GPU acceleration. If the playback only stutters on your PC, File, Project Settings, General, Renderer: try Mercury Playback Engine Software Only for one test, then switch back.

**Do it yourself in Premiere (smooth version):**
1. Sequence menu, Sequence Settings. Tick **Maximum Bit Depth** and **Maximum Render Quality** if they are there. Click OK. (If you cannot find them on your version, skip this. Tell me the version and I will check.)
2. Under the Program monitor, set the Playback Resolution drop-down to **Full**.
3. Click the still on the timeline. Open the Effect Controls panel (Window, Effect Controls if hidden). Click the arrow beside **Motion**.
4. Right-click the still on the timeline. If "Set to Frame Size" has a tick, click it to untick, then if the picture is no longer full width, set Scale to 121.2 (this is width 1920 divided by 1584). Keep Position at 960, 540.
5. Make sure the playhead is on the first frame of the still (00:00:04:05). In Effect Controls click the **stopwatch** beside Scale. A keyframe diamond appears. Leave the value.
6. Click the ruler to jump to the last frame of the still (00:00:06:22). Type 133.3 in the Scale number (121.2 times 1.10) and press Enter. A second diamond appears.
7. In Effect Controls, right-click the first diamond, Temporal Interpolation, **Ease Out**. Right-click the second diamond, Temporal Interpolation, **Ease In**. (If you want less stop at the ends, use **Bezier**, then drag the handles shorter.)
8. Open the little arrow beside Scale to show the graph. The line should be a gentle S curve. If it is a straight line, redo step 7.
9. Click the timeline, then Sequence menu, Render In to Out (Enter), if the red bar shows. Play it at Full.
10. To push toward the faces and not the middle: Position cannot do this alone. Set the **Anchor Point** to about 1000, 480 (and Position to the same 1000, 480) before step 5. Then Scale zooms toward that spot.
11. Export: File, Export, Media. Tick **Use Maximum Render Quality**.

Nothing was spent or posted. v1 was not touched.

---

## Internal notes (not for Zac)

**Which still:** `Raw Footage\Use the first image only for col 90149 AZL.png` (1584x672). Matched against every 2.2:1 picture in Pictures and Raw Footage by pixel diff on the picture band of frame 101: AZL 2.9, the next best 44.96 (W1b-caught). Not the same as `Use the first image only for col 390743 hHw.png` (diff 65.87). Not matched to a named beat in the plan docs: H1 (homecoming) is a different prompt, so files are named FatherSon, not H1.

**Timing, from the v1 file:** scene-change scan (ffmpeg select scene 0.15) gives cuts at 4.208333 s (frame 101) and 6.958333 s (frame 167). Still occupies frames 101 to 166, 66 frames. v1 is 1920x1080 h264 yuv420p 24 fps, audio aac. The picture is placed 1920 wide in a letterbox, rows 133 to 946 (814 rows), black above and below.

**What v1 does there:** frame to frame luma difference across the whole segment 0.00 to 0.02 (dead static; small 0.5 blips at 5.0 and 6.25 s are in the first part of my scan, probably compression keyframes). So the v1 file as exported has no move at all, the choppiness he saw was in his own attempt. I did not see his attempt, causes are ranked guesses.

**Method:** `D:\WKP\Post-Production\projects\ian-trailer\v1-fixes\still_motion.py`. Per frame OpenCV warpAffine in float32, INTER_LANCZOS4, one single resample from the original 1584 px picture (always an upscale, 1.21 to 1.33 times, so no downsample aliasing; a 4x supersample then down would add a second resample and alias with Lanczos4, so I did not use it). Eased by a blend of smoothstep and linear (60/40) so it never fully stops at the cut. Output piped as 16 bit to ffmpeg: x264 CRF 12 slow High 8 bit 4:2:0 and ProRes 422 HQ 10 bit. bt709 matrix, tagged bt709 (v1 is untagged). A: scale 1.00 to 1.10 about an anchor at 52 percent x, 50 percent y of the picture. B: constant 1.07, window top left moves from (0.10, 0.15) to (0.90, 0.85) of the spare room, about 80 px across and 35 px down.
Letterbox kept (picture band rows 133 to 946) so it matches v1 and the cut in and out do not change. Full frame fill would need at least 1.33 times zoom (rejected, loses a third of the picture).

**Grain:** neighbors checked by high pass noise on frames: before-shot is the Veo clip with rounded film border, after-shot is a still, both clean digital, no visible film grain pattern in the frames I viewed. No grain added. Grade untouched (same pixels as the still, same as v1).

**Smoothness check (frame difference on the decoded h264, all 66 frames, luma mean abs diff):**
- A push in: step 1.33 min, 3.11 mean, 4.51 max. Largest change from one step to the next 0.20. Steps ramp up and down in a smooth hump (1.5, 1.9, 2.8, 3.7, 4.3, 4.5, 4.4, 3.9, 3.2, 2.3, 1.5 sampled every 6 frames).
- B drift: step 2.57 min, 5.68 mean, 7.77 max. Largest change step to step 0.56. Same hump. B shows bigger numbers only because the pan slides the whole picture; max step is the same shape.
- Frame count by ffprobe count_frames: 66 and 2.75 s for both mp4.
- In and out butt: A frame 1 versus v1 frame 101 mean diff 4.06 (same picture, tiny sub-pixel placement difference in how Premiere scaled it: the picture height 814.5 against my 814 band; invisible at a hard cut). Last frames differ from v1 by 26 to 28 because the move has travelled, as it should. v1 cut in frame to frame diff 87.4, cut out 50.8, so the cuts are hard cuts as before.
- Frames viewed: contact sheet `v1-fixes\frames\verify-contact-sheet.png` (A frames 1, 10, 20, 30, 40, 50, 60, 66; B frames 1, 22, 44, 66; v1 frame before the cut in and after the cut out). Viewed at reduced size only. Not viewed at full size or in motion. Not played in Premiere. ProRes .mov not decoded and checked; only the h264 was frame-checked (same frames fed to both encoders).
- Audio: clips are silent, as the v1 audio stays on its own track.

**Not verified:** why his Premiere version was choppy (no project seen); the Premiere menu names for his version (Sequence Settings tick boxes, Render In to Out, Overwrite button) were not checked against Adobe docs this run (no web check made), steps are by function with the menu names as I know them; the Anchor Point step 10 is by function (Premiere moves the zoom center with Anchor Point plus matching Position). No qa-director pass yet. No mobile or other-ratio version made (v1 is 16:9 only).

**Cost:** $0, free tools (OpenCV, ffmpeg). Tools: python 3.12 cv2 5.1, ffmpeg.
