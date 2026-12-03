# QA report: Doctor Doom faceless expose package (WWD), 2026-11-30

Checker: qa-director. Ordered by wwd-director. Reports only, nothing edited, nothing posted, spent or generated.
Scratch scripts (mine): D:\WKP\scratch\qa-doom\ (an.py, pc3.py, snd.py, cmp.py, al.py, dx.py).

## VERDICT: FAIL (3 narrow blockers, all quick to fix; everything else passes or is a note)

Checked: docx x7 in D:\WKP Reports\WWD Doom Expose\, md sources in WWD\reports\Doom-Expose-*.md, raw folder USE (69 png) and _spare (32), clips (20 mp4), fact brief, rights note, logs.

## BLOCKERS

**B1. Rights gate is incomplete for what the run sheet actually places. (Gate: wwd-rights before any WWD upload package.)**
- Rights note (md and docx, both written 11:28 today) rates "60 pictures" and calls the set "no HIGH item". The picture set changed after that: USE is now 69 png (9 gap-fill added about 20:50), and the run sheet places 14 spares plus 7 gap-fill pictures (PNG 61, 62, 64, 65, 66, 67, 69) that the rights note never saw. Run sheet Still open item 11 admits "None of these has been rated by wwd-rights". So 21 of 60 placed pictures, and the Captain America 12 cover, What If 22 cover and three Infamous Iron Man interior panels, have no rights line.
- Source URLs ARE recorded for all 101 manifest rows (I checked every row), so this is a rating gap, not a missing-source gap.
- Fix: ask wwd-rights for an addendum (or a rerun) covering the 9 gap-fill pictures and the 14 spares in the run sheet, then fix the rights-note counts (60 to 69, spares 32) and the "panels" count. Rights note also still says picture 32 "fix or swap"; run sheet already leaves it out, so say so.

**B2. Zac-facing run sheet carries internal items. (Zac standing rule 4, "Zac-facing sheets hold only what he acts on"; CLAUDE.md output rules.)**
- D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Edit Run Sheet.docx, "Still open", heading "For wwd-director", items 11 to 14 (rating the spares, attorney question, sound pull folder, "two scratch pulls ... delete was blocked earlier"). That is agent business, not a Zac click. Same lines in the md (lines 568 to 572).
- Also in the docx: item 10 of "Before you start" gives ffmpeg command lines for the loudness and black-tail check. That is method, not a Zac step (QA or media does it after export).
- Asset List docx/md section "Edit run sheet (Script A cut)": a change report ("the run sheet drops 3 pictures and adds 7 newer ones") in a Zac doc. Rule 3 says no change reports.
- Fix: move items 11 to 14 and the ffmpeg commands to an internal notes file, cut the "drops 3 / adds 7" block from the asset list, regenerate both docx.

**B3. Retrieval claim in the Upload Package Idea docx is bigger than what was retrieved. (Honesty rule.)**
- Docx line 3: "Doomsday date checked live today ... (Disney and Marvel pages, Box Office Mojo and IMDbPro agree, no later delay found)." The md's own internal notes say: "Doomsday date checked by web search today, not by opening the Disney page." So the named sources were not opened.
- The date itself is CORRECT. I retrieved it live: Wikipedia Avengers: Doomsday raw page today shows 18 December 2026, and the fact brief records three independent pages (ComicBookMovie 18 Nov, ABC7 23 Nov, Wikipedia). The poster picture shows "12.18.26".
- Fix: reword to what was retrieved ("checked 2026-11-30 against Wikipedia, ComicBookMovie and ABC7 New York"), or open the studio page and then say it.

## CHECKLIST RESULTS

**1. Docx opens and matches md: PASS.**
- All 7 docx open in python-docx, Letter size, Table Grid tables, headings present, Consolas for paths. Scripts A, B, C: every md dialogue line of 6+ words found in the docx (0 missing of 166, 156, 168). Rights docx correctly drops the md "INTERNAL NOTES" section. Upload docx drops its internal notes. Asset List docx was rebuilt 21:08 after the md (21:08), both show 69/32/20.
- No em or en dashes in any docx or md. No backticks in script or rights or upload docx (4 backticks in the run sheet docx, B2 lines 10 and 11 above, around file names, cosmetic). No TODO or FILL IN. Placeholders [TIME], [SPOILER TIME], [VIDEO LINK] in the upload package are intended (video not recorded, labeled in the intro).
- Files sit in D:\WKP Reports\WWD Doom Expose\ with date-first names, md in WWD\reports. slop_check exit 0 on all 7 md (mechanical pass only).

**2. Scripts: PASS (with notes).**
- Spoken words (my own count, tags and directions stripped): A 1,019, B 966, C 923. All inside 900 to 1,200. They match the writing room's counts.
- Voices: A has Winter Wolf verdict-first and short ("The world." "Thanos doesn't matter. That's my whole point.") against KingZ warm and connective ("Honestly? Reed was a know-it-all. I'd have ignored him too."). Distinct. B is KingZ alone, labeled fallback. C is one host as Doom, with cards answering. Handles only: no "Zac" or "Matt" anywhere (grep). Doom lines performed by a host, no AI voice.
- Cue files: every PIC and CLIP named in A, B, C exists (USE, _spare, clips). 0 missing.
- No picture twice within a script: A 56 of 56 unique, B 59 of 59, C 61 of 61. Clips: no clip twice. Clips 02, 17 and the two HIGH cues are not used in any script.
- 7 s: no timestamped gap over 7 s in A or B. C has one 6 s card hold and 2 to 4 s silent holds, none over 7. Run sheet longest picture 7 s, 0 holds over 7 s (regex over every "(N s)").
- Gates: devils-advocate file exists. Writing room two passes logged at logs\script-room.md lines 36 and 37 (pass 1 of 2, pass 2 of 2, with dialogue, originality, clearance, factcheck, structure). Teaser rule: titles are questions, FB and IG posts and description do not state the "one man" verdict (grep: only "Reed Richards" in keywords and one chapter title).
- NOTE N1: loose picture-to-line fit in Script A cues (rights note says decorative pictures weaken fair use more than anything). Examples: Books of Doom #6 Doombot panel on "Then Reed Richards walks in" (dropped in the run sheet), Rise of the Silver Surfer street still on the Boris line (script C), FF 2005 mask close-up on a Zac-voiced aside. The run sheet already improved several. Not a block.

**3. Claims: PASS WITH NOTES.**
Traced 28 factual lines across A, B, C to Doom-Expose-Fact-Brief.md (claim IDs in brackets):
1 FF #5 1962, Lee and Kirby debut [C2]; 2 Annual 2 classmates [C3]; 3 mother in Hell, Victor wants her back [C8, C10]; 4 machine to reach her, Reed warned [C13, C14]; 5 explosion scars him [C13]; 6 Tibet monks forge mask [C13]; 7 Kirby tiny scar, mask as Death [C5]; 8 Byrne mask on before it cooled [C15]; 9 What If #22 1980 alternate timeline [C14]; 10 Secret Wars 2015 Hickman and Ribic [C38]; 11 Doom, Strange, Molecule Man kill Beyonders, power via Molecule Man [C39, C40]; 12 Doom rips out Thanos's skeleton in #8 with Beyonder power [C76]; 13 #9 Molecule Man strips most power, gives it to Reed [C44]; 14 Doom admits Reed would have done better [C44]; 15 Susan as wife, Franklin and Valeria in his family, "first thing" with the power [C43]; 16 Infamous Iron Man Bendis and Maleev 2016 [C46]; 17 face healed, takes Iron Man name [C44, C48]; 18 Wizard and Hood plan to kill him [C48]; 19 admired Ben and Reed, Mephisto in Reed's face, Mephisto staged mother [C48]; 20 OWUD Sorcerer Supreme, United Latveria, war illegal, free healthcare and school [C53]; 21 Scarlet Witch, Pryor, Mordo in leaders' minds, they follow willingly [C53]; 22 heroes help beat Dormammu [C55]; 23 million souls [C56]; 24 armor blows, shards cut Valeria [C56]; 25 Vishanti refuse, Living Tribunal, he pays [C58]; 26 Reed as Scientist Supreme, beaten [C56]; 27 "Doom needs no one. Doom wants no one." Astonishing Tales 8, Comtois, labeled attributed [C10, Q1]; 28 status line, gave his life Nov 2025, returned Captain America June 2026 [C58, C61, "current status line"]. Also Doomsday 18 Dec, Russos, RDJ at Comic-Con 27 July 2024 [C102, C106, C108].

Live spot-checks (my own pulls today, Wikipedia raw via curl, plus ComicBookMovie):
1. Doomsday US date: Avengers: Doomsday raw page shows "December 18, 2026". CONFIRMED. (The Wikipedia text is the one source I fetched; the fact brief adds ABC7 and ComicBookMovie.)
2. RDJ cast as Victor von Doom: Doomsday page lists "Robert Downey Jr. as Victor von Doom / Doctor Doom" (Earth-828). CONFIRMED.
3. Secret Wars 2015 power source: Doom, Strange, Molecule Man confront the Beyonders; scripts say "Beyonders' power ... through Molecule Man", consistent with the page and the brief's warning (C40). CONFIRMED. A and B say "Molecule Man hands that power to Reed", also on the page.
4. Thanos, issue 8: raw text "God Emperor Doom ... gives Thanos a chance to be a Baron. Thanos refuses ... Doom rips out Thanos' skeleton." The scripts say only "rips his skeleton out", no scene dialogue. CONFIRMED, and the scripts obey the brief's do-not-quote rule.
5. One World Under Doom, 9 issues: infobox "issues = 9". CONFIRMED (scripts only say "late in the book" for Valeria, as the brief requires).
6. Fantastic Four #5 1962: Doctor Doom page "The Fantastic Four #5 (cover-dated July 1962; published April 10, 1962)". CONFIRMED.
Extra live checks: FF #10 body swap (Wikipedia cites "The Return of Doctor Doom" for the swap; issue number is not in the fact brief) CONFIRMED by my read. Ben Grimm apartment, Doom eating at a small table, apologizes for the intrusion (Infamous Iron Man page) CONFIRMED. Reed named executor of Doom's will: ComicBookMovie OWUD 9 article says "Reed Richards is now the executor of his will" CONFIRMED. Scarlet Witch entering minds: Wikipedia line says she, Pryor and Mordo enter. CONFIRMED. "Doom was gone seven months" (C): 19 Nov 2025 to 24 June 2026, about 7 months, OK.

Notes:
- N2: "Reed named executor of the will" (A, B, C, the last-ask beat) is NOT in the Fact Brief (the brief lists only "will names Valeria as sole heir", C58). It is true per ComicBookMovie (S20, which the brief cites), but a trace from script to brief fails on that line. The run sheet Still open item 8 and the internal notes flag it as single-source, which is accurate. Ask fact-research to add the line to the brief so the trace closes.
- N3: FF #10 (1963) body swap likewise has no claim ID in the brief (C66 gives the swap without an issue). True per Wikipedia. Add to the brief.
- N4: "Doomsday facts move daily until 18 December" (brief section 16): recheck release date and trailer facts the day the cut locks. Run sheet item 7 already says so.
- N5: Video-library rows used for cards (Brand New Day LhANB5v98ag, Vision Quest 1 and 2 s9tvpaPKDBA, Vision Quest 5 and 6 YWRdI5A_cdw) trace to REFERENCE\VIDEO-LIBRARY.csv, but the rows are marked "Live as of 2026-11-02 pull" (a month old). EP 122 ID is NOT KNOWN and the package correctly says paste the link. Zac confirms the cards before upload.

**4. Run sheet: PASS WITH NOTES.**
- lint_run_sheet.py: RESULT PASS (77 stops, 36 of 73 designed transitions, 2 Cross Dissolves, 10 clips 62.5 s).
- My own path check: 60 USE picture paths, 60 unique, 0 missing, 0 duplicates; 10 clip paths exist; 41 P:\ sound and card paths, 40 exist. The one missing path is `P:\WWD Kit\Cards\End Card - Doctor Doom Expose (MP4).mp4`, disclosed in Still open item 1 and in the asset list.
- Clip budget: 62.5 s trimmed (67.0 untrimmed) inside the rights note advice of 8 to 10 clips, 60 to 75 s. Closest clips: 08 at 1:27 and 06 at 1:46 (19 s apart), no run of the recap pages chained.
- NOTE N6: the 7 gap-fill pictures in the run sheet are not in Script A's cues (56 - 3 + 7 = 60). The run sheet is the better placement, but the script cue list and the run sheet now disagree. The asset list explains it. Zac records from the script, so tell him the run sheet wins on pictures.
- NOTE N7: stop 75, the Doomsday poster with the date line ("12.18.26 IS DOOMSDAY" visible in my frame), sits on "So you tell us", which is not a line about the film. Rights note says keep Doomsday posters on the film line. Disclosed to Zac (Still open 6). Fix by moving it to the Doomsday line at stop 72/73 area or swapping the frame.
- NOTE N8: end card and sound pull folder not built. Both disclosed. Music for sting and outro not licensed or heard; flagged to Zac.

**5. Media: PASS.**
- ffprobe, all 20 clips: video stream only, h264, 1920x1080, no audio stream in any. Durations 6.17 to 8.01 s (sum 136.2 s). Frame rates 23.976 (16), 29.97 (1, clip 14), 24 (2, clips 15 and 16).
- Frames pulled and viewed: 6 clips (01, 06, 10, 13, 15, 18 at 3 s) and 10 pictures (Latveria flag, Doomsday mask poster, Secret Wars 8 Thanos panel, FF 2005 mask close-up, World's Greatest Heroes still, Infamous 12 Mephisto panel, Captain America 12 cover, What If 22 cover, spare 2015 silhouette, spare Books of Doom 6 panel). All sharp, correctly framed, contained not cropped, 1920x1080 (all 101 PNGs are 1920x1080). The SDCC clip shows the venue logo as backdrop (not a title card or studio logo added by Marvel). No black frames in the samples. Loudness and black tail cannot be checked: no export exists yet (NOT AVAILABLE, nothing to measure).

**6. Rights: HIGH items not used: PASS (but see B1).**
- Rights note HIGH items are the two draft cues with no file (First Steps mid-credits clip and the 2005 lab clip). Neither appears in the run sheet, any script, or the clips folder. Clip 17 (First Steps, weak fit) not used. Picture 32 not used. Clip 02 not used. CC credit: only the Latveria flag is placed, and the credit line is in the run sheet and asset list. The three cast photos are not placed, correct.
- Attorney questions (CC BY-SA share-alike, Marvel recap clips) are open and labeled as not decided. Content ID exposure: 6 of the 10 used clips are Marvel recap pages (11, 10, 08, 06, 12, 13), the likeliest to match. The same pages exist as stills. Not a block, Zac's call.

**7. No spend, no posting, nothing generated: PASS.**
- Nothing in the package posts or schedules. Music "generate" is a prompt only. Altered-content box guidance is correct (unticked only if no AI voice, picture or music). Gate log: no marketing-director row for this job on 2026-11-30 in logs\marketing-director.md (grep), although the upload package internal notes say marketing-director assembled it and the agent-runs row exists. NOTE N9: ask marketing-director to log the row.

## Not verified
- Rights risk levels: judgment calls, not tested against Content ID.
- Doomsday release date was verified from Wikipedia raw text and the fact brief's three sources. I did not open Disney or Marvel pages, Box Office Mojo or IMDbPro.
- Frame check covered samples only (6 of 20 clips, 10 of 101 pictures), not every file.
- Packaging: I did not open the docx in Word, only python-docx (structure, text, styles). Print layout not eyeballed.
- Loudness, caption timing, hook timing: no export or recording exists.

## Asset list recheck at end (requested)
At 21:08 the refreshed Asset List md and docx show 69 pictures (covers 27, panels 13, stills 14, promo 6, art 6, cast 3), 32 spares, 20 clips 136.2 s. Matches disk (69 png in USE root, 32 in _spare, 20 mp4). All 74 png and 11 clip names in it exist. OK. The only issue is the change-report paragraph (B2).

## Would Zac be proud to hand this to Matt?
The scripts are strong: a real claim, a protected 62 s counter, honest status line, careful on the contested facts, two voices that sound different. The cut materials are clean and correctly built. What stops me is paperwork a client would see: rights note out of date against the picture set, internal agent items in Zac's run sheet, and one source line that claims more than was opened.
