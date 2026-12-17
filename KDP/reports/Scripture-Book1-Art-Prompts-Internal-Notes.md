# Scripture Book 1 Art Prompts: internal notes (2026-12-16, graphic-design)

Not for Zac. Beside `Scripture-Book1-Art-Prompts.md`.

## Method
- Method: PROMPTING-PLAYBOOK stages 1 and 6 only (stills, no video). STANDARD.md R1 (positive wording), R4 (observable words), R12 (same wording every prompt), R14 (no text from the model).
- One locked style block (344 characters) repeated word for word after a 150 to 250 character scene sentence. Every prompt is under 460 characters, well inside the 730 limit in STANDARD PANEL facts.
- Panel has no negative box (STANDARD PANEL facts, read by Zac 2026-11-25), so the unwanted list is positive wording in the style block (open margins, one weight, floats in white) plus the eyeball reject list on the sheet.
- No people, faces or hands in any scene. "A person, a face or hands" is on the reject list. Scene 38 is sunbeams over a valley, per kdp-director.
- Lint: prompt_lint.py PASS 41 of 41 (tagged scratch copy, 41 blocks confirmed; first run failed the cover on "no clouds", fixed). prompt-preflight PASS 41 of 41. Both read words only and predict nothing about what Firefly draws.
- slop_check on the Zac sheet: see run line in agent-runs.

## Scene source and reconciliation
- RECONCILED 2026-12-16 (late) to `KDP\research\scripture-book1-page-plan-2026-12-16.md` (fact-research), order from kdp-director. All 40 scene sentences rewritten from the plan's art briefs, subject and focal point each; the plan's "leave out" lists are not in the prompts (negation rule R1, the style block already carries the open-white wording). Style block and cover untouched, word for word.
- Order numbers: the order text said Scripture-08 is Ps 36:5. The plan has Ps 36:5 at scene 22 and scene 8 is Phil 4:7 lighthouse. Followed the plan: 22 = Ps 36:5 clouds over a meadow, 28 = Ps 29:11 cabin in a meadow, 32 = Ps 42:1 deer at a brook. Scene 39 verse is now Ps 65:11 (harvest scene kept). Headings now carry the plan's verse refs.
- Sunrise scenes four to one: 3 snowy pine forest, 8 lighthouse, 37 morning glories, 19 sunrise barn (the only sunrise), 15 bed with crescent moon window, 18 sunflowers, 13 stone bridge, 11 mother hen, 16 rabbit, 17 boulder in meadow, 27 blossom orchard, 2 brook by pasture, 9 one rocking chair, 6 four birds on a fence, 25 empty boat (no sail).
- Test set kept at 01, 05, 20. The plan lightly changed all three (01 staff and fence post, 05 river valley in place of mountains, 20 fruit tree by stream); still one sheep scene, one bird scene, one tree scene, so the test still covers animal, bird, tree.
- Plan verse refs are retrieved text (ebible.org zips, 2026-12-16); the earlier "typed from memory" caveat on headings no longer applies. Printed verse text still comes from the plan, not from these prompts.
- Draft scene 9 shows an empty porch, fine here because the military empty-porch rule applies to patriotic art only. Plan briefs for 38 and 39 say no people, no hands; the prompts omit people words entirely, so the reject list still catches strays.
- Lint: prompt_lint.py PASS 41 of 41, prompt-preflight PASS 41 of 41, slop_check clean on the Zac sheet. Prompt lengths 427 to 454 characters, under the 730 limit. Words only, nothing predicts what Firefly draws.
- Build copies: `D:\WKP\scratch\scripture\` (data.json, make.py, dx.py, lint.md). Docx rebuilt in place from the sheet.

## Unverified (internal, kept off the Zac sheet)
- Output pixel size of Firefly or Nano Banana at 3:4: NOT RETRIEVED from any guide file. The only evidence: Zac's earlier 3:4 cover pictures on disk (`KDP\books\thistle-and-quill\Front-art.png` and back-art.png) measure 896 x 1200. Whether those are the raw panel size or already processed is unknown. If raw, a 3:4 page is about 150 dpi in a 6.0 x 8.0 in box, so the builder upscales about 2x. Line art upscales cleanly, but check line weight at proof.
- Box fit: the contract box is 7.0 x 8.0 in (7:8). A 3:4 picture fit (not cropped) fills the 8.0 in height and is 6.0 in wide, with 0.5 in of white each side. Fine for floating art with white margins. If software-director wants full 7.0 width, a 7:8 ratio is not in our panel notes. Panel ratio list: Zac checks.
- Nano Banana commercial terms: NOT VERIFIED. Adobe's own Firefly image model is the marked commercially safe route (memory\topics\firefly-models.md). Whether Zac's menu lists it: Zac checks.
- Unlimited stills: Zac's statement, not verified by us, no fair-use cap known.
- Whether the style block gets pure black and white from Firefly: UNTESTED. This is why the test set runs first. If gray appears, the one-change retry is to add "Pure black ink only, no gray tones" ... but that is a negation in spirit and unproven; first try a different seed, then change the single word "hand-drawn" to "vector". Record each try in LESSONS.md.
- Cover: UNTESTED. Painterly "soft watercolor" may come out with a texture the builder crops badly, so the title zone is described as an empty smooth sky. Cover ratio 3:4 versus a front 8.5 x 11 plus bleed (0.773): crop about 3 percent of the height.
- Animals are the likely failure: sheep (1, 2), fawn (16), eagle (5), swans (33). Redo these with a new seed before rewording.

## Logs
- Nothing generated, spent or posted. No credits read or quoted.
