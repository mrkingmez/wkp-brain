# Mac job queue

Second machine (Mac, repo at ~/WKP) takes lighter jobs from this folder. Windows PC side (Jarvis) writes the jobs. Mac Claude does them.

## Who can do a job here
Text, planning and light file work only. The Mac has python3.12 and ffmpeg. It has NO Etsy, Fiverr or client files, and no Windows paths (D:\, L:\, P:\ do not exist).

## How it works
1. Pull first: `cd ~/WKP && git pull`.
2. List `jobs/mac-queue/` and take the OLDEST job file (lowest number, filename `NNN-name.md`) that is not marked DONE. A job is DONE when its first line is `STATUS: DONE`. A job with no STATUS line is open.
3. Read the whole job file. It is self-contained. Read only the repo files it names.
4. Do the job. Write results NEXT TO the job file, named `NNN-name-RESULT.md` (extra files use the same `NNN-name-` prefix). Never overwrite the job file's instructions.
5. Mark done: change the job file's first line to `STATUS: DONE <YYYY-MM-DD>` and add under it one line saying what was produced and anything that could not be verified.
6. Commit and push: `git add jobs/mac-queue && git commit -m "Mac job NNN done" && git push`. Pull again before pushing if the push is rejected. On a merge conflict keep both sides and stop, tell Zac. Never reset --hard or delete a folder to clear an error.
7. One job per session unless Zac says otherwise.

## Hard limits (every job)
- No spending: no credits, no paid tools, no paid API calls, no signups.
- No posting: nothing goes to any social platform, store or listing page.
- No uploads: KDP, Etsy, YouTube, anything. Zac uploads KDP books by hand, agents never.
- No image generation, no Firefly, no ComfyUI on the Mac. SCOPED EXCEPTION for the AI Studio jobs 002 to 006 (Zac 2026-12-15): each may use ComfyUI or its own tool only inside `~/AI-Studio`, only when Zac's message in the Mac session names that job number and says yes. Their guards (memory, swap, disk, stall) live in `tools/mac_guard.py`; each job writes a pushed RESULT file and stops on any failed gate.
- Do not touch files outside `~/WKP`. Do not edit CLAUDE.md, TASKS.md, specs or other ventures' files. Only write inside `jobs/mac-queue/` unless the job names another path.
- Honesty rule: never state a number, verse text or fact you did not retrieve. Mark it NOT VERIFIED and say what is missing.
- Writing rule: no em dashes, nothing generic. Public copy is not written here (it goes through the writing room on the PC); jobs here produce internal working files.
- Paths in jobs use forward slashes relative to `~/WKP`.

## Job file shape
```
STATUS: (blank until done)
# NNN title
Goal, Inputs (repo files, relative paths), Steps, Output file name, Done when, Do NOT.
```

## Jobs
| No. | Job | Status |
|---|---|---|
| 001 | KDP coloring book 1 (Adult Scripture) scene list and page plan | open |
| 002 | Mac check (RAM), then ComfyUI only plus one 64 MB upscale test in ~/AI-Studio. Scoped exception to the ComfyUI limit: runs ONLY when Zac names job 002 and says yes in the Mac session. Not the oldest job, so name it. | DONE 2026-12-15 |
| 003 | Voice: Qwen3-TTS on the Mac (own venv, brew sox, device edit to mps), one test line, plain and style. Download 4.52 GB. Same naming rule as 002. | open, held for Zac's yes |
| 004 | Music: ACE-Step 1.5 through the maker's Apple route (MLX DiT and VAE, pinned commit, hand-fetched pinned models), one 10 s clip. Download about 6.3 GB, Part C adds the language model 3.7 GB. | open, held for Zac's yes |
| 005 | Background removal: BiRefNet in ComfyUI on MPS, one test image. Download 0.44 GB. | open, held for Zac's yes |
| 006 | Video EXPERIMENT: Wan 2.2 5B in ComfyUI on the M1, smallest clip first then a short ladder, measured time, memory, frames and disk, hard stop rules. Download 18.15 GB. Expected to be unreliable. | open, held for Zac's yes |

Order: 003, 004, 005 are small, 006 last. Zac names ONE job per Mac session ("say: do job 003"). Jobs 003 to 006 need 002 DONE first.

No job for TRELLIS.2 (picture to 3D): it is CUDA only (maker: NVIDIA GPU, 24 GB, CUDA toolkit), so it will not run on a Mac. It stays on the PC.

Helper files shared by the AI Studio jobs are in `tools/` (mac_guard.py, comfy_server.sh, make_wan_graph.py, ace_gen.py, say_mac.py, frame_stats.py and small helpers). They were written on the Windows PC and syntax-checked there, never run on a Mac; each job runs `mac_guard.py probe` first.
