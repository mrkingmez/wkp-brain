# Doom Expose Thumbnail Concepts

Zac ordered this thumbnail himself on 2026-12-02 (WWD thumbnails are normally Matt's). Nothing is generated yet. You click Generate.

## The pick

**Concept 1, Iron Stare.** One masked face fills the left half, a black wall on the right holds four big words, and the whole frame is in the green your end card already uses, so it reads at phone size and looks like the same video family.
Concept 3 is the wildcard backup and Concept 2 is the challenger for the A/B test below.

## Settings for all three (enter these)

- Model: the Adobe Firefly Image model, listed under Adobe models, not under Partner models. Use the newest Firefly Image entry in your menu.
- Aspect ratio: 16:9 (Widescreen).
- Content type: Photo.
- Output size: highest your panel offers.
- Variations: the panel gives several per click. Click Generate as many times as you like.
- Seed: write down the seed under each picture you keep.
- References: none. Do not upload the Doomsday poster or any Marvel picture.
- Read the credit number on the Generate button before you click and write it in settings-1.txt.
- If your panel shows a Negative or Exclude box, paste the negative text from the card. If it does not, skip it and use the reject list.

Reject any variation that shows a human face or real eye, any readable letters, a logo or emblem on the chest, or a hand with the wrong number of fingers.

## Concept 1: Iron Stare

**Layout.** Mask in the left 45 percent, three-quarter view facing right toward the text wall. Right 50 percent is near-black. Logo bottom left. Nothing in the bottom right corner (YouTube's time stamp sits there).

**Firefly prompt (paste only the text under the --- line; the ID, KIND, ENGINE, START_FRAME and AUDIO lines above it are log labels and do not go in the panel. Same for Concepts 2 and 3):**

```prompt
ID: DT-C1-iron-stare
KIND: still
ENGINE: firefly
START_FRAME: no
AUDIO: off
---
A battered riveted iron war mask with a narrow dark eye slit, worn inside a deep forest-green hood with heavy cloth folds, close three-quarter portrait facing right, mask placed in the left third of the frame, a thin green glow inside the eye slit, scratched weathered steel, black empty space on the right half of the frame, hard green rim light from behind, shallow depth of field, cinematic dark fantasy still, high contrast, deep blacks
```

**Negative text (only if the box exists):** human face, eyes, skin, letters, text, logo, emblem, watermark, extra hands, multiple masks.

**Text overlay (real text, added in Photoshop).** Four words in two lines on the right side, vertically centered.
- Line 1: THE MASK, white (#FFFFFF), about 190 pt.
- Line 2: STAYS ON, green (#4DF08C), about 190 pt.
- Font: Impact (same bold condensed look as your end card). Black outline 8 px, soft black shadow.

**Branding.** WWD logo, bottom left, about 14 percent of the frame width.

## Concept 2: Throne of One (the challenger)

**Layout.** Wide and quiet. A tiny hooded figure seen from behind in the lower right, a huge dark hall around it. Text sits in the open dark upper left. Logo bottom left.

```prompt
ID: DT-C2-throne-of-one
KIND: still
ENGINE: firefly
START_FRAME: no
AUDIO: off
---
A lone figure in a forest-green hooded cloak and iron-plated shoulders, seen from behind, standing small in the lower right of an enormous ruined gothic throne hall, towering stone pillars, an empty carved stone throne to the left, one shaft of green light falling through a broken window onto the figure, drifting dust, dark open space above, wide cinematic dark fantasy matte painting, deep shadow, high contrast
```

**Negative text (only if the box exists):** face, eyes, letters, text, logo, watermark, crowd, second figure.

**Text overlay.** Three words, upper left: WHO IS DOOM?
- Font Impact, white (#FFFFFF), about 200 pt, two lines (WHO IS / DOOM?), DOOM? in green (#4DF08C).
- Black outline 8 px.

**Branding.** WWD logo, bottom left, about 14 percent of the frame width.

## Concept 3: Takes the Mic (the wildcard)

**Layout.** Profile of an armored hooded figure speaking into an old chrome microphone, left half. Black space on the right for text. This one sells the "Doom narrates it himself" idea.

```prompt
ID: DT-C3-takes-the-mic
KIND: still
ENGINE: firefly
START_FRAME: no
AUDIO: off
---
A hooded figure in a forest-green cloak and riveted iron plate armor, profile view facing right, speaking into a vintage chrome ribbon microphone on a stand, an iron war mask covering the whole face, green light from the left, dark carved stone hall behind with soft haze, black empty space on the right third of the frame, cinematic dark fantasy still, high contrast, smoky atmosphere
```

**Negative text (only if the box exists):** human face, eyes, skin, letters, text, logo, watermark, second figure, headphones.

**Text overlay.** Four words, right side: DOOM TAKES THE MIC
- Line 1 DOOM in green (#4DF08C), about 260 pt. Line 2 TAKES THE MIC in white, about 150 pt.
- Font Impact, black outline 8 px.

**Branding.** WWD logo, bottom left, about 14 percent of the frame width.

## Retry rule (all three)

Attempt 2 changes one thing only (for example, move the subject or the light). If three attempts miss, switch to the next concept instead of writing a longer prompt. Save each prompt and seed in `D:\WKP\data\firefly-prompt-log\doom-thumb\`.

## Put it together in Photoshop (same for all three)

1. File > Open your chosen Firefly picture. Image > Image Size, set 1920 x 1080 px.
2. File > Place Embedded, pick `L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png`. Hold Shift and drag a corner to about 14 percent of the width, drop it bottom left, press Enter.
3. Press T for the Type tool. Click the dark zone, type the first line, set the font to Impact, size and color from the card. Repeat for the second line.
4. Double-click each text layer's empty area to open Layer Style. Tick Stroke: 8 px, black, outside. Tick Drop Shadow: black, 60 percent, distance 6.
5. Zoom out to the size of a postage stamp (View > Fit on Screen, then shrink the window). You must read every word at that size. If not, make the text bigger.
6. File > Export > Export As. Format JPG, quality high, check the file is under 2 MB. Save as `Doom Expose Thumbnail C1.jpg` (C2 or C3 for the others) in `L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\`.

## A/B test with YouTube Test and Compare

Challenger is Concept 2 against Concept 1 (the champion).
1. Upload the video as normal with Concept 1 as the thumbnail.
2. YouTube Studio > Content > click the video's thumbnail > Test and compare.
3. Upload `Doom Expose Thumbnail C2.jpg` as the second option. Leave the third slot empty, or put Concept 3 there if you want all three.
4. Start the test and leave it alone until Studio names a winner.
5. Write the result in the scoreboard below. Whichever style wins becomes the default for the next expose.

What this tests: close-up with a statement against wide scene with a question. Do not change the title during the test.

## How to judge this expose against your reviews

Make one row per video in a sheet. Pull the last six reviews first, then the expose. Read every number at the same age (day 7 first, day 28 for the final call), never a live video against an old one.

| Number | Where in YouTube Studio | What it tells you |
|---|---|---|
| Impressions click-through rate (CTR) | Analytics > Reach | Did the thumbnail and title earn the click |
| Average percentage viewed and average view duration | Analytics > Engagement | Did the format hold people (use percent, an expose is longer than most reviews) |
| Viewers who stayed past 30 seconds | Analytics > Engagement, the retention graph, read the bar at 0:30 | Did the cold open and the first minute work |
| Subscribers per 1,000 views | Subscribers gained divided by views, times 1,000 | Did it turn viewers into the channel's audience |

Rule: the expose wins if it beats the median of the six reviews on at least three of the four numbers. If it beats the median on retention at 30 seconds but not on CTR, the video is good and the thumbnail is the weak part. If CTR is high and retention is low, the thumbnail over-promises, soften the next one.

Do not judge CTR until the video has about 1,000 impressions, the channel is small and early numbers swing hard.

Series and season rundowns: add one row per video and one summary row per series (median of its CTR, percent viewed, 30-second retention, subs per 1,000 views) and compare series to series.

Scoreboard columns: Video, Format, Thumbnail version, Days live, Impressions, CTR, Avg percent viewed, Avg view duration, Stayed past 0:30, Subs gained, Views, Subs per 1,000 views, Verdict.

## Build order (graphic-design, 2026-12-05)

Check result: the three prompts pass prompt_lint (PASS x3) and the playbook and STANDARD.md rules (positive wording, one subject, under 730 characters, no references, no franchise names). Thumbnail text stays clear of the roar line "I am Doom", any score and any verdict. One fix was made: the paste line now says to paste only the text under the --- line. Tips below are tagged UNTESTED because nothing has been run on the Firefly Image model for this look.

1. **Concept 1, Iron Stare, first.** Click Generate 3 times (4 pictures per click, about 12 pictures). Change nothing between clicks. Pick the best 2 to 3.
2. **Keep** the picture where the mask is in the left third facing right, the eye slit glows green, the right half is clean black, and no letters or emblem show. Save the full-size file as `C1-keep-1.png` (and 2, 3) in the log folder.
3. **If all 12 miss,** attempt 2 changes ONE thing only (for example, "close three-quarter portrait" becomes "close profile portrait"), same wording otherwise. After attempt 3 on one concept, move to the next concept. Do not lengthen the prompt.
4. **Then Concept 2, Throne of One, 2 clicks (about 8 pictures), keep 1 to 2.** It is the A/B challenger and must be built too. Concept 3 only if C1 and C2 both fail, 1 to 2 clicks.
5. **Log seeds** in `D:\WKP\data\firefly-prompt-log\doom-thumb\C1-iron-stare\`, `C2-throne-of-one\`, `C3-takes-the-mic\`: one settings-N.txt per click. Fill the PANEL block (engine as shown, seed shown, credit number copied from the Generate button before the click, seed per kept picture). Save kept pictures in the same folder, and tell graphic-design the result so a LESSONS.md row is added that turn.
6. Photoshop text and logo come after the pick, per the steps above. Text only in code or Photoshop, never in the picture.
