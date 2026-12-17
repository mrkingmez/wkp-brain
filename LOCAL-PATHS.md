# LOCAL PATHS
Machine-specific paths only. Decisions go in CLAUDE.md.
Never hardcode a path that appears here into a script.
 
## MACHINE: MAIN DESKTOP (Windows 11)
 
### Core
repo             D:\WKP
scratch          D:\WKP\scratch          (gitignored)
logs             D:\WKP\logs
data             D:\WKP\data             (weekly performance drops)
skills           D:\WKP\.claude\skills
agents           D:\WKP\.claude\agents
user settings    C:\Users\kingz\.claude\settings.json
project settings D:\WKP\.claude\settings.json
 
### WWD
wwd formats      D:\WKP\WWD\formats
wwd source video L:\Winter Wolfs Den review show\
frostcast source L:\Winter Wolfs Den review show\Frost-Cast\
Audio		 L:\Winter Wolfs Den review show\Frost-Cast\Raw Audio

wwd owned assets  P:\  (Zac 2026-10-17: everything he owns. Sounds\Sound FX
                 (Adobe SFX library + loose mp3s), Sounds\Music, Stock Footage
                 (Blood mist, Green Screen), Tools (blood/lava packs, transitions,
                 LUTs, overlays), AE Templets (.mogrt + AE projects). Searchable
                 index: D:\WKP\data\assets\p-drive-index.csv. Not owned = Suno,
                 Firefly or a web search.)

## Writing
MY Writing  L:\03 My writing

## Shattered Empire
shattered empire canon set = D:\The Shaterred Empire Series
                 (folder name is misspelled on disk, use it exactly.)
                 CONFIRMED by Zac 2026-10-06: this is the settled canon set,
                 replaces the L:\ plan and the Drive copies.
                 Contents:
                 - "Edited folder_" = CURRENT edited chapters (1-10 through
                   51-Epilogue, plus Prolouge/Epilogue). Also holds an OLD
                   Master_Character_Annex and Prompt_Master.
                 - "Editing" = editing toolkit + canon docs: Master_Voice_Bible
                   (9/2025, OLD), voice_bible_performance PDF (2/2026),
                   Aether Stone Magic System (10/4/2026, newest copy),
                   Master_Character_Annex_Rebuilt_v0_1, prompts, idioms.
                 - "Manuscript Book 1 The Patient Dark" = .docx/.epub/.pdf,
                   the same book in three formats, not three versions.
                 - "REwrites" = DRAFT 1 location (first draft, 2025 files).
                   Archive, not current.
                 - Root: The_Patience_of_the_Dark_Story_Guide v2.docx
                   (10/5/2026, current, being revised by Zac, the voice
                   bible lives inside the story guide going forward) and the
                   older Story_Guide.docx (7/8/2026), plus loose old
                   chapter/scene files.

## Stellar Dominion (military sci-fi novel, working title confirmed 2026-10-06)
stellar dominion files = D:\Stellar Dominion
                 Zac's call 2026-10-05: the files that matter. Six .docx at
                 the root (Force_Structure, Markup_Capture, Political_Codex,
                 Story_SOP, Tier_One_Teams, TOE; 9/14 to 9/20/2026),
                 "Scan documents" (hand-markup scans as PDFs: Political
                 Codex, Story SOP, Tier One Teams, odd/even pages plus
                 merged MARKUP versions, 9/20), "Claude outputs" (two
                 unreadable_word PNGs), and "Series Documents" (EMPTY as of
                 2026-10-05, Zac 2026-10-06: it is meant for the finalized
                 story documents / world building, which are not done yet).
                 The 9/20 markups are in Scan documents, NOT yet applied to
                 the base docs. These docs still have a long way to go.

## Cyber Security
Cyber Secuirty   D:\WKP-Guides\

## Kingdom Planners
Kingdom Planners D:\05 Kingdom Planners
kingdom planners xlsx files (6 of 7 confirmed) = D:\05 Kingdom Planners\excel\files.zip
kingdom planners products = D:\05 Kingdom Planners\products  (empty as of 2026-09-24)
kingdom planners delivery = D:\05 Kingdom Planners\delivery  (empty as of 2026-09-24)
kingdom planners photos   = D:\05 Kingdom Planners\photos    (empty as of 2026-09-24)
(Corrected 2026-09-24 — the old `D:\Products\05 Kingdom Planners\...` paths do
not exist on this machine, confirmed by direct check. Complete Budget System's
.xlsx is not in the files.zip above or anywhere else found on C:/D:/E:/L: —
see Kingdom-Planners\CLAUDE.md Products table.)

## Transcription (Fiverr side business, 2026-11-13)
transcription venture (repo, SOP, scripts) = D:\WKP\Transcription
transcription jobs (client files, OUTSIDE repo and scratch, never commit) = D:\Transcription Jobs\
                 (_template = new-job template, _no-voiceprints = empty folder so client audio is never matched to WWD voices)
transcription tracker = D:\WKP Reports\Transcription Tracker\Transcription Tracker.xlsx (+ .csv mirror)

## Spark Capture
Spark Capture (Android app scaffold): D:\WKP\spark-capture\

## eBay (ARCHIVED 2026-11-11, Zac: declutter)
eBay archive = D:\WKP\_archive\ebay-2026-11-11  (folder, build file, director, 4 skills, old task rows)
eBay reports archive = D:\WKP Reports\_Archive\eBay
(User env vars EBAY_* are still set on this machine. Zac decides whether to remove them.)

## PAWS
PAWS venture = D:\WKP\PAWS

## Animation (Blender and Unreal)
animation department = D:\WKP\ANIMATION
blender              C:\Blender\5.2.4\blender.exe  (5.2.4 RC, portable x64 zip, OptiX on the RTX 5060)
blender projects     D:\Blender Projects\  (versioned saves, never overwrite)
blender MCP          addon "MCP for Blender" 1.8, localhost:9876, server mcp-for-blender (Claude Code user scope)
unreal engine        D:\Epic\UE_5.8  (5.8.4, installed 2026-10-31)
unreal projects      D:\Unreal Projects
unreal shader cache  D:\UE_DDC  (user env var UE-LocalDataCachePath, set 2026-10-31)
asset license log    D:\WKP\data\assets\animation-asset-log.csv

 
## Tools
python           C:\Users\kingz\AppData\Local\Programs\
                 Python\Python312\python.exe
ffmpeg           C:\Users\kingz\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe (also on PATH; ffprobe same folder)
pc health suite  D:\Tools\PCHealth
openwhispr          %LocalAppData%\Programs\OpenWhispr  (1.11.0, installer D:\Tools\OpenWhispr\)  WORKING 2026-11-03: hotkey Right Alt, tap mode (tap to start, tap to stop, text appears after 2nd tap), local model.
voice studio        D:\Tools\Voice Studio  (v0.7.2, backend\venv, start: python studio.py start)
manimgx            D:\Tools\manimgx  (2026-11-29, MIT. Source commit 1fb4dd73 in src\, installed wheel manimgx 0.1.1 in .venv with Python 3.13 in _python\. Run: D:\Tools\manimgx\.venv\Scripts\manimgx.exe render scene.py. No keys. Report research\ai-video-repos-2026-11-29.md)
huashu-motion      D:\Tools\huashu-motion\src  (commit f4f38bfe, MIT, zero npm deps. Run: node D:\Tools\huashu-motion\src\cli\om.js new <name> --template math-3b1b, then om.js render --silent inside the folder. Not enabled as a skill)
motionmaxxing      D:\Tools\motionmaxxing\src  (commit 8c8ec0f2, Apache-2.0, zero npm deps. Run: set CHROME_PATH to Chrome, node scripts\render.mjs <index.html> <out.mp4>. No ElevenLabs key set)
openfilm           D:\Tools\openfilm\app  (npm openfilm 0.4.1 --ignore-scripts, repo commit c386aeb7 in src\, MIT. Run with OPENFILM_HOME=D:\Tools\openfilm\home OPENFILM_NO_STATS=1 OPENFILM_NO_UPDATE_CHECK=1: node D:\Tools\openfilm\app\node_modules\openfilm\bin\openfilm.mjs render. Chromium sits in %LocalAppData%\ms-playwright. Do not run open, update or sign in)
motion-video-kit   D:\Tools\motion-video-kit\src  (commit e4b1c000, MIT, skill and ffmpeg scripts only, not enabled as a skill)
openmontage        D:\Tools\OpenMontage  (commit 195eab2 audited 2026-11-02, AGPL-3.0, own venv .venv, npm ci --ignore-scripts, NO keys set, no GPU extras; run with D:\Tools\OpenMontage\.venv\Scripts\python.exe)
 
### Deliverables and media
reports/deliverables (ALL, locked 2026-10-05) = D:\WKP Reports\
                 One subfolder per deliverable type, each dated version
                 inside (YYYY-MM-DD - Name.docx). This is the one place
                 Zac looks for any report/guide/prep-batch going
                 forward - see root CLAUDE.md's "Output document format"
                 for the full rule. L:\ below is raw media/source only,
                 not where finished deliverables go anymore.
deliverables - OLD, superseded 2026-10-05 = L:\
                 (still correct for raw WWD source video/media, see WWD
                 section above - just not the deliverables doc location
                 anymore)
Guides/Referance  D:\WKP-Guides 

## WarriorKingDesigns (WKD)
wkd art root (REAL, going forward) = D:\04 New Warrior King Designs\
                 Zac's call 2026-10-03: this is the one real location
                 going forward, E:\ is being retired - see the E:\
                 status note below before removing anything, though.
                 Category subfolders: Christmas, Fantasy, Landscapes,
                 Military, Sci-FI, Sports, Thanksgiving, christian
                 (plus Logo Banner, Milkus, Mockups Christian - not
                 Etsy-line folders, leave alone). "Landscapes" as a
                 real source folder only ever existed here, never
                 under the old E:\ tree. Each category folder may
                 contain a \Used\ subfolder - those designs are
                 already listed, skip them when picking candidates.

wkd art root - RETIRED 2026-10-03 = E:\04 Warrior King Desins\Puzzles\Imagines
                 Zac's call: no longer the real location, D:\ above is.
                 **Fully verified clean before retiring, not just
                 assumed:** diffed every file in E:\ against D:\ across
                 all 4 categories E:\ ever had (christian, Christmas,
                 Fantasy, Military). Military/christian/Christmas were
                 already clean (D:\ had every file plus more). Fantasy
                 had a real gap — 31 files existed ONLY on E:\ (mostly
                 Firefly/ChatGPT generations from Aug 30 2025) — copied
                 into D:\04 New Warrior King Designs\Fantasy\ on
                 2026-10-03, re-diffed after copying, zero files
                 remain E:\-only. Nothing was deleted from E:\ itself
                 in this process, only copied additively; the E:\
                 folder structure still physically exists on disk if
                 anyone ever needs to double-check this again, it's
                 just no longer the path to use or document going
                 forward.
wkd delivery     D:\04 New Warrior King Designs\_Print Exports
                 (confirmed 2026-09-01, expanded 2026-10-03 — pre-existing
                 convention found on disk, not newly invented: one
                 subfolder per design with sized files, plus a
                 same-named .zip at the _Print Exports root. New line
                 batches get their own named subfolder under
                 _Print Exports, e.g. \christian\, \Military\,
                 \Landscapes\, to avoid colliding with older per-design
                 exports already sitting flat at the root. Older
                 root-level flat exports (most Military designs, 3
                 Landscape designs, 2 Christian designs) are PNG, 4
                 sizes, no A4/A3 — an earlier spec version, not
                 current-spec ready. Current spec (set 2026-09-01):
                 8x10/5x7/11x14/16x20/A4/A3, JPG, 300 DPI, in the
                 category subfolder.)
 
## RULES
- Read the section for the machine you are on.
- Scratch goes to the repo scratch folder. Never system Temp.
- Reusable scripts live in the owning skill's scripts\ folder.
- Every notepad or mkdir command must be preceded by its own
  cd /d command in the SAME message. Never assume you're still
  in the folder from a previous step.





## Google Drive mirror (copy ONLY when Zac asks, Zac 2026-11-20)
google drive (Drive for desktop) = N:\My Drive   (mapped as N:)
wwd upload packages mirror = N:\My Drive\01 Warrior King Productions\WWD\Upload Packages\<Movie>\  (docx packages plus a shorts\ subfolder with the finished Shorts videos, covers and captions docx)

## Reference library (2026-11-21)
project board and reference library = D:\WKP\REFERENCE  (PROJECT-BOARD.md, NAMES-AND-SPELLING.md, GLOSSARY.md, LOCKS.md, VIDEO-LIBRARY.md and .csv, README.md; in the repo, read by every agent)

## MACHINE: MAC (checked on this Mac 2026-12-13)
Lighter jobs only (reports, KDP, some ventures). Transcription stays on the main desktop.

### System
macOS            27.0.1 (build 26A434)
chip             Apple M1 (arm64)
free disk        305 GB free of 460 GB on the data volume (31% used, 2026-12-13)

### Core
repo             ~/WKP  (/Users/zachking/WKP)
memory           ~/WKP/memory  (autoMemoryDirectory in ~/.claude/settings.json)
user settings    ~/.claude/settings.json

### Tools
git              /usr/bin/git  (2.30.1, Apple Git-130)
gh               /opt/homebrew/bin/gh  (2.107.0)
claude           ~/.local/bin/claude  (Claude Code 2.1.346)
python3          /usr/bin/python3  (3.8.2, system Python)
ffmpeg           not installed

### Scheduled jobs (Mac)
morning pull     launchd agent com.wkp.morning-pull, 6:00 AM daily (runs on wake if asleep at 6)
                 runs: git pull --ff-only in ~/WKP. Never merges or overwrites: if the Mac has
                 conflicting local changes it stops and logs the error.
                 plist ~/Library/LaunchAgents/com.wkp.morning-pull.plist
                 log   ~/Library/Logs/wkp-morning-pull.log
                 (Zac 2026-12-13. Off: launchctl bootout gui/$(id -u)/com.wkp.morning-pull)

## Comic book page guides (Zac 2026-12-15)
comic page guides = P:\03 Warrior King Publishing\Working Books\Comic Book pannels\
                 Zac: these are the GUIDE for assembling comic pages (layout, panel flow, bubble placement), not final art. Subfolders: 1 (120 blank slanted-panel pages with bubbles, 816x1056), 4BlankComicBook_8.5X11_111p_Bleed (111 blank 8.5x11 pages with bleed, closest to KDP-ready), Big-Blank-Comic-Pages-7759190, City-on-Comic-Page-19663878, Comic-Book-Creator-4088446, Comic-Cover-and-pages-Pop-15935952 (purchased stock packs, LICENSE TERMS NOT CHECKED, do not publish their art), Cover (3 PDFs). The sample page "comic book layout -color- 25.png" has watermarked stock art, layout reference only. Pages are 96 dpi, too small for print, use as layout guides; build final pages at 2550x3300 (8.5x11 at 300 dpi) or the chosen trim.
