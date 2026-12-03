# KDP cover ART prompts, 3 paperbacks (2026-12-02)

Ordered by kdp-director for Zac. Written by graphic-design. Nothing generated, nothing spent. Credit cost NOT RETRIEVED, read at Generate button. Zac clicks Generate. Method: `REFERENCE\PROMPTING-PLAYBOOK.md`, `data\firefly-prompt-guide\STANDARD.md` (rules R1 to R17, PANEL facts block).

## 0. Sources and what is and is not verified

| Item | Value | Source or tag |
|---|---|---|
| Trim, pages, paper | 8.5 x 11 in, 110 pages, black ink white paper | KDP-SPECS.md section 4, market file Book 1 to 3 |
| Spine | 110 x 0.002252 = 0.248 in | KDP-SPECS.md (COV formula), DERIVED |
| Full wrap | 0.125 + 8.5 + 0.248 + 8.5 + 0.125 = 17.498 x 11.25 in = 5249 x 3375 px at 300 dpi | DERIVED, matches the brief |
| Spine text | allowed at 79 pages or more | KDP-SPECS.md |
| Barcode | KDP adds one if absent, suggested 2 x 1.2 in, 0.25 in from spine and trim, plain white box | KDP-SPECS.md |
| Cover PDF | 300 dpi min, CMYK, flattened, fonts embedded | KDP-SPECS.md |
| AI disclosure | KDP requires telling it when cover art is AI-generated | KDP-SPECS.md row "AI disclosure" |
| Series names | Thistle and Quill, Tin Whistle, Brass Key: 0 to 2 first-page Amazon hits, NOT a trademark search | market file. Zac or kdp-director runs USPTO and KDP checks |
| Image model | Zac's still model is Nano Banana (Google partner model inside Firefly). Commercial safety of partner models: NOT VERIFIED | STANDARD.md PANEL facts. Adobe's own Firefly Image model is the marked commercially safe route per `memory\topics\firefly-models.md` |
| Panel ratios, max resolution, upscale control | NOT VERIFIED. Zac checks at the panel | |
| Every prompt tip below | UNTESTED on Nano Banana, no print-cover run on file | Playbook G |

## 1. Plan: one wrap, built from two portrait images

Why two images and not one wide one: a wrap at 1.555 to 1 is wider than any ratio the panel lists in our notes, and a single wide generation puts the spine fold in a place the model does not know about. Front and back are each close to 3:4, so each gets its own generation and the spine is a flat color bar built in code (R14: no type from the model).

Geometry (DERIVED):

| Part | Size in | Size px at 300 dpi | Where it sits in the wrap (x from left) |
|---|---|---|---|
| Back panel art (bleed on left, top, bottom) | 8.625 x 11.25 | 2588 x 3375 | 0 to 8.625 in |
| Spine | 0.248 x 11.25 | 74 x 3375 | 8.625 to 8.873 in |
| Front panel art (bleed on right, top, bottom) | 8.625 x 11.25 | 2588 x 3375 | 8.873 to 17.498 in |

Ratio of one panel: 8.625 / 11.25 = 0.767. Closest panel ratio is 3:4 (0.75), next 4:5 (0.80). Ask for 3:4. Then crop about 2 percent of the height (trim a strip from the top and bottom evenly) so it matches 0.767. A 4:5 result would need about 4 percent cut from the sides instead, so 3:4 is the first choice.

Upscale step (UNTESTED): ask the panel for its highest resolution. The source will be well under 2588 px wide, so run one upscale (the panel's own upscale, or Photoshop Super Resolution) to 2588 x 3375, then check faces of objects and edges at full size. Do not upscale more than the one step. If the source is under about 1400 px wide, say so on the log line, the cover will look soft at print size.

Flat painted styles (Books 1 and 2) upscale better than the realistic style (Book 3), so Book 3 carries the most upscale risk.

Reference use (Zac's panel takes up to three references, no strength slider): generate the FRONT first. For the BACK, attach the winning front as reference one and use the role sentence already written in the back prompt. Background-sky and wall zones stay empty so the type goes on in code.

Safe zones, in the coordinates of each 2588 x 3375 panel (0.25 in = 75 px, 0.125 in = 37.5 px):

| Panel | Free of detail | Detail may live here |
|---|---|---|
| Front | Left 0.25 in at the spine fold (75 px), plus a 0.375 in frame (112 px) along the right, top and bottom edges | Middle band, y 4.3 to 9.9 in |
| Back | Right 0.25 in at the spine fold (75 px), plus a 0.375 in frame along the left, top and bottom | Bottom band, y 9.0 to 10.8 in, and edges only as the prompt says |
| Spine bar | All of it. Flat color only. Keep 0.1 in either side of the 0.248 in bar clear of detail on both panels in case of a printing shift | none |

## 2. House rules applied here

- No readable text in the image. Words that draw text (book, sign, label, letters, numbers, clock) are kept out of the prompts. Title, series, author and blurb go on in code.
- No people. This keeps hands and faces out of a print file, and avoids age words. Book 2 uses an animal character, tagged as an illustrated character.
- Panel has no negative box, so every prompt works alone and the reject list is for Zac to eyeball.
- Prompts are under 730 characters each (see character counts in section 7).
- Palette is flat blocks of color so type sits on solid zones, not on texture.
- Series look: all three covers share one layout (title top, art middle, author bottom, spine bar) so the three series read as one catalog while each keeps its own colors.

## 3. BOOK 1: Thistle and Quill (cozy mystery logic grid puzzles, adults, large print)

Folder: `data\firefly-prompt-log\kdp-thistle-and-quill` (create on first run, see section 8).

Mood: warm, safe, village at dusk. Reader is 50 plus, so the thumbnail must be calm and warm, not busy.

### 3a. Hex palette (contrast computed 2026-12-02 from the WCAG formula)
| Role | Hex | Use |
|---|---|---|
| Plum ink | #2B1B3D | background of sky, spine bar |
| Thistle plum | #4A3166 | secondary plum |
| Cream | #F6EEDC | title and author type. 13.7 to 1 on #2B1B3D, 9.5 to 1 on #4A3166 |
| Amber | #D9A441 | subtitle and series line. 7.0 to 1 on #2B1B3D |
| Moss | #5C7A4E | foliage, art only |

### 3b. FRONT art prompt (3:4)
```prompt
ID: kdp-thistle-front-v1
KIND: still
ENGINE: nano banana in Firefly (Zac confirms the model on the panel)
---
Illustrated cozy village lane at dusk in a flat gouache storybook style. The lower half shows a row of crooked stone cottages with warm amber lit windows, a teapot steaming on a windowsill, a black cat sitting on a low wall and purple thistle flowers in the foreground. The upper half is a smooth deep plum twilight sky with a few tiny soft stars and a great deal of empty room. Palette of deep plum, moss green, warm amber and cream. Portrait orientation, flat color shapes, soft paper grain, calm edges.
```

### 3c. BACK art prompt (3:4)
Attach the winning front as reference one.
```prompt
ID: kdp-thistle-back-v1
KIND: still
ENGINE: nano banana in Firefly
---
Take only the palette and gouache style from the first image. Quiet interior still life in that style. A smooth deep plum wall fills most of the frame with soft paper grain, evenly lit and calm. At the bottom edge sits a small wooden table holding a porcelain teacup, a feather quill in an inkwell and a sprig of purple thistle, with a warm lamp glow in the lower corner. Palette of deep plum, amber, moss green and cream. Portrait orientation.
```

### 3d. Spine color note
Flat #2B1B3D bar. Type in cream #F6EEDC, one line reading down (US convention: top to bottom) in a bold serif: series name small, title, no art. Keep type 0.08 in clear of each spine edge, so about 0.088 in of type height at most. Test a printed proof or the KDP previewer before upload.

### 3e. Settings to enter (Zac fills blanks)
| Field | Value |
|---|---|
| Model | Nano Banana in Firefly (or Adobe Firefly Image if Zac wants the commercially safe route, panel check) |
| Aspect ratio | 3:4 |
| Resolution | the highest the panel offers (read it off the panel, NOT VERIFIED) |
| Content type | Art (illustration) if the panel offers it, else leave default |
| References | front: none. back: the winning front as reference one |
| Negative text | none, the panel has no box |
| Seed | write down what the panel shows, NOT SHOWN until Zac reads it |
| Credit readout | credit cost NOT RETRIEVED, read at Generate button, copy it into settings.txt |

### 3f. Redo variants (one change each, after the first result, never both at once)
- Redo A (composition): change the village lane to one single stone cottage with a lit window, a garden gate and a hedge, keeping the plum sky, palette, style and empty upper half as in the source.
- Redo B (medium): change the gouache look to layered paper-cut shapes with soft shadows between layers, keeping the village lane, the palette, the plum sky and the empty upper half as in the source.

### 3g. Reject when you eyeball the four variations
Any letters or numerals on windows or doors, a person or a hand, extra cats beyond one, sky not smooth in the top third, detail running into the left 0.25 in strip.

### 3h. Type layout (front 8.625 x 11.25 incl. bleed)
| Zone | Where | Spec |
|---|---|---|
| Title | y 0.375 to 4.2 in, centered | 2 or 3 lines, cream #F6EEDC, bold serif, cap height 1.1 in or more. Title is the cozy hook words only |
| Series line | directly above the title, y 0.45 to 0.85 in | amber #D9A441, cap height 0.45 in, all caps spaced. Reads "Thistle and Quill Puzzles" |
| Subtitle zone | y 4.2 to 5.3 in, on the plum sky edge | cream, cap height 0.5 in, short line only ("Large Print Logic Grid Mysteries") |
| Author zone | y 10.0 to 10.8 in | cream, cap height 0.45 in, on a flat plum strip added in code if the art is busy there |
| Dead zones | 0.25 in at spine fold, 0.375 in right, top, bottom | no type |

Thumbnail check at 100 x 160 px: the front cover is 8.5 in across, so 1 inch is about 11.8 px. A 1.1 in title cap height is about 13 px, readable. The subtitle at 0.5 in is about 6 px, which will blur, so the title carries the sale and the subtitle is for the full-size page. Run a 100 x 160 px export on the finished front and read it before approval.

## 4. BOOK 2: Tin Whistle Puzzles (kids 8 to 12, detective club logic puzzles)

Folder: `data\firefly-prompt-log\kdp-tin-whistle`.

Mood: bright, friendly, secret-club adventure. Buyer is a parent or teacher, reader is 8 to 12, so cheerful but not babyish.

### 4a. Hex palette
| Role | Hex | Use |
|---|---|---|
| Navy | #14213D | title bar and outlines, spine bar |
| Cream | #FFF4D6 | body type. 14.6 to 1 on navy |
| Sunshine | #FFC93C | title type on navy. 10.4 to 1 |
| Teal | #1F7A8C | sky, art only. Yellow type on teal is only 3.2 to 1, so never set yellow type straight on teal. Cream on teal is 4.5 to 1, large type only |
| Tomato | #E4572E | accents, art only |

### 4b. FRONT art prompt (3:4)
```prompt
ID: kdp-tinwhistle-front-v1
KIND: still
ENGINE: nano banana in Firefly
---
Cheerful illustrated treehouse clubhouse built into a big oak tree on a bright sunny afternoon, with a rope ladder, round windows, a giant magnifying glass leaning on the trunk and a small tin whistle on a red cord hanging from a branch. A friendly orange fox in a detective cap peeks from between the roots. Flat vector storybook style with bold clean outlines. A bright even teal sky fills the top third with a few white clouds and plenty of empty room. Palette of teal, sunshine yellow, tomato red, navy and cream. Portrait orientation.
```

### 4c. BACK art prompt (3:4)
Attach the winning front as reference one.
```prompt
ID: kdp-tinwhistle-back-v1
KIND: still
ENGINE: nano banana in Firefly
---
Take only the palette and flat vector style from the first image. Cheerful storybook scene in that style. A bright even teal sky with a few white clouds fills most of the frame, calm and evenly lit. A wide band of green grass runs along the bottom with a small magnifying glass, a tin whistle on a red cord, a trail of paw prints and a few yellow flowers. Palette of teal, sunshine yellow, tomato red, navy and cream. Portrait orientation.
```

### 4d. Spine color note
Flat navy #14213D bar. Type in sunshine #FFC93C, one line reading top to bottom in a bold rounded sans: "Tin Whistle Puzzles" small, then the title. Same 0.088 in max type height and 0.08 in edge clearance as Book 1. Keep the fox out of the spine zone.

### 4e. Settings to enter
Same table as 3e. Aspect ratio 3:4. Content type Art or Illustration if offered. Credit cost NOT RETRIEVED, read at Generate button.

### 4f. Redo variants (one change each)
- Redo A (character): change the orange fox to a gray tabby cat in the same detective cap, keeping the treehouse, magnifying glass, tin whistle, palette, style and empty sky as in the source.
- Redo B (light): change the sunny afternoon to a golden sunset with a warm yellow sky shading to orange at the horizon, keeping the treehouse, the fox, the style, the empty sky area and the tomato and navy colors as in the source. Check the sky still has room for the title bar and keeps type contrast.

### 4g. Reject when you eyeball the variations
Letters or numerals on the treehouse, a child's face or hands, two foxes, whistle drawn as a trumpet or a bird, scribbled mark on the sky, detail in the top third or the left 0.25 in strip.

### 4h. Type layout
| Zone | Where | Spec |
|---|---|---|
| Title bar | y 0.375 to 3.9 in, a flat navy #14213D band added in code across the full panel width, with a 0.125 in sunshine edge line | Title in sunshine #FFC93C, rounded bold sans, 2 or 3 lines, cap height 1.1 in or more. This band is what fixes the yellow on teal contrast problem |
| Series line | inside the bar, top, y 0.45 to 0.8 in | cream #FFF4D6, cap height 0.4 in, all caps |
| Subtitle zone | y 3.9 to 4.9 in on the sky, or a second small navy bar | cream on navy bar only (14.6 to 1). Short: "Detective Club Logic Puzzles, Ages 8 to 12" in two lines |
| Author zone | y 10.0 to 10.8 in on a navy strip added in code | cream, cap height 0.45 in |
| Dead zones | same as Book 1 | |

Thumbnail check at 100 x 160 px: navy bar and yellow title give about 10 to 1 contrast and about a 13 px cap height, so it reads even when small. Kids covers sell on color at thumbnail size, the teal, yellow and tomato carry that.

## 5. BOOK 3: Brass Key Puzzles (extra large print sudoku, seniors)

Folder: `data\firefly-prompt-log\kdp-brass-key`.

Mood: calm, trustworthy, easy on the eyes. Buyer needs high contrast and big simple shapes, so the cover is one large object on a quiet field. No numerals in the art, because the model draws numerals wrong (R14), so the sudoku idea is carried by a quilt of simple squares.

### 5a. Hex palette
| Role | Hex | Use |
|---|---|---|
| Deep navy | #12263A | field, spine bar |
| Cream | #FBF3DC | title and author type. 13.9 to 1 on navy |
| White | #FFFFFF | extra-large words if more punch is wanted. 15.4 to 1 on navy |
| Brass | #C9A227 | series line, spine text, key. 6.4 to 1 on navy |

### 5b. FRONT art prompt (3:4)
```prompt
ID: kdp-brasskey-front-v1
KIND: still
ENGINE: nano banana in Firefly
---
Close overhead view of one large antique brass skeleton key resting on a hand-stitched quilt of simple square blocks in navy, cream and gold, with a steaming teacup and a pair of reading glasses beside it. Soft window light from the upper left, warm painterly style with gentle shadows, bold simple shapes and high contrast. The key sits large in the lower two thirds of the frame. The upper third darkens to a smooth even deep navy with plenty of empty room. Portrait orientation.
```

### 5c. BACK art prompt (3:4)
Attach the winning front as reference one.
```prompt
ID: kdp-brasskey-back-v1
KIND: still
ENGINE: nano banana in Firefly
---
Take only the palette and warm painterly style from the first image. A smooth even deep navy field with a soft warm glow from the left fills most of the frame, calm and evenly lit. A narrow border of hand-stitched quilt blocks in navy, cream and gold runs along the bottom edge, with one small brass key resting in the lower corner. Palette of deep navy, cream, gold and brass. Portrait orientation.
```

### 5d. Spine color note
Flat #12263A bar. Type in brass #C9A227 or cream #FBF3DC, one line reading top to bottom, bold serif. Same 0.088 in max height and 0.08 in clearance. Ask for white #FFFFFF if a printed proof looks dim.

### 5e. Settings to enter
Same table as 3e. Aspect ratio 3:4. Content type Photo or Art, Zac picks and logs which (realistic look in the prompt asks for a painterly image, so Art first). Credit cost NOT RETRIEVED, read at Generate button. Realistic detail upscales worst, so check the key edges after the upscale step.

### 5f. Redo variants (one change each)
- Redo A (surface): change the quilt to a polished oak desk with a green banker's lamp glow, keeping the brass key, the teacup, the glasses, the top-third navy, the palette and the light direction as in the source.
- Redo B (view): change the overhead view to an eye-level close-up of the key standing in the foreground with a softly blurred quilt behind it, keeping the colors, the top-third navy and the key size as in the source.

### 5g. Reject when you eyeball the variations
Numerals or lettering on the quilt, key teeth shaped like letters, more than one large key, a hand holding the key, cluttered top third, detail in the left 0.25 in strip.

### 5h. Type layout
| Zone | Where | Spec |
|---|---|---|
| Title | y 0.375 to 4.0 in | cream #FBF3DC or white, bold serif, 2 or 3 lines, cap height 1.2 in or more. "Extra Large Print" is its own line in brass #C9A227 at the same cap height, it is the main sale |
| Series line | y 0.45 to 0.85 in | brass, cap height 0.45 in, all caps spaced |
| Subtitle zone | y 4.0 to 4.9 in at the navy and quilt join | cream, cap height 0.55 in, short ("100 Easy to Hard Sudoku Puzzles") |
| Author zone | y 10.0 to 10.8 in, on the quilt border or a navy strip added in code | cream on navy only |
| Dead zones | same as Book 1 | |

Thumbnail check at 100 x 160 px: cream on navy at 13.9 to 1 and a 1.2 in cap height (about 14 px) is the strongest of the three. The brass key reads as a large clear shape. Audience note (UNVERIFIED): seniors browse on larger screens and in print, but check the 100 x 160 px export anyway.

## 6. Back cover, all three books
| Zone | Where (back panel 8.625 x 11.25 incl. 0.125 in left bleed) | Spec |
|---|---|---|
| Blurb | x 0.5 to 8.125 in, y 1.0 to 7.5 in | Type in cream on the calm field. 14 pt or more for Books 1 and 3 (large print buyers), 12 pt or more for Book 2 |
| Bullet or feature line | y 7.5 to 9.0 in | three short lines |
| Barcode box | x 6.375 to 8.375 in, y 9.675 to 10.875 in | plain white 2 x 1.2 in box added in code, left empty. If the art here is busy, KDP prints the barcode on a white box anyway |
| Dead zones | right 0.25 in at spine fold, left 0.375 in, top, bottom | no type |

The back art prompts keep the middle two thirds as one flat calm field so the blurb needs no extra panel.

## 7. Checks run before this went to Zac
- Character counts and word list: see the run line below in section 8.
- `prompt_lint.py` and `prompt-preflight` run results are on the log line in section 8.
- No prompt contains no, not, without, never, nothing, text, letters, numbers, book, sign, label.
- Every redo changes one thing with a positive keep line (Playbook C1).
- The prompts name no brand, no artist, no franchise, no real person.
- Series names are not trademark-checked. Zac or kdp-director runs USPTO and KDP checks before print (market file said so).

## 8. Log folders and what Zac records (Playbook F)
Folders to create under `D:\WKP\data\firefly-prompt-log\`: `kdp-thistle-and-quill`, `kdp-tin-whistle`, `kdp-brass-key`. Each holds settings.txt per try (from `SETTINGS-TEMPLATE.txt`) and the saved images, new try new filename, never overwrite a kept result.

Run order: front first, pick the winner, then back with the winner as reference. Three failed tries on one panel means redesign it (new composition), not a stronger sentence (R13). Tell graphic-design the results and a LESSONS.md row is added the same turn.

Nine-point check before a front is accepted: identity not needed (no people), place and style match across front and back, light direction the same on both, palette within the hex list, perspective straight, no stray text, the top third really empty, the spine strips really empty. Record pass or fail per point.

## 9. Not verified, say so
- Panel ratio list, maximum resolution, upscale tool and result size.
- Whether Nano Banana honors "empty room" and the flat-color request. UNTESTED.
- Commercial-use status of the partner model for a paid product. NOT VERIFIED.
- The KDP cover template and the previewer were not run. Final wrap assembled and checked in the KDP cover calculator by whoever builds the PDF.
- No credit numbers. Credit cost NOT RETRIEVED for every run.
