STATUS: (blank until done)
# 006 Video EXPERIMENT on the Mac: Wan 2.2 5B in ComfyUI on the M1, smallest first

## READ FIRST: permission, honesty, order
- This is an EXPERIMENT and it is expected to fail or look bad. The PC-side research (`research/mac-ai-studio-2026-12-15.md`) says Wan 2.2 on Apple GPUs has open bugs (ComfyUI issues 15793: clips melt into smeared colour from 25 frames on an M4 Pro, 15010: vertical banding, 16573: the uni_pc sampler blows out colours, 11770: an M1 Ultra error), and the model files total 18.15 GB on a 16 GB Mac. Zac knows and wants it tried anyway. A clean failure with measurements is a valid, useful result. Do not tune it into a pass.
- Scoped exception to the queue README ("No ComfyUI", "no image or video generation", "do not touch files outside ~/WKP"): this job runs ComfyUI and generates a few tiny video test clips from a text prompt, in `~/AI-Studio` only. It runs ONLY when Zac's message in this Mac session names job 006 and says yes, for example: "Pull, then do job 006 in jobs/mac-queue. I approve the 18 GB Wan download into ~/AI-Studio and the video experiment." If his message does not say that, run nothing, tell him what to say, stop.
- Job 001 is older and still open. When Zac names 006, do 006 and leave 001 alone. Needs 002 DONE.
- No spending, sign-ins, keys, accounts, tokens (`env -u HF_TOKEN`). The prompt is a stock dark-fantasy scene (no real person). Nothing is published.

## Goal
Measure what the M1 can really do: for each rung of a small ladder record time, peak memory, whether the frames are clean, and disk used. Stop at the first failure or the first unclean result. Report.

## Stop rules (the guard enforces them and kills ONLY the server this job started, by PID)
- STOP immediately on: swap thrashing (swap grows more than 3072 MB in 30 s, or swap used over 12288 MB), free memory under 6 percent (about 1 GB of 16 GB; note this figure counts reclaimable pages, so it is a proxy), a stall of 10 minutes (the server log gets no new output for 600 s; progress lines print each sampling step), or free disk under 60 GB (decimal GB).
- No total time cap. A slow run that keeps printing progress is allowed to finish; record its time.
- Step up to the next rung ONLY IF the previous rung finished, its min free memory stayed 10 percent or more, its max swap stayed under 4096 MB, AND its frames were clean. Otherwise stop the ladder there and report.

## Hard limits
- No sudo. Download ONLY the three Wan files below (18.15 GB) at the pinned revision. No other models, no custom nodes, no GGUF, no ComfyUI Manager.
- Model files live in `~/AI-Studio/ComfyUI/models/...`. NOTHING heavy goes into `~/WKP`. Repo writes: `jobs/mac-queue/` only, and only the RESULT file plus small frame strips (jpg, under about 300 KB each).
- Server on 127.0.0.1 only, offline flags (the helper script does this), stopped after every rung.
- Honesty: every number from a command you ran; "clean" only from frames you looked at; anything else NOT VERIFIED.

Shorthand (zsh):
```
T=~/WKP/jobs/mac-queue/tools
PY=~/AI-Studio/venv/bin/python
C=~/AI-Studio/ComfyUI
```
Never bare `python3`. Call `zsh $T/comfy_server.sh start|stop`.

## Part A: read-only gates. Paste raw output under "Part A"
```
cd ~/WKP && git pull && git status --porcelain
uname -m; sysctl -n hw.memsize; df -h ~
ls -d ~/AI-Studio ~/AI-Studio/venv ~/AI-Studio/ComfyUI 2>&1
git -C $C rev-parse HEAD
head -3 ~/WKP/jobs/mac-queue/002-comfyui-check-and-install.md
lsof -nP -iTCP:8188 -sTCP:LISTEN
ffmpeg -version | head -1
$PY $T/mac_guard.py probe
```
Gates (PASS or STOP with the number): 1 arm64. 2 RAM 17179869184 or more. 3 FREE DISK AT LEAST 60 GB (decimal; the guard's number). 4 ComfyUI present, HEAD `96489a738aa2b10cf8505d63348543d5d9e0595a`, line 1 of the 002 file starts `STATUS: DONE`. 5 nothing on port 8188. 6 git status printed nothing before you start. 7 probe printed three readings, exit 0. 8 ffmpeg runs.
On STOP: RESULT file with Part A and the reason, line 1 `STATUS: STOPPED <date> at Part A, reason`, `git add jobs/mac-queue && git commit -m "Mac job 006 stopped at check" && git push`, tell Zac, finish. All PASS: commit and push the Part A report (`"Mac job 006 check"`) first.

## Part B: download the three files. SIZE FIRST: 18.15 GB total. Stop at the first failure.
Official source `huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged`, pinned revision `5df3a4a3ed0628002308022198249dbbbd045d09` (Apache-2.0). Check free disk before each file (60 GB rule). `curl -C -` resumes if it breaks.
```
R=https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/5df3a4a3ed0628002308022198249dbbbd045d09/split_files
mkdir -p $C/models/diffusion_models $C/models/text_encoders $C/models/vae
curl -L --fail -C - -o $C/models/vae/wan2.2_vae.safetensors $R/vae/wan2.2_vae.safetensors
curl -L --fail -C - -o $C/models/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors $R/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors
curl -L --fail -C - -o $C/models/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors $R/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors
cd $C/models && shasum -a 256 vae/wan2.2_vae.safetensors text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors diffusion_models/wan2.2_ti2v_5B_fp16.safetensors
ls -l vae/wan2.2_vae.safetensors text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors diffusion_models/wan2.2_ti2v_5B_fp16.safetensors
```
Must equal (sha256, bytes):
- `wan2.2_vae.safetensors` e40321bd36b9709991dae2530eb4ac303dd168276980d3e9bc4b6e2b75fed156, 1409400960
- `umt5_xxl_fp8_e4m3fn_scaled.safetensors` c3355d30191f1f066b26d93fba017ae9809dce6c627dda5f6a66eaa651204f68, 6735906897
- `wan2.2_ti2v_5B_fp16.safetensors` 456f901338bd9eadbded3828b819109a9b68e8a525ca5cf8d0049a69fcfeca1e, 9999658848

Any mismatch: delete only that one file, STOP. Safetensors files carry no code; no AV scan is possible over 2 GB, the hash match is the check (the same basis as the PC). Paste `df -h ~` and `du -sh ~/AI-Studio` after the downloads.

## Part C: the ladder. One change per rung. Fresh server per rung so each peak is clean.
0. Read the real size rules from the running node before choosing sizes: `zsh $T/comfy_server.sh start`, then `curl -s http://127.0.0.1:8188/object_info/Wan22ImageToVideoLatent | $PY -m json.tool | head -60`. Note the `step` of width, height and length. Then `zsh $T/comfy_server.sh stop`. If the width or height step is 32 (expected), 272 is NOT valid: use 288. If the step is 16, 480 by 272 is valid and is rung 1's size. Write what you read.
1. The ladder (all text-to-video, the assassin-on-castle-wall prompt in `$T/wan-prompt.txt`, 20 steps, cfg 5, euler sampler, 24 fps, seed 1234; euler instead of the PC's uni_pc because of issue 16573; that is the one deliberate change from the PC settings):

| Rung | Size | Frames | VAE decode |
|---|---|---|---|
| R1 | smallest valid from step 0 (480x272 or 480x288) | 17 | plain |
| R2 | same | 25 (seven latent frames, where issue 15793 began to melt) | plain |
| R3 | 640x384 | 25 | tiled |
| R4 | 832x480 | 25 | tiled |
| R5 | 832x480 | 49 | tiled (only if R4 clean, finished in under 10 minutes, min free memory 15 percent or more) |

2. For each rung, in order, with N the rung number, W H F its size and frames (add `tiled` as the last argument of the make step for R3 to R5):
```
$PY $T/make_wan_graph.py ~/AI-Studio/wan-RN.json W H F 1234 wanmac/RN $T/wan-prompt.txt
zsh $T/comfy_server.sh start
$PY $T/mac_guard.py comfy --graph ~/AI-Studio/wan-RN.json --server-pid-file ~/AI-Studio/server.pid --log ~/AI-Studio/server.log --stall 600 --disk-min 60 --summary ~/AI-Studio/wan-guard-summary.jsonl
zsh $T/comfy_server.sh stop
```
   Keep a copy of the run's `server.log` as `~/AI-Studio/server-RN.log` before the next start (it is overwritten).
   If the helper reports REJECTED, an execution error, a trip or a stall: copy the exact message into RESULT. If the error names an unsupported MPS operation or a float8 type, that is the finding: record it, do not add flags, STOP the ladder (one retry is allowed only with `zsh $T/comfy_server.sh start fallback`, logged as its own attempt).
3. For each rung that finished, find the mp4 (`ls -t ~/AI-Studio/output/wanmac/ | head`) and measure it:
```
$PY $T/frame_stats.py ~/AI-Studio/output/wanmac/<file>.mp4 ~/WKP/jobs/mac-queue/006-strip-RN.jpg
```
   Open `006-strip-RN.jpg` with your image viewer tool and describe in two plain sentences what you see: is there a hooded figure on a stone wall, do colours and shapes hold from the first to the last frame, any smeared colour, vertical banding, blown-out colour, flicker. Say CLEAN, SOFT (blurry but stable) or BROKEN (melting, banding or smeared). The saturation proxy line in the script is a hint only. If the strip is over 300 KB, re-save it smaller with ffmpeg `-q:v 8`.
4. After each rung record: wall seconds, GUARD_SUMMARY fields (peak memory used from vm_stat active + wired + compressed, min free memory percent, max swap MB, peak server RSS as a secondary number, min free disk), `ls -l` size of the mp4, ffprobe frame count and size, `du -sh ~/AI-Studio`, `df -h ~`. PC for comparison: 480x288, 25 frames, 4 steps, 212 s total including model load, 7.6 GB card peak. The PC test used 4 steps, this ladder uses 20, so also report Mac seconds per sampling step from the progress lines.
5. Apply the stop rules and the step-up rule after each rung. When you stop, say which rule stopped you.

## Final checks (always)
- `zsh $T/comfy_server.sh stop` prints `no listener on 8188`. `ps aux | grep -i "main.py" | grep -v grep` shows nothing from this job.
- `du -sh ~/AI-Studio ~/AI-Studio/ComfyUI/models`.
- `git -C ~/WKP status --porcelain` shows only `jobs/mac-queue/` paths (RESULT, strips) and `ls -la ~/WKP | grep -i AI-Studio` prints nothing, and no file in `jobs/mac-queue/` is over 1 MB (`find ~/WKP/jobs/mac-queue -size +1M`). If anything else changed, do not commit, tell Zac.

## Output
`jobs/mac-queue/006-video-experiment-wan-RESULT.md`, plain markdown: Part A raw output and gates; Part B hashes and sizes; the real `step` values read in Part C step 0; a results table, one row per rung reached (rung, size, frames, seconds, seconds per sampling step, peak memory used GB, min free memory percent, max swap MB, mp4 size, verdict CLEAN/SOFT/BROKEN, one-line description, strip file name, disk used); which stop rule ended the ladder; the exact error text for any failure; an honest bottom line for Zac in three plain sentences (can the M1 make usable clips at all, what is the largest clean size and length measured, what that means for using the Mac for video); NOT VERIFIED list (motion quality beyond the strips, anything above the largest rung, other samplers, quantized GGUF files); "next idea if Zac wants one more try": a single change such as `--lowvram`, a GGUF copy of the model (needs his yes), or leaving video on the PC.

## Done when
RESULT has real output for every step reached, the server is stopped with no listener, git status shows only `jobs/mac-queue/`. Change line 1 to `STATUS: DONE <date>` (or `STATUS: STOPPED <date> at <step>, reason`; a ladder that stops on a stop rule is DONE) plus one line saying what was produced and what could not be verified. Commit and push: `git add jobs/mac-queue && git commit -m "Mac job 006 done" && git push`.

## Do NOT
Download any other model or node. Use sudo. Raise or remove a guard to get a bigger clip. Change the sampler back to uni_pc. Put any model, video or large file in `~/WKP`. Generate anything of a real person. Sign in anywhere. Edit CLAUDE.md, README hard limits, TASKS.md or other ventures' files. Leave the server running.
