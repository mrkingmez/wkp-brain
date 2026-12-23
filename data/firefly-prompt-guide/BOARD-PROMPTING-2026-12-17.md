# Labeled character boards in Nano Banana (Gemini image models), research 2026-12-17

Requested by ai-filmmaker for the FrostCast cold open rework. Researcher: ai-video-prompt-researcher. Nothing generated, spent or signed up. Nothing in STANDARD.md or LESSONS.md was changed or softened. No conflicts with a CONFIRMED, PROVEN or SOURCED rule were found (see Conflicts).

Tags: MAKER-DOCUMENTED (a maker's page), COMMUNITY (third-party blogs, vendor marketing, treat as weak), UNTESTED (our own run not yet done, includes my reasoning), SEEN (looked at in the four example boards on disk).

## Sources read (all read 2026-12-17)
| Id | URL | How much read |
|---|---|---|
| N1 | https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ (Google, Nano Banana Pro tips) | full page text |
| N2 | https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana (Google Cloud, page text dated 8 Dec 2026, titled for "Nano Banana 3") | full text, images not viewed |
| N3 | https://dev.to/googleai/nano-banana-pro-prompting-guide-strategies-1h9n (Google AI dev community post) | full text |
| N4 | https://aistudio.google.com/docs/image-generation (Gemini API docs) | first 100,000 of 356,984 characters. Character consistency and best-practice sections NOT read |
| N5 | https://helpx.adobe.com/firefly/web/work-with-images/generate-images/generate-images-using-gemini.html | BLOCKED 403. Only search snippets seen (Gemini 2.5 Nano Banana, Gemini 3 Nano Banana Pro, Gemini 3.1 Nano Banana 2 listed in Firefly; reference images section takes one or more files) |
| N6 | https://invideo.io/faq/how-do-you-create-a-character-reference-sheet-using-nano/ (vendor FAQ) | full page |
| N7 | https://invideo.io/faq/how-do-you-create-a-multi-angle-character-turnaround/ (vendor FAQ) | full page |
| N8 | https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency (API host docs) | full guide |
| N9 | https://selfielabstudio.com/blog/nano-banana-pro-ultimate-character-sheet-prompts-20260309 (blog, unverified stats) | full page |
| N10 | https://towardsdatascience.com/generating-consistent-imagery-with-gemini/ | BLOCKED 403, search snippet only |
| N11 | Search snippets only (pages not opened): higgsfield.ai help center and blog, morphic.com Nano Banana 3 hex article, prompts.chat fantasy collection, Morphed fashion guide, nerdbot, eWeek | snippets only |
| E1 to E4 | The four example boards in `L:\Winter Wolfs Den review show\New opening short\` | viewed as images (layout only, faces not described) |

Model name caution: Adobe's help snippet lists Nano Banana, Nano Banana Pro and Nano Banana 2 in Firefly. N2 is written for "Nano Banana 3" and I could not confirm Firefly offers it. Zac reads the exact model name off the panel before the first run and writes it in settings.txt. Every finding below may differ by version.

## 1. Two-pass versus single-pass
- MAKER-DOCUMENTED (N2): "From one approved 50mm anchor portrait, shift focal length ... or restyle the medium ... while keeping likeness and wardrobe locked." Google's own guide frames one approved anchor portrait as the base for later variations. It does not mention character sheets.
- MAKER-DOCUMENTED (N2): "Label reference images by role, and what not to copy. Separate talent, palette, props, and location into clear numbered roles so unwanted backgrounds or lighting don't bleed in." Same idea in N1: "When using uploaded images, clearly define the role of each."
- MAKER-DOCUMENTED (N3): "Keep the person's facial features exactly the same as Image 1." (Google AI post, identity locking, up to 14 reference images, 6 high fidelity via API. Firefly panel limit stays 3 per STANDARD.)
- COMMUNITY (N6, N7, vendor FAQ): two passes. Pass 1 a head-and-shoulders portrait, pick one of four. Pass 2 the sheet with the portrait as reference. Panels: front, 3/4, side, back, plus a face close-up and a mid-angle shot. Budget about five tries per character. Hold props out of the hands in the turnaround (held props drift between angles), make props separate references, make a separate sheet when costume changes. Fix a wrong sheet panel rather than re-rolling.
- COMMUNITY (N8): "identity lives in the face and hair, not the clothing", and views the references do not show may not carry over, so add a reference for every angle you will show.
- COMMUNITY (N11 snippet, Higgsfield blog): Higgsfield recommends its own Soul ID for series identity and says Nano Banana Pro struggles over a long run. Marketing, not tested. Not usable here (spend, signup).
- No maker page says two-pass beats one-pass for real-person likeness. Verdict: two-pass is the consistent community and Google-anchor-portrait method, direct comparison for a real face on our account is UNTESTED.
- UNTESTED: image one = approved master portrait of the stylised character, image two = one clean face photo of the real person (role stated), image three kept free for a costume or palette reference.

## 2. Short labels
- MAKER-DOCUMENTED (N1): "Clearly state what text should appear and how it should look." and the caution "Rendering small text, fine details, and producing accurate spellings may not work perfectly."
- MAKER-DOCUMENTED (N3): "Clearly specify the text you want in quotes." N2: "Quote each copy block separately with its role (headline, stat, CTA)", and on packaging "quote exact short strings for each panel" because unspecified small text invites filler copy. N2: "high" thinking level for dense text and complex layouts (API setting, not in the Firefly panel as far as we know).
- COMMUNITY (a Towards Data Science snippet, N10, page blocked): worked example `caption the image "ROBOT CHARACTER SHEET" ... caption the views "FRONT VIEW" and "BACK VIEW"`. Shows the pattern, not a reliability number.
- SEEN (E1 to E4): in the four example boards the big titles and the one-word panel labels (STAND, SIT, FRONT, 3/4, SIDE, BACK, NEUTRAL, SMILE) are clean. Small paragraph text (OUTFIT, FEATURES) is tiny and was only readable in the larger boards. We do not know which tool made them.
- No source gives a number of labels or characters before garbling. Anything stated here is UNTESTED.
- UNTESTED recommended phrasing: name each panel and quote its label, for example `Top left panel labeled "FRONT". Next panel labeled "3/4".` Capitals, one or two words, one title. Keep the board title and 4 to 8 one-word labels as the whole text load. Skip profile paragraphs on the image (Name, Outfit lines go in the docx).
- UNTESTED fallback: ask for the same board with blank label plates, then add words in Adobe Express or Photoshop. This is already our R14 rule (PROVEN for logos), and the Assumptions Board uses it.

## 3. Hex palette swatches
- MAKER-DOCUMENTED (N2): "Apply HEX colors (such as #1626C7)." and "Replace vague adjectives ("brand red") with HEX values." Google says hex values can be given in prompts. N3 does not mention hex.
- COMMUNITY (N11 snippet, morphic.com about "Nano Banana 3", not opened): exact hex match works on flat artwork but not on lit 3D surfaces. Treat with caution.
- SEEN (E1, E3, E4): swatches rendered with printed hex captions. In E1 one caption is garbled ("#B&16E2F" instead of a clean six-character code) while the others read clean. So printed hex captions can fail, even on a good board. The swatch colours themselves looked right for the palette, but whether they match any stated hex was not measured.
- UNTESTED recommendation: draw swatches from the hex codes stated in the prompt (colour names plus hex, for example "weathered stone grey #6B6F72"), leave the swatches unlabeled or label only with a word (FIRELIGHT, ICE), keep the real hex list in a separate doc. Fits R14.
- Prompt budget: six hex codes cost about 50 characters each with a name. Count against the 730 limit, or drop the palette panel from the board and make a separate palette strip.

## 4. Panel layout, drift, separate sheets
- COMMUNITY (N6, N7): one sheet is 6 panels (4 turnaround angles, face close-up, mid-angle). Source for "faces drift above N panels": none found.
- COMMUNITY (N9, unverified stats): 4 to 6 expressions per sheet, expressions in a grid. Treat as soft.
- COMMUNITY (N7, N6): separate sheets per costume or beat, props out of hands.
- SEEN (E1 to E4): the example boards carry 5 to 6 themed panels with about 4 to 5 small frames each, 20 to 30 small figures on one 3:4 canvas, one hero image. These are likely what the user wants copied. Whether Nano Banana at the Firefly resolution holds one face across 25 small figures is UNTESTED. Resolution in Firefly Nano Banana Pro/2: a snippet says the dropdown offers 1K and 2K (N5 snippet, page blocked), which is low for 25 small faces.
- No maker page limits prompt length for Firefly. Our limit is the panel box, about 730 characters (STANDARD PANEL facts). Seven or eight labeled panels with quoted labels will not fit in 730 characters along with the likeness and style wording.
- UNTESTED recommended split (my reasoning, based on the 730 limit and 3-reference limit, not a source): Board A turnaround (FRONT, 3/4, SIDE, BACK, 4 panels, props out of hands). Board B expressions and costume details (NEUTRAL, plus 3 or 4 expressions, a close-up of fur, leather, metal). Board C pose board (STAND, WALK, FIGHT STANCE, KNEEL and so on). Board D palette strip or VFX board separately. Each board takes the master portrait as image one. Cost: more generations. Benefit: fewer faces per canvas and room for labels in the prompt.
- Alternative UNTESTED: one master-quality still of the full board layout is composed in Express or Photoshop from the separate boards, with labels added there.

## 5. Prestige high fantasy look
No source tests this for Nano Banana. Everything marked UNTESTED unless noted.
- COMMUNITY (N11 snippets): a fabric-first approach helps ("describe fabric before style", Morphed guide, 35 prompts), plus naming material and wear: "distressed heavy brown wool cloak with frayed edges", "worn leather, dark practical fabric, metal buckles". Prompt galleries use "weathered, dusty, frayed, stained". The search found nothing that explicitly steers away from the Renaissance Faire look.
- MAKER-DOCUMENTED (N2): positive framing ("empty cobblestone street" not "no cars"), name every light source ("lit only by the amber lamp"), and name film and lens ("Shot on a medium-format 6x7 film camera, 105mm lens, warm 400-speed color negative film"). N2 also says "Describe concrete skin texture (fine lines, pores, natural freckles, prominent film texture)." This supports R1 and a camera-and-film sentence. Whether "35 mm film" lens wording changes the costume feel is UNTESTED.
- UNTESTED word risk list (my reasoning, no source): likely costume-party triggers are tunic, tabard, tankard, goblet, banquet, jester, tavern, crown, torches, bright green, velvet, jewel-toned, "medieval", "knight", "fantasy", "ornate", "flowing". Reason: they are the most common words in costume photos and prop-shop listings.
- UNTESTED grounded replacements (all positive): "heavy undyed wool coat", "hand-stitched leather jerkin", "oiled leather belt with a plain iron buckle", "fur-lined collar", "dark grey wool cloak, frayed hem", "chainmail under a worn gambeson", "scuffed leather boots", "dull blackened steel", "snow on the shoulders", "breath fogging in cold air", "a single fire in a stone hearth", "grey stone walls, wet from mist", "candlelight and firelight as the only light", "muted palette of slate, charcoal and brown with one ember orange accent", "shot on 35 mm film, shallow depth of field, fine grain". Names of real shows, actors and franchises stay out (R, user rule).
- Method note: use one change per run (R13). Test A: base prompt with grounded words. Test B: the same with one suspected word added, to see which one triggers the look. Each test costs a generation, Zac reads the credit readout.

## 6. Stylising a real person without losing the face
- MAKER-DOCUMENTED (N3): the identity-locking pattern, "Keep the person's facial features exactly the same as Image 1." with the role of each image stated (N1, N2).
- MAKER-DOCUMENTED (N1): "While usually reliable, character consistency across edits may vary." Our STANDARD already says to verify.
- COMMUNITY (N8): the reference carries identity, the prompt carries everything else, so the more the reference does, the more the prompt can change. Clothing does not carry identity (it can be changed freely).
- COMMUNITY (search snippets from prompts.chat and similar, not opened): fantasy costume transformations end with a line like "Keep the face identical." Example costumes: elf with tiara, sorceress. One template adds anti-drift language (no change to ethnicity, no random face, no anime stylization) which would break our R1 if copied, so rephrase positively: "photographic realism, the same face, age and skin tone as image one".
- COMMUNITY (N8): if a new view (side, back) is needed, supply a reference for it, since missing angles may not carry over.
- UNTESTED recommended pattern, three stages: (1) a plain portrait of the real person in the fantasy costume, face photo as image one, two-line edit prompt (change: costume and setting, keep: face, hair, age, skin tone). (2) Check against the nine-point list (B10). (3) That portrait becomes the master for all boards.
- UNTESTED: put the costume and material words after the likeness sentence, short, so the face sentence is first in the prompt box.
- Commercial safety and likeness policy of partner models in Firefly: NOT VERIFIED (N5 blocked). Real people's likeness: only the user and two friends who agreed, own photos.

## Conflicts
- None with CONFIRMED, PROVEN or SOURCED rules. Two soft tensions, both resolved in favour of the rule:
  - N2 allows exclusions like "no logos, no extra text". Our R1 says positive only and the panel has no negative box. Keep R1; write "a plain border" style positive wording.
  - Community fantasy collections use anti-drift negatives. R1 stands.
- Vendor claims (95 percent consistency, cost per lock) are unverified marketing and are not used.

## Could not read
- Adobe Firefly help page for Gemini images (403), so Firefly's real resolution and reference limits are from a snippet only.
- Towards Data Science consistent-imagery article (403).
- Gemini API doc: 256,984 of 356,984 characters unread (consistency and best-practice sections probably there).
- Higgsfield character sheet workflow: no page opened (search only).
- morphic.com hex article (about "Nano Banana 3"): snippet only.
- No page read gave any label-count or panel-count limit.

## RECOMMENDED METHOD (all steps UNTESTED as a chain)
1. Read the model name off the Firefly panel and record it, and note the resolution options.
2. Stage 1: make one master portrait per person, face photo as image one, two-line edit (change costume and setting, keep face, hair, age, skin tone), grounded cinematic wording, no real show or actor names.
3. Run the nine-point check (B10) and pick one master per person, then lock it.
4. Stage 2: one board per sheet type (turnaround, expressions and costume details, pose, VFX), master as image one, face photo as image two, role of each stated in the prompt.
5. Keep each board to 4 to 6 panels, props out of the hands for the turnaround.
6. Quote every label, capitals, one or two words, board title as one quoted string, panel names assigned to named positions.
7. Leave long profile text and hex captions off the image, keep them in the docx.
8. Draw swatches from stated hex codes and name the colours, leave swatches unlabeled.
9. Add blank label plates on the fallback prompt, then put words in Adobe Express or Photoshop if any label garbles after one redo (R13).
10. One change per retry, record seed and credit readout, log every result in LESSONS.md.

## STAYS UNTESTED
- Two-pass versus single-pass likeness on a real face in Firefly Nano Banana.
- Label count and length limit, whether capitals help, quoted label phrasing.
- Hex swatch accuracy, whether a hex caption garbles at 1K or 2K.
- Faces per canvas before drift, 25 small figures on one board.
- Splitting turnaround and expression sheets versus combined.
- Every costume-party trigger word and every grounded replacement.
- The 730-character box holding a board prompt with all labels.
- Same seed on a redo.
- Whether Firefly offers Nano Banana 3 and whether partner-model likeness rules apply.
