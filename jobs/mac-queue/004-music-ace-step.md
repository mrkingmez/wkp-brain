STATUS: STOPPED 2026-12-16 at step 7, DiT load pushed this 16 GB Mac into swap (guard tripped twice); no clip.
Installed and hash-verified ACE-Step 1.5 plus all four model folders in ~/AI-Studio; server needs acestep-5Hz-lm-1.7B even with LM off. See RESULT.
# 004 Music on the Mac: ACE-Step 1.5, one 10 second clip

## READ FIRST: permission and order
- Scoped exception to the queue README ("No ComfyUI", "do not touch files outside ~/WKP"), same as job 002. Runs ONLY when Zac's message in this Mac session names job 004 and says yes, for example: "Pull, then do job 004 in jobs/mac-queue. I approve installing ACE-Step in ~/AI-Studio." If his message does not say that, run nothing, tell him what to say, stop.
- Job 001 is older and still open. When Zac names 004, do 004 and leave 001 alone.
- Sources: `research/mac-ai-studio-2026-12-15.md` and the maker's repo read at the pinned commit on 2026-12-15 by the PC side.

## What the maker's Mac route really is (read on the PC at the pinned commit)
The maker's macOS scripts set `ACESTEP_LM_BACKEND=mlx`. That only covers the optional 5Hz language model (LM). The diffusion model (DiT) and the audio decoder (VAE) have their OWN native MLX code (`acestep/models/mlx/`, started by `mlx_dit_init.py` and `mlx_vae_init.py` when the device is `mps`), on by default, and the server log prints `MLX DiT: Active (native MLX)` and `MLX VAE: Active (native MLX)` or `Unavailable (PyTorch fallback)`. So Part B (LM off) already runs the real Mac path for the music itself. Part C adds the LM through MLX. If the log says "Unavailable (PyTorch fallback)", write that plainly: it then ran on PyTorch MPS, not MLX. The ComfyUI route (the PC's 10 GB all-in-one file on MPS) is the fallback for comparison only, not part of this job.

## Goal
Install the maker's ACE-Step server on the Mac in `~/AI-Studio`, make one 10 second instrumental clip with the same brief as the PC test, report real seconds and memory.

## Hard limits for this job
- No sudo (stop if a password is asked). No spending, sign-ins, keys, accounts, tokens (`env -u HF_TOKEN` for downloads).
- Install only inside `~/AI-Studio`, plus `brew install uv`. Never touch system Python. Nothing from `~/AI-Studio` goes into `~/WKP`. Repo writes: `jobs/mac-queue/` only.
- DO NOT use `start_api_server_macos.sh` or `start_gradio_ui_macos.sh`: they run a git update check that can pull past the pinned commit and wait on an interactive question. Do not use `curl | sh` installers. Do not use the maker's "macOS portable package" zip (no published hash).
- The server listens on 127.0.0.1 only. No API key is needed or set. The server must be started with `HF_HUB_OFFLINE=1` so a missing file fails loudly instead of downloading silently. If the log shows `[Model Download]` followed by anything but "already exists", STOP and name the file it wanted.
- Honesty: every number from a command you ran, anything else NOT VERIFIED. You cannot listen: say so.
- Kill only what this job started, by PID.

Shorthand (zsh):
```
T=~/WKP/jobs/mac-queue/tools
PY=~/AI-Studio/venv/bin/python        # ComfyUI venv python, used only to run the stdlib guard and helper
A=~/AI-Studio/ACE-Step-1.5
```
Never bare `python3`. Call tool files as `zsh $T/x.sh` or `$PY $T/x.py`.

## Part A: read-only gates. Paste raw output under "Part A"
```
cd ~/WKP && git pull && git status --porcelain
uname -m; sysctl -n hw.memsize; df -h ~
brew --version; brew list --versions python@3.12 uv
ls -d ~/AI-Studio ~/AI-Studio/venv ~/AI-Studio/ACE-Step-1.5 2>&1
lsof -nP -iTCP:8188 -sTCP:LISTEN; lsof -nP -iTCP:8001 -sTCP:LISTEN
head -3 ~/WKP/jobs/mac-queue/002-comfyui-check-and-install.md
$PY $T/mac_guard.py probe
```
Gates (PASS or STOP with the number): 1 arm64. 2 RAM 17179869184 or more. 3 free disk at least 30 GB. 4 brew works and python@3.12 listed. 5 `~/AI-Studio` exists (002 DONE) and `~/AI-Studio/ACE-Step-1.5` does NOT. 6 nothing listening on 8188 or 8001. 7 git status printed nothing before you start. 8 probe printed three readings, exit 0.
On STOP: RESULT file with Part A and the reason, line 1 `STATUS: STOPPED <date> at Part A, reason`, `git add jobs/mac-queue && git commit -m "Mac job 004 stopped at check" && git push`, tell Zac, finish. On all PASS: commit and push the Part A report (`"Mac job 004 check"`) first.

## Part B: install and make the clip with the LM OFF. Stop at the first failure, copy the exact error into RESULT, mark STOPPED, push, tell Zac.
Downloads, SIZE FIRST: Part B about 6.32 GB (DiT 4.79 GB, VAE 0.34 GB, text encoder Qwen3-Embedding 1.19 GB, small files). Python packages: size NOT MEASURED.
1. `brew install uv` (free formula). `uv --version`.
2. Clone at the pinned commit (the repo moved orgs; the redirect is the official one):
```
git clone https://github.com/ACE-Step/ACE-Step-1.5.git ~/AI-Studio/ACE-Step-1.5
git -C $A checkout 2e59c9d00d62c86ddb3d3b779203a20663f001f7
git -C $A rev-parse HEAD
ls $A/uv.lock
```
   HEAD must equal `2e59c9d00d62c86ddb3d3b779203a20663f001f7` and `uv.lock` must exist, else STOP.
3. Install exactly what the lockfile names, with the brew Python (never let uv fetch its own):
```
cd $A && uv sync --frozen --python /opt/homebrew/bin/python3.12 --no-python-downloads
$A/.venv/bin/python -c "import torch,mlx.core as m;print(torch.__version__,torch.backends.mps.is_available(),m.__version__ if hasattr(m,'__version__') else 'mlx ok')"
$A/.venv/bin/python -m pip freeze > ~/AI-Studio/ace-pip-freeze.txt 2>/dev/null || uv pip freeze --python $A/.venv/bin/python > ~/AI-Studio/ace-pip-freeze.txt
```
   If `--frozen` fails for a Mac-only reason, copy the error, STOP (do not drop `--frozen` on your own).
4. Models, official Hugging Face repo `ACE-Step/Ace-Step1.5`, pinned revision `19671f406d603126926c1b7e2adc169acbcade22`, only these folders, into `$A/checkpoints` (the folder the server reads):
```
env -u HF_TOKEN $A/.venv/bin/python -c "import os;from huggingface_hub import snapshot_download as s;s('ACE-Step/Ace-Step1.5',revision='19671f406d603126926c1b7e2adc169acbcade22',local_dir=os.path.expanduser('~/AI-Studio/ACE-Step-1.5/checkpoints'),allow_patterns=['acestep-v15-turbo/*','vae/*','Qwen3-Embedding-0.6B/*'])"
cd $A/checkpoints
shasum -a 256 acestep-v15-turbo/model.safetensors acestep-v15-turbo/silence_latent.pt vae/diffusion_pytorch_model.safetensors Qwen3-Embedding-0.6B/model.safetensors
git hash-object acestep-v15-turbo/configuration_acestep_v15.py acestep-v15-turbo/modeling_acestep_v15_turbo.py
find . -not -path "./.cache/*" \( -name "*.bin" -o -name "*.pkl" -o -name "*.pickle" -o -name "*.pth" -o -name "*.ckpt" \)
```
   Must equal:
   - `acestep-v15-turbo/model.safetensors` 3f6e0797fad420a39bd33979eb6e840e30989e34a3794e843d23b60ec6e422d7 (4,787,825,604 bytes)
   - `acestep-v15-turbo/silence_latent.pt` a778e9dd942f5e8b2c09c55370782d318834432b03dabbcdf70e6ed49ad6358b
   - `vae/diffusion_pytorch_model.safetensors` da17edb604c40deaf09e9b24974e590d1ca83a374070e5d0884cfa4bed9a99b0
   - `Qwen3-Embedding-0.6B/model.safetensors` 0437e45c94563b09e13cb7a64478fc406947a93cb34a7e05870fc8dcd48e23fd
   - git hash-object of `configuration_acestep_v15.py` 965a1b73afb1c89d0959c7d80691e487fdfde505 and of `modeling_acestep_v15_turbo.py` fa1162a5a01cc45c7959f3c531e2a8272ca05104
   - the `find` prints nothing.
   Any mismatch: delete only `$A/checkpoints`, STOP.
5. Vetting notes (write them in RESULT, they are risks Zac should know). `silence_latent.pt` is a PyTorch pickle file (3.8 MB) loaded by the server; its hash matches the maker's published file, and recent torch versions load it with `weights_only` protections, but the sha256 match is the real check. The model folder also ships two `.py` files loaded as model code. Search them: `grep -n -E "requests|urllib|socket|subprocess|os\.system|eval\(|exec\(|__import__|http" $A/checkpoints/acestep-v15-turbo/*.py`. If it prints a network or process call, STOP and paste it. If it prints only comments or nothing, say so.
6. Start the server directly (not the maker's script), as a background process whose PID you keep. LM off, MLX on, offline:
```
cd $A
env HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 TOKENIZERS_PARALLELISM=false ACESTEP_LM_BACKEND=mlx ACESTEP_INIT_LLM=false ACESTEP_DOWNLOAD_SOURCE=huggingface \
  $A/.venv/bin/python acestep/api_server.py --host 127.0.0.1 --port 8001 > ~/AI-Studio/ace-server.log 2>&1 &
echo $! > ~/AI-Studio/ace-server.pid
```
   Wait up to 5 minutes for `curl -s http://127.0.0.1:8001/health` to answer (the API doc has a health endpoint at section 12; if that path differs use `/docs`). Write the seconds it took. Then paste these lines from `~/AI-Studio/ace-server.log`: the `MLX DiT` and `MLX VAE` status lines, the device line, and any `[Model Download]` lines. If the server died or asked for a download, STOP.
7. Make the clip (10 seconds is the API minimum), through the guard-wrapped helper. Same brief as the PC test: tags "dark medieval, stealth, tense, suspense, cinematic underscore, instrumental, low drone, bowed cello tremolo, dulcimer plucks, muted frame drum, sparse heartbeat pulse, distant choir pad, minor key, slow burn, ominous, sparse, no vocals, loopable", lyrics `[instrumental]`, 70 BPM, D minor, seed 77, 8 steps, LM off. The helper reads the request format from the maker's docs/en/API.md (`/release_task`, `/query_result`, `/v1/audio`); if the server answers with a field error, read `$A/docs/en/API.md` sections 4 and 5, fix the body in `ace_gen.py` and say what you changed.
```
$PY $T/ace_gen.py ~/AI-Studio/ace-server.pid ~/AI-Studio/output/ace_mac_10s_nolm.flac ~/AI-Studio/ace-guard-summary.jsonl ~/AI-Studio/ace-server.log
```
   The helper stops the server by its PID on low memory, swap thrashing, disk under 30 GB, or 5 minutes with no new server log output. It prints `GUARD_SUMMARY` (wall seconds, minimum free memory, peak memory used by vm_stat, max swap, peak server RSS as a secondary figure).
8. Check the file: `ffprobe -v error -show_entries stream=codec_name,sample_rate,channels:format=duration -of default=nw=1 ~/AI-Studio/output/ace_mac_10s_nolm.flac` and loudness `ffmpeg -nostats -i <file> -af ebur128=peak=true -f null - 2>&1 | tail -12`. Report duration (expect about 10 s), codec, LUFS, true peak. PC test for comparison: 20 s clip, 118 s total, 6987 MiB GPU peak, -20.6 LUFS, peak -6.6 dBFS. Say "NOT listened to, Zac auditions".
9. Stop the server by PID: `kill $(cat ~/AI-Studio/ace-server.pid)`; wait 5 s; `lsof -nP -iTCP:8001 -sTCP:LISTEN` must print nothing. Paste it.

## Part C: add the language model through MLX (only if Part B passed AND its GUARD_SUMMARY showed min free memory 20 percent or more; otherwise skip and say why)
Extra download, SIZE FIRST: 3.71 GB (`acestep-5Hz-lm-1.7B`, model.safetensors 3,708,521,528 bytes). Same pinned revision:
```
env -u HF_TOKEN $A/.venv/bin/python -c "import os;from huggingface_hub import snapshot_download as s;s('ACE-Step/Ace-Step1.5',revision='19671f406d603126926c1b7e2adc169acbcade22',local_dir=os.path.expanduser('~/AI-Studio/ACE-Step-1.5/checkpoints'),allow_patterns=['acestep-5Hz-lm-1.7B/*'])"
shasum -a 256 $A/checkpoints/acestep-5Hz-lm-1.7B/model.safetensors $A/checkpoints/acestep-5Hz-lm-1.7B/tokenizer.json $A/checkpoints/acestep-5Hz-lm-1.7B/tokenizer_config.json
```
Must equal model.safetensors f161689da73e5ecefa28ff780d51c2d92a00f056d021d7933c779ed5c6cd7db8, tokenizer.json 35af56c3f5cb3ea2cc578aa28a8937770981d504f183ac5c8c38baf4bbd4af4d, tokenizer_config.json 6cd70cdd89425971794f5235562edcc608b0629a6c4686ae51a8b8c8b8ba5e95. Mismatch: delete only `acestep-5Hz-lm-1.7B` under checkpoints, skip Part C, say so.
Restart the server exactly as in step 6 but with `ACESTEP_INIT_LLM=true` and `--lm-model-path acestep-5Hz-lm-1.7B` added, new log `~/AI-Studio/ace-server-lm.log`, then run the helper with the last argument `thinking` (it sends `thinking: true` and `lm_backend: mlx`; the request default would be vllm):
```
$PY $T/ace_gen.py ~/AI-Studio/ace-server.pid ~/AI-Studio/output/ace_mac_10s_lm.flac ~/AI-Studio/ace-guard-summary.jsonl ~/AI-Studio/ace-server-lm.log thinking
```
Paste the log lines showing the LM backend actually used (mlx or something else), the same GUARD_SUMMARY fields, the ffprobe line, then stop the server by PID as in step 9 and check the listener is gone.

## Final checks (always)
- `du -sh ~/AI-Studio ~/AI-Studio/ACE-Step-1.5 ~/AI-Studio/ACE-Step-1.5/checkpoints`.
- `ps aux | grep -i api_server | grep -v grep` prints nothing.
- `git -C ~/WKP status --porcelain` shows only `jobs/mac-queue/` paths, `ls -la ~/WKP | grep -i AI-Studio` prints nothing, and `git -C ~/AI-Studio/ACE-Step-1.5 status --short | head` is irrelevant to the repo (that clone lives outside ~/WKP). If anything else changed in ~/WKP, do not commit, tell Zac.

## Output
`jobs/mac-queue/004-music-ace-step-RESULT.md`: Part A raw output and gates; Part B log with real output and the seconds for install, server start, clip; Part C result or the reason it was skipped; a PC versus Mac table (clip length, total seconds, memory, LUFS, whether MLX was active); pip freeze key packages (torch, mlx, mlx-lm, transformers, numpy); disk used; vetting notes from step 5; NOT VERIFIED (sound quality, rights of the output: the maker says commercial use is fine, not independently checked); a "next" line: 005 and 006 need Zac naming them.

## Done when
RESULT has real output for every step reached, the flac exists and was read back with ffprobe, the server is stopped with no listener, git status shows only `jobs/mac-queue/`. Change line 1 to `STATUS: DONE <date>` (or `STATUS: STOPPED <date> at <step>, reason`) plus one line saying what was produced and what could not be verified. Commit and push: `git add jobs/mac-queue && git commit -m "Mac job 004 done" && git push`.

## Do NOT
Run the maker's .sh launchers or portable zip. Install anything outside `~/AI-Studio` except brew uv. Download models other than the pinned folders above. Use sudo or `curl | sh`. Start the Gradio UI. Expose the server beyond 127.0.0.1. Edit CLAUDE.md, README hard limits, TASKS.md or other ventures' files. Leave the server running.
