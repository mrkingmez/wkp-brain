# Doom expose scripts: machine pass 02 (rewrite), 2026-12-01

Counter: D:\WKP\scratch\wc_doom.py (splits at first "---" line, drops comment blocks, ### and --- lines, strips [PIC:]/[CLIP:] tags and KINGZ/WINTER WOLF/DOOM labels, whitespace word count). Scripts not edited.

| Script | Spoken words | PIC tags | CLIP tags | Runtime at 150 wpm | Em dashes | slop_check exit |
|---|---|---|---|---|---|---|
| A Two Hosts | 1174 | 21 | 3 | 7.8 min | 0 | 0 |
| B Solo | 1199 | 21 | 3 | 8.0 min | 0 | 0 |
| C Doom Narrates | 1137 | 21 | 3 | 7.6 min | 0 | 0 |

slop_check hits: none in any file ("clean, mechanical pass only").

Tag count note: raw whole-file grep shows 22 PIC and 4 CLIP per file because header line 4 quotes the tag format ("[PIC: topic, manifest number]"). Body counts are 21 and 3.

## Number verification
- Manifest: rows 1 to 108 all present. Clip scout: IDs 01 to 21 and 23 to 32 (ID 22 does not exist, not cited).
- All three scripts cite the same numbers.
- PIC numbers cited, all exist in the manifest: 1, 85, 6, 14, 104, 108, 79, 81, 29, 25, 99, 92, 65, 30, 3, 46, plus the paired tags 31 and 37 (2005/2015 stills), 100 and 26 (Thanos), 71 and 102 (Galactus), 75 and 96 (Beyonder), 72 and 93 (Molecule Man). Bad numbers: none.
- CLIP numbers cited, all exist in the clip scout: 01, 05, 08. Bad numbers: none.
- Paired tags use "N and M" form (5 tags per file), so a strict "topic, N" parser sees 16 of 21; I checked those 5 by hand.
- Scratch helper: D:\WKP\scratch\doom_verify.py.

Not checked: whether each picture or clip matches the beat it is placed on (numbers only), and the judgment pass.
