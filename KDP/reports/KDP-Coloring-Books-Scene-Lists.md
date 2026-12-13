# KDP Coloring Books: scene lists and internal notes (2026-12-11, kdp-director)

Internal file. Not for Zac. Scene lists are proposals. Every verse reference must be checked against the WEB text file by a second pass before the book is built (I typed references from memory, not from a retrieved text).

## Book 1, Adult Scripture and Peace: 40 scenes with verse reference
1 Ps 23:1 pasture. 2 Ps 23:2 still water. 3 Ps 46:10 misty lake at dawn. 4 Ps 121:1 hills. 5 Isa 40:31 eagle. 6 Matt 6:26 birds. 7 Matt 6:28 lilies. 8 Phil 4:7 sunrise meadow. 9 John 14:27 quiet porch. 10 Ps 19:1 night sky. 11 Ps 91:4 bird on nest. 12 Prov 3:5 winding path. 13 Isa 41:10 lone tree in field. 14 Matt 11:28 bench under tree. 15 Ps 4:8 moonlit meadow. 16 Ps 37:7 sleeping fawn. 17 Ps 62:1 boulder by stream. 18 Ps 118:24 morning window. 19 Lam 3:22-23 sunrise over farm. 20 Ps 1:3 tree by water. 21 Song 2:12 spring flowers. 22 Ps 8:3 moon and stars. 23 Ps 96:12 forest. 24 Ps 98:8 river bend. 25 Ps 107:29 calm sea after storm. 26 Isa 26:3 garden gate. 27 Rom 15:13 hilltop. 28 Josh 1:9 mountain trail. 29 Ps 27:1 lantern. 30 Ps 28:7 stone wall and wildflowers. 31 Ps 18:2 cliff. 32 Ps 16:11 forest path. 33 Zeph 3:17 swans. 34 Ps 84:3 sparrow house. 35 Isa 55:12 mountains. 36 Col 3:15 table with bread and flowers. 37 Ps 30:5 sunrise lake. 38 Num 6:24-26 open hands and light. 39 Ps 65:9 harvest field. 40 Ps 150:6 birds in flight.

## Book 2, Kids Bible Heroes: 40 scenes
OT (28): Noah and the ark, Noah and the dove, Abraham and the stars, Isaac, Jacob's ladder, Joseph's coat, Joseph and the grain, baby Moses in the basket, Moses at the bush, Moses and the sea, Miriam and her tambourine, Joshua and the wall, Deborah under the palm tree, Gideon's trumpet, Samson, Ruth in the field, Hannah and Samuel, young Samuel, David with sheep, David and the sling, David with harp, Solomon and the baby, Elijah and the ravens, Elisha and the oil, Naaman, Esther's crown, Daniel and the lions, Jonah and the big fish. NT (12): Mary and baby Jesus, shepherds, wise men, boy Jesus in the temple, Jesus and the children, Zacchaeus in the tree, boy with five loaves and two fish, Jesus calms the storm, lost sheep, good Samaritan, Peter walking on water, Dorcas/Tabitha sewing. Check violence level on Samson, David and the sling, Gideon: keep to simple, no blood, no weapons drawn on a body.

## Book 3, Veteran Decompress: 40 scenes
Eagles (8): eagle on a branch, eagle in flight over a ridge, eagle with flag at sunrise, eagle over a lake, two eagles, eagle nest, eagle over pine forest, eagle and mountain peak. Mountains (8). Lakes and rivers (6). Flag scenes (8): flag on a porch, flag over a field, flag on a barn, flag at a small-town main street, flag on a lighthouse, flag on a covered bridge, flag on a boat dock, flag at a country church. Campfire, fishing, dog on a porch, truck on a gravel road, cabin, canoe (6). Skies (4): sunrise, stars, geese, clearing storm. Rule: no insignia of any branch, no battle scenes, no weapons, no names of units. Keep flag accurate (13 stripes, 50 stars).

## Book 4, Kids Bible Animals: 40 scenes
Starter list, about 22 of 40: ark with animals in pairs, giraffes boarding, elephants, lions and lambs, Daniel and the lions, big fish, dove with olive branch, ravens feeding Elijah, Balaam's donkey, sheep and shepherd, lost sheep, camels (wise men), donkey (Mary), oxen at the manger, sparrows, fish and loaves, fox, ants, eagle, horse, goats, bees and honey. Skip scary animals (serpent, locusts, plague frogs). The other 18 are filled at build time from Bible animal verses.

## Rules facts (retrieved 2026-12-11 by market-research, URLs in `KDP\research\coloring-market-2026-12-11.md`)
- AI disclosure: interior AI images must be disclosed (G200672390).
- Coloring books are "Not Generally Low-Content", so they can use the free ISBN (GGE5T76TWKA85DJM). Do NOT tick Low-content.
- Images 300 dpi minimum, below 200 is low resolution (G202169030). No bleed means exact trim and art inside the margins.
- Gray fill 10 percent and line weight 0.75 pt: third-party or search snippet, NOT confirmed on a KDP page. Our cleanup turns art to pure black and white, so gray is moot; check line weight at proof.
- KDP has no health-claim line on the page fetched. The wording rule is safe practice, not a KDP quote.
- Browse paths for coloring books: NOT retrieved, pick from the live KDP list at upload.

## Not retrieved (honesty list)
All competitor data: counts, comps, prices, page counts, trims, reviews, ratings, BSR, cover patterns, review complaints. Routes tried: Chrome extension (blocked on Amazon today), WebFetch (503), WebSearch (no rank data), autocomplete (worked, weak evidence). Not tried because it costs money: Composio Just One API Amazon tools, estimated $0.014 a call. Ranked order is inference.

## Gaps and risks
- Pipeline rejects images (validator.py line 109). A coloring mode and its own validator are needed (image page, 300 dpi, 1-bit, margin check, blank backs, typed text). Reuse: book.py page planning, cover_template.py, make_covers.py, build_book.py, config format. Split the build into small steps (lesson 2026-12-02).
- Art consistency: one style prompt per book, same seed approach, reject any page with gray, tiny details or fused faces and hands. Kids pages need chunky lines.
- Image tools misspell lettering: all words typeset by the builder.
- Free art route not verified: ComfyUI is installed at D:\AI Studio, but no line-art model was checked. Test before asking for Firefly credits.
- Firefly commercial safety of the partner model (Nano Banana) NOT VERIFIED (cover prompts file says so). Adobe's own model may be safer for sold books.
- Public domain is not an exclusive right: other coloring books use the same KJV verses. Our edge is art and layout.
- Price: the $9.99 lock may be above the market for coloring books. Not retrieved. Decision queued.
- Two review gates: listing copy goes through marketing-director and script-room, then slop check, before Zac uploads. Not done yet, no copy written beyond title options.
- No qa-director pass on this plan.
