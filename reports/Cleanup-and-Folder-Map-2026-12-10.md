# Cleanup and Folder Map 2026-12-10

Moved 265 items, 104.42 GB, to D:\_cleanup-2026-12-10\. Nothing deleted.

- Reports: 66 items, 0.00 GB
- scratch: 113 items, 92.50 GB
- Blender: 5 items, 0.14 GB
- P: kit: 5 items, 0.21 GB
- L: Raw Footage: 12 items, 11.54 GB
- Downloads: 64 items, 0.02 GB

## Space freed (measured)
- C: free before 434.9 GB, after 434.3 GB, change -0.6 GB
- D: free before 2549.3 GB, after 2530.4 GB, change -18.9 GB
- L: free before 1041.7 GB, after 1053.2 GB, change 11.5 GB
- P: free before 2273.2 GB, after 2273.4 GB, change 0.2 GB

## Undo
`Everything moved on 12-10 is now in the Windows Recycle Bin (the holding folder was recycled). To undo: open the Recycle Bin, select the item and choose Restore. UNDO.ps1 no longer exists.`

## Unsure
- D:\WKP\scratch\budget-tracker: scratch copy of personal Budget Tracker work, left alone
- D:\WKP\scratch\mail: email workflow attaches from scratch\mail, left alone
- D:\WKP\scratch\mail2: email workflow attaches from scratch\mail, left alone
- D:\WKP\scratch\voiceprints: name says voiceprints: never-touch list, left alone
- D:\WKP\WWD\opusclip\plan-*.csv (16 old plan files): tracked in git, repo files, left in place
- C:\Users\kingz\Downloads\674882-4419226-KhnZ.pdf: left in place, Zac's call
- C:\Users\kingz\Downloads\932494894_1151162344571390_582458442508250748_n.jpg: modified in last 3 days, left in place
- C:\Users\kingz\Downloads\933843472_5859434374282328_4076211555340430457_n.jpg: modified in last 3 days, left in place
- C:\Users\kingz\Downloads\Audio: left in place, Zac's call
- C:\Users\kingz\Downloads\Claude Builds - Code: left in place, Zac's call
- C:\Users\kingz\Downloads\Claude Builds - Docs and Guides: left in place, Zac's call
- C:\Users\kingz\Downloads\Claude Builds - Skills and Zips: left in place, Zac's call
- C:\Users\kingz\Downloads\DVD Label Art: left in place, Zac's call
- C:\Users\kingz\Downloads\Facebook Saved Pictures: left in place, Zac's call
- C:\Users\kingz\Downloads\Fun Pictures - AI Art: left in place, Zac's call
- C:\Users\kingz\Downloads\Fun Pictures - Photos and Misc: left in place, Zac's call
- C:\Users\kingz\Downloads\Installers: installers (Google Drive setup and node v24 msi): not moved per rule; Google Drive is mounted as N: and node v26.13.0 is installed, so both look safe to delete
- C:\Users\kingz\Downloads\LibreHardwareMonitor: extracted app, may be the CPU temp monitor Zac runs from here
- C:\Users\kingz\Downloads\Other: left in place, Zac's call
- C:\Users\kingz\Downloads\PDFs and Reference: left in place, Zac's call
- C:\Users\kingz\Downloads\Resident Home Community Donation Receipt.pdf: left in place, Zac's call
- C:\Users\kingz\Downloads\THE_BOOTH_Short_Film_Script_v5.pdf: left in place, Zac's call
- C:\Users\kingz\Downloads\Veteran_Vigilante_Story_Bible.docx: left in place, Zac's call
- C:\Users\kingz\Downloads\Videos - Other: left in place, Zac's call
- C:\Users\kingz\Downloads\Videos - Writers Group Recordings: left in place, Zac's call
- C:\Users\kingz\Downloads\WWD Social Post Images: left in place, Zac's call
- C:\Users\kingz\Downloads\files: left in place, Zac's call
- C:\Users\kingz\Downloads\files2: left in place, Zac's call
- C:\Users\kingz\Downloads\frequent_stops_white.pdf: left in place, Zac's call
- C:\Users\kingz\Downloads\images (1).jpg: modified in last 3 days, left in place
- C:\Users\kingz\Downloads\images (2).jpg: modified in last 3 days, left in place
- C:\Users\kingz\Downloads\images10.jpg: modified in last 3 days, left in place
- C:\Users\kingz\Downloads\social-media-skills-main: left in place, Zac's call

## Folder map
| Path | Job | How often | Size | Safe to clean? |
|---|---|---|---|---|
| D:\WKP\Investing\watch-week\ (with crypto\, insider\, snapshots\) | Tasks WKT-Watcher (daily 9:20) and WKT-Crypto-Watcher (daily 9:30), both loop; they write paper trades, decisions.jsonl, scorecard, state.json. Counted run to 12-24. | Daily, loops all day | 48.2 MB (crypto 0.9) | NEVER touch (decisions.jsonl untrack job due 12-18 is Jarvis's) |
| D:\WKP\Investing\shadow-regime\ | Task WKT-Regime-Shadow writes scorecard.md and task-output.log | Daily 6:30 PM | 1.1 MB | NEVER touch |
| D:\WKP\Investing\trend-ledger\ | Task WKT-Trend-Ledger writes trades.csv, flags.csv, state.json, SUMMARY.txt | Every 15 min | under 0.1 MB | NEVER touch |
| D:\WKP\software\ (wkt-alpaca-watcher, wkt-crypto-watcher, wkt-regime-shadow, wkt-trend-ledger, wkt-insider-scanner, cfb-espn-snapshot, kdp-puzzle-books, math-mystery-game, fawn-forest-dashboard, prompt-preflight) | Code the scheduled tasks run, read at every run | Per task | 32.0 MB | NEVER touch (repo) |
| D:\WKP\data\cfb\espn\ | Tasks WKP-ESPN-Snapshot-Wed (3 PM) and -Thu (9 AM) write line_history.json | Twice a week | 1.5 MB (data\cfb) | NEVER touch |
| D:\WKP\data\nfl\ (pbp, players, schedules, stats_player parquet) | Fantasy football data pulls write, ff-simulator and weekly picks read | Weekly in season | 106.8 MB | NEVER touch |
| D:\WKP\data\ (rest: fantasy odds json, weekly-*.md, assets, elevenlabs-guide, firefly guides) | Fantasy odds files written per week, weekly-*.md read by directors | Weekly | 709.5 MB for all of data\ | Old fantasy-wk*-odds json are learning data; leave until Zac says |
| D:\WKP\data\assets\ | media-manager writes media-map.md, p-drive-index.csv (about 27,200 rows), music-catalog; music dept reads first | On change | 4.6 MB | NEVER touch |
| D:\WKP\logs\ (system-check\, daily-rollup.md, agent-runs.md, zac-live\, DECISIONS.md) | Task WKP-System-Check (nightly 11:30 PM) writes system-check\latest.txt and rollup, then git commit; hooks write zac-live | Nightly and per prompt | 7.3 MB (system-check 6.2) | NEVER touch (system check rotates its own logs) |
| D:\WKP Reports\ (one folder per deliverable) | Tasks WKP-Monday-Brief (Mon 5:30 AM) and WKP-Saturday-Wrap (Sat 5:30 AM) write Monday Brief and Saturday Wrap; directors write every other docx | Weekly plus every job | about 72 MB before this pass | Old versions safe to clean (done in part today). Never touch Trading*, Budget*, King Debt*, Household*, Loan* |
| D:\WKP\reports\ and reports\monday\ | md sources of the deliverables, Due-From-Zac list | Per job, Mondays | 0.7 MB | Do not clean (git history, working source) |
| D:\WKP\WWD\opusclip\ (schedule_week.py, plan-*.csv, EPnnn-approved-copy.json, schedule-log\, scheduler\) | Weekly shorts scheduling reads approved-copy json, writes plan csv and schedule-log | Weekly after the FrostCast chain | 0.6 MB | NEVER touch (tracked in git) |
| D:\WKP\WWD\data\ and D:\WKP\WWD\reports\ | Video inventory, post-times, plans read by wwd-director | Per job | WWD\data 0.0 MB | Do not clean |
| L:\Winter Wolfs Den review show\Frost-Cast\ (episode folders, Raw Audio\) | FrostCast chain: transcript .txt saved beside each episode, voiceprint run reads the video | Every Wednesday | 467,319 MB (467 GB) | NEVER touch |
| L:\Winter Wolfs Den review show\Audio\ (podcast Frostcast audio files\, cut documents) | wwd-audio-cut writes the cut doc each episode; sound designers read | Weekly | 23,824 MB | NEVER touch |
| L:\Winter Wolfs Den review show\Raw Footage\<title>\ | Review jobs: raw recordings in, USE pictures, clips, shorts, final export out | Per review | about 1.5 TB across titles (not totalled today) | Raw recordings and final exports never. Prep, Synced, Premiere Ready and USE-extra for live videos moved today |
| L:\Winter Wolfs Den review show\EXPOSE\ | Expose videos (Doom) | Per expose | 4,672 MB | Do not clean |
| L:\Winter Wolfs Den review show\Award Show 2026\ (under Frost-Cast) | Award show winner videos, nominee cards | Through 12-30 | not measured | NEVER touch |
| P:\ (Sounds, Music, Stock Footage, Tools, AE Templets, WWD Kit\) | Owned library. Sound pulls and kit pieces are written to P:\WWD Kit\<Movie>\ per review; run sheets read P:\Sounds and the kit | Per review | WWD Kit about 6.5 GB (sum of subfolders today) | Standing kit pieces (Cards, Stickers, Transitions, Host Tags, Intro) never. Old sound pulls for live videos moved today |
| D:\Transcription Jobs\ and D:\WKP Reports\Transcription Tracker\ | Fiverr job folders (client audio) and tracker xlsx, written by new_job.py and the transcription scripts | Per job, none running | 0.0 MB (template only) | NEVER touch (client files) |
| D:\WKP\KDP\ (books\, covers) written by D:\WKP\software\kdp-puzzle-books\ | Pipeline build_book.py and make_covers.py write interiors and covers | On demand | KDP 35.1 MB | NEVER touch (Zac uploads these) |
| D:\WKP\Fantasy-Football\ and D:\WKP Reports\Fantasy Football\ | LOG.md, picks, simulations; weekly picks docx | Weekly in season | 17.2 MB | Repo folder never; old report docx moved today, Picks and Lineup docs kept (ff-simulator reads the layout) |
| D:\WKP\scratch\mail\ and mail2 | Email attachments copied here for sending | Per email | 20.2 MB (mail) | NEVER touch |
| D:\WKP\scratch\ (everything else) | Working folders for jobs (doom, pj-edit, ian, qa, edge profiles) | Constant | 12,618 MB measured after the pass | Safe to clean when the job is posted |
| D:\WKP\voiceprints\ | Transcriber reads zac.npy, matt.npy, gabby.npy | Every transcription | 0.0 MB | NEVER touch |
| D:\WKP\REFERENCE\ (board, library, locks) | media-manager updates VIDEO-LIBRARY after the chain each Wednesday; every agent reads | Weekly | 0.2 MB | NEVER touch |
| D:\WKP\memory\ and C:\Users\kingz\.claude\projects\D--WKP\memory (junction) | Agent lessons and memory | Per job | 0.7 MB | NEVER touch |
| D:\Blender Projects\, D:\Unreal Projects\, D:\UE_DDC\ | Animation department saves (versioned, never overwrite) | Per job | Blender about 0.3 GB after this pass | Keep every .blend version; frames and .blend1 moved |
| C:\Users\kingz\Downloads\ and D:\Downloads\ | Manual drops only, no automated job reads them | Manual | see Downloads section | See list |
| D:\_cleanup-2026-12-10\ | Holding folder from this pass | One time | see summary | Zac deletes after looking |
