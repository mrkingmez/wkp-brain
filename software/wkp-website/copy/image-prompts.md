# warriorkingproductions.com redesign: image prompts

Prepared by graphic-design, 2026-12-15, ordered by web-director. PROMPTS ONLY. Nothing generated, no credits spent, nothing posted. Zac clicks Generate himself and reads the credit readout at the button. Every picture is made by an image model. Code never draws any of them. Every word that appears on the site goes on in code.

Label the finished art AI-generated wherever the site's footer or credits line covers imagery.

## Look in one line
A royal workshop from the near future: black stone and brushed steel, crimson light, gold lamp glow, a quiet sense that something wonderful is being made behind the next door. Zac's palette: crimson red, black, gold, steel. Golden-ticket wonder, kept to feeling only: warm light spilling from gaps, ornate gates, brass-and-steel machinery. Not a factory of sweets, not a film set.

## Source logos viewed (2026-12-15)
- Warrior King Productions-01.jpg: red and black camera-aperture ring with WKP inside, red serif wordmark. Source of the crimson and black.
- wklogo2.png (960 by 540 only): white sword planted in dark faceted rock, gold woven crown of thorns around the blade, pale snowy low-poly mountains, blue daytime sky. Its title text sits across the top. Source of the sword, crown and rock shapes.
- YouTube Banner.png: steel lettering over a stormy castle bridge. Source of the steel and storm mood. It looks like a stock photograph of a real castle, license NOT VERIFIED, so no prompt copies it.

## Settings that apply to every picture (Zac checks at the panel)
- Model: Nano Banana, the partner model Zac used in Generate image (PROVEN panel fact, 2026-11-25). Commercial safety of partner models: NOT VERIFIED. Zac's note says Nano Banana looked unlimited, a fair-use cap and resolution limit are NOT VERIFIED. Zac reads the credit readout before clicking.
- Resolution: the highest the panel offers, then an upscale step if the site needs more width. Panel maximum NOT KNOWN.
- Variations: take every variation the panel gives, pick by eye.
- Seed: record it in the log if the panel shows it. Keeping a seed on a one-change redo is UNTESTED.
- References: the panel allows up to three, no strength slider. Prompts carry the reference job in plain words.
- No negative box exists. Every prompt is positive only. Reject list under each picture replaces it.
- Prompt limit unknown. Each prompt is under 730 characters. If the panel cuts one, tell graphic-design where it stopped.
- Tags: every tip below is UNTESTED on Zac's account unless it says PROVEN.

---

## 1. Hero at night: the sword and the crown of thorns

File names to save: `hero-night-16x9-v1.png`, `hero-night-9x16-v1.png`

Reference to upload (image one): a copy of wklogo2.png with the title strip cropped off the top (free crop, see fallback). This keeps the title letters out of the reference so the model does not redraw them.

Prompt, wide 16:9:

```text
Wide cinematic night landscape. A tall straight white sword stands point-down in a dark jagged rock at the center, a woven ring of gold thorn branches resting around the blade just above the rock. Snowy mountain peaks recede on both sides under a dark stormy sky with heavy clouds. Warm gold rim light traces the blade, the golden thorns and the rock edges, with a thin crimson glow along the far horizon. Fine snow drifts through the air. A wide band of dark calm sky fills the top third. Photoreal, deep black shadows, steel-blue snow. Take the sword, the crown shape and the rock shape from the first image.
```

Settings: ratio 16:9, reference one image (cropped wklogo2.png), highest resolution.

Prompt, tall 9:16: use the same text with the first sentence changed to `Tall cinematic night landscape.` and the sentence `A wide band of dark calm sky fills the top third.` changed to `A tall band of dark calm sky fills the top quarter.` Settings: ratio 9:16, same reference. Reason to generate it natively: a crop of the wide one is smaller and softer.

Crop plan if the tall one is cut from the wide one: the sword, crown and rock sit in the middle 30 percent of the wide frame. A 9:16 slice from the center keeps all three and the sky above. The mountains and the crimson horizon are lost, which is fine because the gold and the sword carry it. Cut at full resolution, never from a downscaled copy.

Reject when you eyeball the variations: crown floating off the blade or doubled, a second sword, a figure or statue in the scene, any letters or symbols in the sky or on the rock, a sunrise (this is night), snow that looks like a flat white wall.

Nine-point check (hero, no people so point 1 reads "sword and crown match wklogo2"):
1 sword and crown match the reference. 2 gold thorns on the blade only. 3 rock and mountains match the logo's shapes. 4 wide low-angle, sword centered. 5 gold rim light from one side, shadows fall away from it. 6 crimson, black, gold, steel, cold sky. 7 sword stands taller than the rock, crown fits the blade. 8 sword upright, horizon level. 9 night. 10 no hands or faces to fail. 11 no text, no logo. 12 no geometry the site depends on beyond center placement. Result: not run, Zac checks at full size.

Free fallback (no credits): `wklogo2.png`, crop away the title strip (the top 110 pixels of the 540), then make it a night picture in Adobe Express, Photoshop or ffmpeg: drop exposure hard, push the shadows to near black, tint the sky dark steel-blue, lift the white of the blade and the gold of the crown with a local brighten, add a soft gold glow around the crown, a dark vignette, and film grain. The source is 960 by 540, so for a hero at web width use an upscale step and keep the picture behind dark overlay and the headline. This is a grade of Zac's own render, so the license is his. For the 9:16 version crop a tall slice around the sword and crown from the same graded file.

---

## 2. Factory floor: the editing bay and sound booth as a royal forge

File name: `factory-floor-16x9-v1.png`

Prompt:

```text
Wide interior of a grand creative workshop built like a royal forge, empty and quiet. An editing bay of curved dark desks holds several glowing monitors that show only abstract color waveforms and bars, beside a glass sound booth with padded charcoal walls. Black steel arches with thin crimson light strips rise overhead. The polished dark floor reflects rows of tall amber lamps. Brass and brushed-steel details, warm dust drifting in gold light. Cinematic photoreal, palette of crimson, black, gold and steel, deep perspective, open space on the left third.
```

Settings: ratio 16:9, no reference, highest resolution.

Reject when you eyeball: any person or silhouette, readable words on a screen or sign, a real brand mark on a monitor or chair, sparks that read as welding with a person near, a general office look with white light.

Nine-point check: 1 no people to match. 2 no costume. 3 one room with desks left, booth right. 4 wide, eye level, deep perspective. 5 lamp light from above and ahead. 6 crimson, black, gold, steel. 7 desks, monitors and booth believable against each other. 8 arches converge, floor flat. 9 an indoor evening glow. 10 no hands or faces. 11 screens must show only waveforms, check at full size. 12 empty left third for site copy. Result: not run.

Free fallback: no scene can be made from the logo, so use a graded texture band: crop the gold crown close-up from `wklogo2.png` (the woven thorn ring fills a tall crop), grade it black, steel and gold with a crimson edge glow, and use it as the section background behind headline and copy. This holds up without a caption because it is a clean brand texture, but it is not a picture of a room. The site layout should accept a texture band in this slot.

---

## 3. Books room: an open book on a stone table in forge light

File name: `books-room-3x2-v1.png`

Prompt:

```text
Close three-quarter view of an open book with smooth blank cream pages on a thick stone table in warm forge light. The plain dark crimson leather cover lies smooth and unmarked, edged in thin gold. Behind it a stone alcove holds a steel candelabra with tall flames, and out-of-focus forge embers glow orange-gold. A few gold sparks float in the air. Brushed steel and black stone, shallow depth of field, photoreal, rich shadows, deep crimson and gold tones.
```

Settings: ratio 3:2 (Zac checks the panel offers it, otherwise 4:3 and crop), no reference.

Reject when you eyeball: marks, squiggles or fake words on the pages or cover, a spine title, a second book stacked in a way that fuses, flames sitting on the pages, hands or a person.

Nine-point check: 1 no people. 2 no costume. 3 stone table and alcove stay one place. 4 close three-quarter, shallow depth. 5 forge light from behind, soft fill from the candles. 6 crimson, gold, steel, black. 7 book as large as a hardback on a table, candelabra taller than the book. 8 table edge level, book flat. 9 evening glow. 10 no hands. 11 pages and cover must be free of marks, check at full size. 12 nothing site-critical. Result: not run.

Free fallback: crop the rock and blade edge from the lower middle of `wklogo2.png` (dark faceted rock under the sword) and grade it into a black stone texture with a warm gold gradient light from one corner. Use it as the books-room card background and place the real book covers over it in the layout. A faceted rock under a gold light reads as a stone table.

---

## 4. Audio room: vintage microphone and mixing console

File name: `audio-room-3x2-v1.png`

Prompt:

```text
A vintage ribbon microphone with a gold grille stands on a brushed-steel stand in front of a large analog mixing console. The console has a black panel, rows of smooth steel faders, round gold knobs and small crimson indicator lights. A dark studio with one warm gold lamp pool, soft steel reflections and a crimson haze fading into black behind. Quiet and empty, shallow depth of field, photoreal product photography, close view from slightly below.
```

Settings: ratio 3:2 (same panel note), no reference.

Reject when you eyeball: any lettering, numbers or scale marks on the faders and knobs, a modern pop filter with a brand look, a person or hands, a headset, a console that melts into the microphone.

Nine-point check: 1 no people. 2 no costume. 3 console behind, microphone in front. 4 close, slightly low. 5 gold lamp from one side, crimson glow behind. 6 crimson, black, gold, steel. 7 microphone small against console, believable. 8 console edge level, stand upright. 9 night studio. 10 no hands. 11 the panel must carry no readable marks, check at full size. 12 nothing site-critical. Result: not run.

Free fallback: crop the thin gold ring of the crown from `wklogo2.png` (a round gold shape) and place it large and blurred against a black to crimson gradient with a steel-gray lower band. Gold circle on dark reads as a knob or lamp. Brand texture only, not a room picture. Zac's aperture ring in `Warrior King Productions-01.jpg` is the second free option for this slot: crop the ring alone on a black field, and recolor the white to black.

---

## 5. Latest room: a sealed door with light under it

File name: `latest-door-3x2-v1.png`

Prompt:

```text
A tall closed double door of black iron and dark wood with plain gold scrollwork panels, set in a stone archway at the end of a dark corridor. A bright band of warm gold light spills from the gap under the door and across the polished dark floor. A thin crimson glow edges the arch. Steel hinges, low mist along the floor, symmetrical centered composition, deep shadows, photoreal cinematic, quiet and full of promise.
```

Settings: ratio 3:2 (same panel note), no reference.

Reject when you eyeball: words or a plaque on the door, a person or shadow of a person in the light, light coming through the door face instead of the gap, a door that opens, a fire or explosion look.

Nine-point check: 1 no people. 2 no costume. 3 one corridor, one door. 4 centered, eye level, symmetrical. 5 light from the gap, falls forward across the floor. 6 crimson, black, gold, steel. 7 door about twice human height, believable. 8 verticals straight, floor flat. 9 interior, no sky. 10 no hands or faces. 11 the door panels must carry scrollwork only, check at full size. 12 the light under the door must be visible, it is the whole idea. Result: not run.

Free fallback: take a narrow horizontal strip of the far horizon of `wklogo2.png` where the pale mountains meet the sky, grade it to near black with one thin warm gold line of light across the bottom third, add a soft crimson edge glow and mist from a blurred copy. A single glowing line under a dark field reads as light under a door. Brand texture only.

---

## Order of work and when to stop
1. Make the hero first (sets the sword, crown and grade). If the crown does not hold, use the two-line edit: `Change the gold crown of thorns so it rests around the blade just above the rock as one complete ring. Keep the sword, rock, mountains, sky and light as in the source.` One change per pass.
2. Then rooms 2 to 5 in any order, each on its own. Three failed tries on one picture means redesign that picture (new camera, simpler props), never a stronger sentence.
3. Zac sends results back. Graphic-design logs every result and runs the full-size check the same turn.

## What only Zac decides
Which variation is kept per slot. Whether to use partner-model art on a site that sells product (commercial safety NOT VERIFIED). Whether the fallback textures ship if credits or the model are not wanted.
