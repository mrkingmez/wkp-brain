# Etsy Christmas Batch 2026-11-27, internal notes (not for Zac's doc)

## Sources read
- ETSY\CLAUDE.md (line 28: digital-only lock 8/31, no new physical listings; pricing "hold at current levels", no price sheet in it).
- REFERENCE\LOCKS.md: the digital-only lock is NOT in LOCKS.md. It lists only the Etsy cap (expired 2026-11-15). Source of the physical lock is ETSY\CLAUDE.md alone.
- data\etsy-manual-2026-08-20.md: only Etsy manual file, 99 days old. Baseline 23 visits, 0 orders. No sales data for November exists on disk; Zac's "two sales this month" is his word, not verified from any file. Plan is UNGUIDED by fresh data.
- data\etsy-listings-2026-08-20.csv (77 listings): five relevant live listings: Santa Praying at Manger Puzzle $32.95, Nativity Jigsaw Puzzle (Holy Family Manger) $31.95, Nativity Scene Jigsaw Puzzle $30.95, Santa Claus Jigsaw Puzzle $30.95, plus Christmas puzzles. Only ONE digital listing then, F-35 at $5.99. The 8/20 CSV is 99 days old, so the live state may differ.

## Conflict stated plainly
Lock says digital only since 8/31; two puzzle sales happened anyway because the puzzle listings were never taken down. Both are consistent: the lock bars NEW physical listings, not the live ones. Whether to add new Christmas puzzles is the one decision (ETSY-2026-11-27-01).

## Price
$5.99 per digital listing. Basis: the only live digital price on file (F-35, 8/20 CSV). Not verified against current live listings. Anchor/sale pricing is a Kingdom Planners sheet, not applied to WKD. Zac may want to test higher (faith art search range quoted at $5 to $20 in weekly-prep 2026-10-04, third-party) but pricing changes need Zac.

## Cap
Cap lapsed 11/15; ETSY-2026-11-02-01 said re-set when a batch is planned. Zac's task text sets 3 a day, 8 a week. Plan uses 6. How many already listed this week is unknown.

## Prep run today
Reusable script wkd_resize_zip.py, run from scratch\wkd-xmas\run.py. Output: _Print Exports\Christmas\ (new folder), 5 designs, 6 JPGs each, zips tested (testzip None, 6 entries each). Max upscale 4.69x on 16x20 and A3 (known source limit, 1536x1024). Width crop up to 16.7% on 8x10 and 16x20 frames (landscape crop), so Santa's left boot edge and some edge detail trim at those sizes. Christian Shepherd and Guiding Light at Dawn zips from 9/1 verified intact (6 entries). Source PNGs untouched. Old Christmas\Used folder is a mirror copy of root files, not a move.

## Gates
- Copy written by script-room's copywriting desk (one pass). originality, clearance, dialogue-doctor not run (not needed for listings). marketing-director did NOT run: NEEDS MARKETING flag. Judgment half of no-ai-slop owed to main session or marketing-director.
- slop_check.py exit 0 on the md (this session) and on listing-copy.md (script-room's Bash helper). No em dashes (grep 0). Tags 13 each, all 20 chars or fewer, titles under 140, descriptions 150 to 250 words (checked by verify.py, which I did not read).

## Not done or not verified
- 8-image set: not generated. Spec in the harness is written for Kingdom Planners (tabs, cards 1/6/7/8); no WKD photo spec exists. Photo 1 is the art itself; mockups from _Print Exports\Mockups (only P-51 and F-35 exist) not made for these.
- Etsy AI-disclosure wording and the file size and count limits not checked against Etsy live. "Contents tab by tab" does not apply to image files; the file list is enumerated in each description.
- Shepherd's and Guiding Light at Dawn have printed scripture. Psalm 23:1 and John 14:6 wording looks NIV-like; NIV license terms for commercial printed art not checked. Risk note only.
- Christmas shipping cutoff for puzzles not verified.
- Serene Nativity in Stable and Nativity Scene Illumination (both in Used) would be strong digital twins; held for Zac's word since Used means listed.
- Snowy Cathedral Glow rejected (floating sheet music, odd for the buyer). Festive Holiday Wonderland has export but no copy (rank 7).
