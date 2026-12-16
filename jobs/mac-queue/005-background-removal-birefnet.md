STATUS: (blank until done)
# 005 Background removal on the Mac: BiRefNet in ComfyUI on MPS, one test image

## READ FIRST: permission and order
- Scoped exception to the queue README ("No ComfyUI", "no image generation", "do not touch files outside ~/WKP"). This job runs ComfyUI and ONE 0.44 GB model, in `~/AI-Studio` only. It does NOT generate pictures: it cuts the background off a plain drawing. Runs ONLY when Zac's message in this Mac session names job 005 and says yes, for example: "Pull, then do job 005 in jobs/mac-queue. I approve downloading BiRefNet into ~/AI-Studio." If not, run nothing, tell him what to say, stop.
- Job 001 is older and still open. When Zac names 005, do 005 and leave 001 alone.
- Needs job 002 DONE (ComfyUI 0.48.0 at `~/AI-Studio/ComfyUI`, venv `~/AI-Studio/venv`).

## Goal
Run the same BiRefNet test as the PC (ComfyUI's own native nodes, no custom node) on the M1 GPU, on one 256 by 256 test picture, and report seconds, memory and whether the cut-out is correct. The research found BiRefNet on Apple GPUs UNPROVEN (deformable convolution may be missing on MPS), so a clean failure is a valid result.

## Hard limits for this job
- No sudo, spending, sign-ins, keys, accounts, tokens (`env -u HF_TOKEN`).
- Download ONLY `ZhengPeng7/BiRefNet` `model.safetensors` (444,473,596 bytes, 0.44 GB) at the pinned revision. No custom nodes, no ComfyUI Manager. Do not install `trust_remote_code` anything.
- The server listens on 127.0.0.1 only, offline flags, stopped when done.
- Nothing from `~/AI-Studio` goes into `~/WKP`. Repo writes: `jobs/mac-queue/` only. Kill only what this job started, by PID.
- Honesty: every number from a command you ran, anything else NOT VERIFIED.

Shorthand (zsh):
```
T=~/WKP/jobs/mac-queue/tools
PY=~/AI-Studio/venv/bin/python
C=~/AI-Studio/ComfyUI
```
Never bare `python3`. Call `zsh $T/comfy_server.sh start|stop` (no exec bit on Windows-made files).

## Part A: read-only gates. Paste raw output under "Part A"
```
cd ~/WKP && git pull && git status --porcelain
uname -m; sysctl -n hw.memsize; df -h ~
ls -d ~/AI-Studio ~/AI-Studio/venv ~/AI-Studio/ComfyUI 2>&1
git -C $C rev-parse HEAD
head -3 ~/WKP/jobs/mac-queue/002-comfyui-check-and-install.md
lsof -nP -iTCP:8188 -sTCP:LISTEN
$PY $T/mac_guard.py probe
```
Gates (PASS or STOP with the number): 1 arm64. 2 RAM 17179869184 or more. 3 free disk at least 30 GB. 4 `~/AI-Studio/ComfyUI` exists, HEAD is `96489a738aa2b10cf8505d63348543d5d9e0595a`, and line 1 of the 002 file starts `STATUS: DONE`. 5 nothing listening on 8188. 6 git status printed nothing before you start. 7 probe printed three readings, exit 0. 8 brew and the venv python run: `$PY --version` says 3.12.x.
On STOP: RESULT file with Part A and the reason, line 1 `STATUS: STOPPED <date> at Part A, reason`, `git add jobs/mac-queue && git commit -m "Mac job 005 stopped at check" && git push`, tell Zac, finish. All PASS: commit and push the Part A report (`"Mac job 005 check"`) first.

## Part B. Stop at the first failure, copy the exact error into RESULT, mark STOPPED, push, tell Zac.
1. Download, SIZE FIRST 0.44 GB. Official source, pinned revision, saved under the name ComfyUI's own node expects:
```
mkdir -p $C/models/background_removal
env -u HF_TOKEN $PY -c "import os;from huggingface_hub import hf_hub_download as h;h('ZhengPeng7/BiRefNet','model.safetensors',revision='e2bf8e4460fc8fa32bba5ea4d94b3233d367b0e4',local_dir=os.path.expanduser('~/AI-Studio/birefnet-dl'))"
shasum -a 256 ~/AI-Studio/birefnet-dl/model.safetensors
ls -l ~/AI-Studio/birefnet-dl/model.safetensors
```
   sha256 must equal `9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154`, size 444473596. If not, delete only `~/AI-Studio/birefnet-dl`, STOP. If `huggingface_hub` is missing in the ComfyUI venv, STOP and say so (do not install more packages). On a match: `cp ~/AI-Studio/birefnet-dl/model.safetensors $C/models/background_removal/birefnet.safetensors` and `ls -l` it.
2. Test picture and graph:
```
$PY $T/make_testobj.py $C/input/testobj.png
cp $T/birefnet-graph.json ~/AI-Studio/birefnet-graph.json
```
   The graph is the PC's graph: LoadImage testobj.png, LoadBackgroundRemovalModel birefnet.safetensors, RemoveBackground at 1024, saves a mask picture and a cut-out picture.
3. Start the server: `zsh $T/comfy_server.sh start`. Paste its output (seconds to answer, pid) and `curl -s http://127.0.0.1:8188/system_stats` (device should say `mps`). If `curl -s http://127.0.0.1:8188/object_info/LoadBackgroundRemovalModel` does not return the node, STOP: this ComfyUI does not have the native node.
4. Run it through the guard (stops the server by its PID on low memory, thrashing swap, disk under 30 GB, or 5 minutes with no new server log output):
```
$PY $T/mac_guard.py comfy --graph ~/AI-Studio/birefnet-graph.json --server-pid-file ~/AI-Studio/server.pid --log ~/AI-Studio/server.log --stall 300 --disk-min 30 --summary ~/AI-Studio/birefnet-guard-summary.jsonl
```
   It prints `GUARD_SUMMARY` (wall seconds, minimum free memory, peak memory used by vm_stat, max swap, peak server RSS as secondary). PC for comparison: 12 s, mask and alpha cut-out correct.
5. If the result is an error that says an operation is not implemented for MPS (deformable convolution is the expected one): this is ATTEMPT 2 only. `zsh $T/comfy_server.sh stop`, then `zsh $T/comfy_server.sh start fallback` (sets `PYTORCH_ENABLE_MPS_FALLBACK=1`, slower, CPU for the missing op), rerun step 4 once, and log it as a separate attempt. If it still fails, record both errors and STOP. That is a valid result.
6. On success, check the cut-out with the checker (the output name is `test_birefnet_cut_00001_.png`, look in `~/AI-Studio/output/`, `ls` it first):
```
$PY $T/check_cutout.py ~/AI-Studio/output/test_birefnet_cut_00001_.png
```
   Expect size 256 x 256 and PASS (object pixels opaque, corners clear). Report the printed numbers. Also open the mask and cut-out pictures and say in one line what you see; you can read images, so describe the shape, do not claim more.
7. Stop the server: `zsh $T/comfy_server.sh stop` and paste its output (`no listener on 8188`).
8. Disk: `du -sh ~/AI-Studio ~/AI-Studio/birefnet-dl`. You may delete `~/AI-Studio/birefnet-dl` (the copy of the model; the working one stays in ComfyUI) only after the cut-out check.
9. Git check: `git -C ~/WKP status --porcelain` shows only `jobs/mac-queue/` paths and `ls -la ~/WKP | grep -i AI-Studio` prints nothing. If anything else changed, do not commit, tell Zac.

## Output
`jobs/mac-queue/005-background-removal-birefnet-RESULT.md`: Part A raw output and gates; step log with real output; attempts table (attempt, change, outcome, seconds); PC versus Mac line (PC 12 s, Mac measured, memory from GUARD_SUMMARY); the checker output; disk used; NOT VERIFIED (quality on a real photo, edges on hair or fur, larger images, anything not run); "next" line: 006 video experiment needs Zac naming it.

## Done when
RESULT has real output for every step reached, the server is stopped with no listener, git status shows only `jobs/mac-queue/`. Change line 1 to `STATUS: DONE <date>` (or `STATUS: STOPPED <date> at <step>, reason`) plus one line saying what was produced and what could not be verified. Commit and push: `git add jobs/mac-queue && git commit -m "Mac job 005 done" && git push`.

## Do NOT
Download any other model. Install custom nodes. Use sudo. Generate AI pictures. Sign in anywhere. Edit CLAUDE.md, README hard limits, TASKS.md or other ventures' files. Leave the server running.
