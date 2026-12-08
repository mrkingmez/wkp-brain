# Wolfie Awards 2026: 3D Plan (animation-director, 2026-12-07)

Plan only. Nothing built, no source file changed, nothing spent. Delivery target: Mon 2026-12-28. Show: probably Wed 2026-12-30.

## 1. Bottom line

| Item | Call | Agent sessions (estimate) | Risk | Go / no-go |
|---|---|---|---|---|
| (a) One locked 3D trophy with loops and category plates | GO. Reuse last year's model, replace the surface | 3 to 4 | Low to medium | Look locked Sun 12/13 |
| (b) Talking interviewee for Gabby | GO as a 2D puppet. NO as a new 3D character | 2 to 3, plus art and voice | Low to medium | Test line Mon 12/14 |
| (c) Ice stage fly-through | OPTIONAL. Cheap parallax version by default | 1 (parallax) or 3 to 4 (3D) | Low / medium to high | 3D yes or no Fri 12/18 |
| Unreal Engine for any of it | NO | 0 | High | Decided now |

Work finishes Tue 12/22. That leaves Christmas week as buffer, not build time.

## 2. What was checked

- Last year's OBJ, loaded in headless Blender 5.2 in memory, not saved. Preview renders from front, right, back, left, plus close-ups, were viewed (Workbench preview shading, not a final render).
- Contact sheets `img_root.jpg`, `v_nom.jpg`, `img_posters.jpg`.
- Blender MCP is down (addon outdated, expects protocol 18). Headless Blender works, so this does not block the plan.
- Not checked: render times, the AE template, StreamYard's handling of transparent video, Unreal (never run by this department).

## 3. (a) The trophy

### Verdict on last year's model: reuse, retexture, do not rebuild

Measured:

| Number | Value |
|---|---|
| Triangles | 519,814 |
| Vertices | 259,916 |
| Size in file units (width x height x depth) | 1.13 x 1.90 x 1.22 |
| Non-manifold edges / open boundary edges | 158 / 80 |
| Separate mesh pieces | 7 (one body of 259,770 vertices, the rest tiny) |
| Loose vertices / zero-area faces | 0 / 0 |
| Texture | one color map, no other maps listed in the .mtl |

- **The sculpt is good.** Wolf head, mane, muscle, hands, feet, tail, and a round base with a blank panel on the front. It is far above what this department can sculpt by hand today. Zac rejected our last hand-built wolf, so a rebuild is the worst option.
- **The surface is the problem.** The color map is blotchy cyan and white patches with light painted into it. It cannot read as ice. Replace it with a new Blender material (frosted ice crystal, inner blue glow, black glossy base). The old fragmented UV layout stops mattering for that.
- **Honest limits.** The face is calm and soft, closer to a friendly husky than a fierce wolf. Fine detail is soft. Keep it, or it is a different statue.

### One design, not two

`WWD\reports\Award-Show-2026-Art-Prompts.md` (graphic-design) names the crystal still on the Nominee sticker (`a0abcc10-5a63-43d0-bc40-e2cd18ce48a1_0.png`) as the trophy master. Viewed: it shares the 3D model's pose family, fists, bushy tail, round black base and blank front panel. It is not an exact match (head and detail differ). So:

- That still is the **target look** for the new 3D material, matched from the same camera angle.
- Until 12/13 it stays the 2D stand-in. If Zac picks a 3D look, the 3D renders become the master everywhere, and the Nominee sticker and card cutouts get re-made from them.
- If no 3D look matches it well enough, the still stays the master and the 3D model is not shown. Never both on the same night.

### Work

1. Repair the open and non-manifold edges and remove stray pieces (glass materials show these faults). Work on a copy, save as `D:\Blender Projects\Wolfie Trophy v1.blend`.
2. Three material looks as still images. Zac picks one. That locks the trophy and ends the four-designs problem.
3. A new thin metal plate over the front panel with real 3D lettering, one per category, spelled from the final list after Tuesday's meeting.
4. Renders at 1920x1080, 30 fps:
   - Turntable loop, blank plate, about 8 s.
   - Idle loop, front facing with a gentle sway, one per category, so the name stays readable.
   - Reveal, about 4 s: dark, rim light, glow comes up, camera pushes toward the plate.
5. Two outputs of each: transparent master (ProRes 4444) and a finished MP4 over the existing ice stage art for live playback.

### Limits

- The plate is small on screen (roughly 250 x 55 pixels with the full trophy in a 1080p frame, estimated from the preview). Long names need two lines, the reveal pushes in, and the category also appears as a large 2D title.
- See-through glass over a transparent background often looks washed out. The look test must be done on the stage art, and the trophy may end up as dense frosted ice, not clear crystal.
- Render time is not measured. First build session times one frame. If nine category sets are too slow, switch to the faster EEVEE renderer, or render one shared loop and lay the names on as 2D plates.
- 519,814 triangles is over the 150,000 budget in STANDARDS A5. Reason: offline render only. Reduce only if render time forces it.

### License (must be logged before use)

- The model came from Meshy. Current terms (page dated 2026-12-04, https://www.meshy.ai/terms-of-use): free plan output is CC BY 4.0, commercial use allowed with credit to Meshy. Paid plan output is owned by the customer.
- The terms in force in December 2025, when it was made, are NOT VERIFIED.
- Safe route: put "Trophy model made with Meshy (CC BY 4.0)" in the video description, unless Zac confirms he was on a paid plan. Either way, save proof of the plan if he can find it. It is not yet in the asset log; first build session adds it.

**Fallback:** the best still of the new material (or last year's best crystal still) with a 2D push-in, glint and snow in code, plus the category as 2D text.
**Go / no-go:** Sun 12/13, material pick. If none of the three looks beats last year, take the fallback.

## 4. (b) The interviewee puppet for Gabby

### Is a 3D head and jaw rig realistic?

The mouth movement is the easy part: a script can open a jaw from the loudness of an audio file. The character is the hard part.

| Route | Honest read |
|---|---|
| Cut a jaw into the trophy wolf | Not advised. Closed muzzle, no mouth interior, 520k triangle mesh. Real surgery, likely to look broken |
| Build a new 3D Woofie from scratch | Not advised. Our hand-built character failed Zac's bar and nothing since shows it is fixed (planar head drill also failed) |
| Find a free rigged creature | Possible but unproven: quality, license and a working mouth are all unknown. Not a plan to bet a show date on |
| **2D puppet from one good painting** | **Recommended** |

### The 2D puppet

- An original character. Never a real person's face or voice.
- graphic-design already has three guest prompts (6A Wolf, 6B Woofie, 6C invented celebrity). For a jaw puppet pick **6B Woofie**, with 6A as second: a muzzle takes a hinged jaw far better than a human-style face.
- Two additions needed from graphic-design: the winning guest on a plain flat background (their prompts seat it in a chair), and one edit of that same picture with the mouth open, for the mouth interior.
- We split it into layers (head, lower jaw, mouth interior, eyelids, ears). A script drives jaw from the audio, adds blinks, small head tilts and ear flicks.
- voice-director designs an original voice in the ElevenLabs month already paid. Check the credits left before generating. script-room writes the words.
- The interview is a pre-recorded clip played full screen, not live puppeteering. About 2 to 3 minutes keeps it fun and the work small.

**Quality limits:** it will look like a charming cartoon puppet, not a film creature. The jaw flaps with volume; it does not shape each sound. Pitch it as a puppet gag and that works in its favor. Cutting layers cleanly from one painting is the main risk, and Zac has been unhappy with code-drawn art, so the art must be real image-model art with code only moving it.

**Fallback:** the same painting with a glowing speech frame, blinks and a bouncing sound wave. No mouth work.
**Go / no-go:** art picked Fri 12/11. Ten second talking test Mon 12/14; if the jaw looks wrong, take the fallback. Gabby's questions recorded by Fri 12/18. Final clip Tue 12/22.

## 5. (c) Ice stage fly-through

| Version | What it is | Sessions | Risk |
|---|---|---|---|
| Parallax (default) | The existing ice stage painting split into depth layers, slow push in, snow and light beams. Not really 3D. wwd-vfx can build it | 1 | Low |
| 3D set | Blender stairs, floor reflections, ice pillars, light beams, two giant copies of the locked trophy wolf as guardians. 8 to 12 s | 3 to 4 | Medium to high |

Limits of the 3D version: it may well look flatter than the painting, which is already strong. The guardians would be standing wolf-men, not the sitting wolves in the art. Render time with beams and glass is unknown.

**Fallback:** parallax, or the still painting.
**Go / no-go:** Fri 12/18. Start 3D only if (a) and (b) have both passed. If the first test frame does not beat the painting, stop.

## 6. Unreal Engine 5.8

No. This department has never run it, no agent can drive the editor live, and every step would cost Zac clicks. Blender covers everything above.

## 7. What only Zac does (estimated about 40 minutes total plus recording)

| When | Task | Time (estimate) |
|---|---|---|
| Tue 12/8 meeting | Bring back the final category names, exact spelling. Settle one show name for all graphics | 5 min |
| By Fri 12/11 | Run the puppet Firefly prompts, pick one picture | 15 min |
| Any time before 12/13 | Say which Meshy plan he used (or "do not know") | 1 min |
| Sun 12/13 | Pick one of three trophy looks from his phone | 3 min |
| Mon 12/14 | Watch the puppet test, yes or no. Pick the voice | 5 min |
| By Fri 12/18 | Ask Gabby to record her questions | 5 min of his time |
| By 12/23 | Test one finished clip in StreamYard playback | 10 min |

ElevenLabs generation runs against the paid month; any new spend would need his yes with the price. None is planned.

## 8. Build order

| Dates | Work |
|---|---|
| 12/9 to 12/13 | Trophy repair and three looks. Puppet art |
| 12/14 to 12/18 | Puppet test and rig. Plates and loops once the look is locked. Voice |
| 12/18 to 12/22 | Final renders, interview clip, stage version |
| 12/23 to 12/28 | Zac's playback test, fixes only. Hand over Mon 12/28 |

Every deliverable is checked against `ANIMATION\STANDARDS.md` before wwd-director sees it.

## 9. If time runs short, cut in this order

1. 3D stage.
2. Per-category 3D loops (keep one trophy loop, names as 2D plates).
3. Puppet mouth movement (use the fallback frame).
4. Never cut: one locked trophy design, correctly spelled names.
