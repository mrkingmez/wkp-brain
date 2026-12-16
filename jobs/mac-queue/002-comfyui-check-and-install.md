STATUS: DONE 2026-12-15
Produced ComfyUI v0.48.0 in ~/AI-Studio plus a verified 256x256 upscale on MPS; only a tiny test was run, larger workloads NOT VERIFIED.
# 002 Mac check, then ComfyUI only plus one small upscale test

## READ FIRST: permission and order
- The queue README says "No ComfyUI on the Mac" and "do not touch files outside ~/WKP". This job is a named, scoped exception: ComfyUI and ONE 64 MB model, installed ONLY in `~/AI-Studio`, this job only. It is allowed ONLY if Zac's message in this Mac session names job 002 and says yes, for example: "Pull, then do job 002 in jobs/mac-queue. I approve installing ComfyUI in ~/AI-Studio." If his message does not say that, do NOT run this job. Run nothing from Part B, tell Zac what to say, and stop.
- The README says take the OLDEST open job. Job 001 is older and still open. When Zac names 002, do 002 and leave 001 alone.
- Source for every choice below: `research/mac-ai-studio-2026-12-15.md` (read it first).

## Goal
Find out what this Mac really is (RAM above all), then install ComfyUI by itself in a Python 3.12 venv and run one tiny upscale to prove it works on the Mac GPU. Nothing else. Write a report to the repo. No big model downloads.

## Hard limits for this job
- No sudo. If any command asks for an admin password, stop and tell Zac.
- No spending, no sign-ins, no keys, no accounts, no browser logins.
- Install only inside `~/AI-Studio`. Never touch system Python (/usr/bin/python3). Never use `pip install` outside the venv. Never pip install with `--break-system-packages`.
- Do not clone, symlink or copy anything from `~/AI-Studio` into `~/WKP`. The only repo writes are in `jobs/mac-queue/`.
- Download ONLY: Homebrew python@3.12 if missing, ComfyUI v0.48.0 source, its pip packages, torch 2.13.0 family, and the one file RealESRGAN_x4plus.safetensors. Nothing else: no Wan, no ACE-Step, no Qwen, no TRELLIS, no BiRefNet, no ComfyUI Manager, no custom nodes, no ffmpeg, no ClamAV.
- No image generation with any AI model. The one test is an upscale of a plain generated gradient picture.
- Server listens on 127.0.0.1 only and is stopped when the test ends.
- Honesty: every number in the report comes from a command you ran. Anything you did not run is NOT VERIFIED.

## Part A: read-only check (change nothing)
Run these and paste the raw output into `002-comfyui-check-and-install-RESULT.md` under "Part A":

```
sw_vers
uname -m
sysctl -n hw.memsize
sysctl -n machdep.cpu.brand_string
system_profiler SPHardwareDataType | grep -E "Model Name|Chip|Memory|Total Number of Cores"
df -h ~
brew --version
brew list --versions python@3.12 ffmpeg
python3 --version
ls -d ~/AI-Studio 2>&1
```

Gates (write PASS or STOP for each, with the number):
1. `uname -m` must be `arm64`.
2. `sysctl -n hw.memsize` must be 17179869184 or more (16 GB). Under that, STOP.
3. Free disk on `~` at least 30 GB.
4. `brew --version` works.
5. `~/AI-Studio` must not already exist (if it does, STOP and tell Zac, never overwrite).

If any gate says STOP: write the RESULT file with Part A and the reason, mark nothing DONE, add one line "STATUS: STOPPED <date> at Part A, reason", commit and push per the queue README (`git add jobs/mac-queue && git commit -m "Mac job 002 stopped at check" && git push`), tell Zac in plain words, and finish. Do not start Part B.

If all gates PASS: commit and push the Part A report first (`git add jobs/mac-queue && git commit -m "Mac job 002 check" && git push`), then go on to Part B.

## Part B: install ComfyUI only
Use zsh. Stop at the first failure, copy the exact error into the RESULT file, mark STOPPED, push, tell Zac.

1. Python 3.12 (only if `brew list --versions python@3.12` printed nothing): `brew install python@3.12`. Free. If it asks for a password, stop.
2. Folder and venv:
```
mkdir ~/AI-Studio
/opt/homebrew/bin/python3.12 -m venv ~/AI-Studio/venv
~/AI-Studio/venv/bin/python --version
```
(If brew lives elsewhere, use the path `brew --prefix python@3.12` prints.) The version must say 3.12.x.
3. ComfyUI at the pinned tag:
```
git clone https://github.com/Comfy-Org/ComfyUI.git ~/AI-Studio/ComfyUI
git -C ~/AI-Studio/ComfyUI checkout v0.48.0
git -C ~/AI-Studio/ComfyUI rev-parse HEAD
```
HEAD must equal `96489a738aa2b10cf8505d63348543d5d9e0595a`. If not, STOP.
4. Packages, in this order, official PyPI only:
```
~/AI-Studio/venv/bin/python -m pip install --upgrade pip
~/AI-Studio/venv/bin/python -m pip install "torch==2.13.0" torchvision torchaudio
~/AI-Studio/venv/bin/python -m pip install -r ~/AI-Studio/ComfyUI/requirements.txt
~/AI-Studio/venv/bin/python -m pip freeze > ~/AI-Studio/pip-freeze.txt
```
Note for the report: ComfyUI's Mac doc says to use the PyTorch nightly; this job uses stable torch 2.13.0 on purpose (pinned). If `torch==2.13.0` has no wheel, STOP, do not switch to a nightly on your own.
5. GPU check:
```
~/AI-Studio/venv/bin/python -c "import torch;print(torch.__version__, torch.backends.mps.is_built(), torch.backends.mps.is_available())"
```
Expect `2.13.0 True True`. If mps is not available, STOP.
6. The one model, with hash check:
```
mkdir -p ~/AI-Studio/ComfyUI/models/upscale_models
curl -L --fail -o ~/AI-Studio/ComfyUI/models/upscale_models/RealESRGAN_x4plus.safetensors https://huggingface.co/Comfy-Org/Real-ESRGAN/resolve/main/RealESRGAN_x4plus.safetensors
shasum -a 256 ~/AI-Studio/ComfyUI/models/upscale_models/RealESRGAN_x4plus.safetensors
ls -l ~/AI-Studio/ComfyUI/models/upscale_models/RealESRGAN_x4plus.safetensors
```
sha256 must equal `37f9a931c215f040aa6d50f711f2cb115f713c46df1d0d6469a8bd7bfe9a60bb` and size `66857836` bytes. If not, delete that one file and STOP.
7. Test picture (plain gradient, 64 by 64), made with Pillow, which ComfyUI already installed:
```
~/AI-Studio/venv/bin/python -c "from PIL import Image; im=Image.new('RGB',(64,64)); im.putdata([(x*4,y*4,128) for y in range(64) for x in range(64)]); im.save('/Users/'+__import__('os').environ['USER']+'/AI-Studio/ComfyUI/input/gradient64.png')"
```
8. Start the server, offline, local only, and keep its process id:
```
cd ~/AI-Studio/ComfyUI
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  ~/AI-Studio/venv/bin/python main.py --listen 127.0.0.1 --port 8188 --disable-all-custom-nodes --offline --output-directory ~/AI-Studio/output > ~/AI-Studio/server.log 2>&1 &
echo $! > ~/AI-Studio/server.pid
```
Wait until `curl -s http://127.0.0.1:8188/system_stats` answers (up to 5 minutes; first start is slow). Paste its output into the report. The devices entry should show type `mps`. Write the time it took.
9. Run the upscale through the API. Save this as `~/AI-Studio/upscale-test.json`:
```
{"1":{"class_type":"LoadImage","inputs":{"image":"gradient64.png"}},
 "2":{"class_type":"UpscaleModelLoader","inputs":{"model_name":"RealESRGAN_x4plus.safetensors"}},
 "3":{"class_type":"ImageUpscaleWithModel","inputs":{"upscale_model":["2",0],"image":["1",0]}},
 "4":{"class_type":"SaveImage","inputs":{"images":["3",0],"filename_prefix":"macupscale"}}}
```
Send it: `curl -s -X POST http://127.0.0.1:8188/prompt -H "Content-Type: application/json" -d "{\"prompt\": $(cat ~/AI-Studio/upscale-test.json)}"`. Take the `prompt_id`, poll `http://127.0.0.1:8188/history/<prompt_id>` until it shows outputs (stop waiting after 10 minutes). Time it from POST to done and write the seconds.
10. Verify the result by reading the file back: the output PNG in `~/AI-Studio/output/` must be 256 by 256 (`~/AI-Studio/venv/bin/python -c "from PIL import Image;print(Image.open('<file>').size)"`). Say the size you read. If the node names above fail, read `curl -s http://127.0.0.1:8188/object_info/UpscaleModelLoader` and fix the names, write what you changed.
11. Stop the server by its id: `kill $(cat ~/AI-Studio/server.pid)`, wait 5 seconds, then `lsof -nP -iTCP:8188 -sTCP:LISTEN` must print nothing. Paste that.
12. Disk used: `du -sh ~/AI-Studio` and `du -sh ~/AI-Studio/venv`. Paste both.
13. Git check before commit: `git -C ~/WKP status --porcelain`. Only paths starting `jobs/mac-queue/` may appear. If anything else changed, do not commit, tell Zac. Also run `ls -la ~/WKP | grep -i "AI-Studio"` and confirm nothing prints.

## Output
`jobs/mac-queue/002-comfyui-check-and-install-RESULT.md` with sections: Part A raw output and gate table; Part B step log with the real output of each step; timings (server start seconds, upscale seconds); output size read back; torch and pip freeze summary (the full freeze stays in `~/AI-Studio/pip-freeze.txt`; paste only the 15 key packages: torch, torchvision, torchaudio, numpy, av, comfy-aimdo, comfy-kitchen, transformers, safetensors, Pillow); disk used; what is NOT VERIFIED; a short "next" line: Qwen3-TTS voice, ACE-Step music, BiRefNet are later jobs and need Zac's yes. Plain markdown, internal working file.

## Done when
Result file exists with real output for every step, the upscale gave a 256 by 256 file, the server is stopped with no listener, git status shows only `jobs/mac-queue/` paths. Change the first line of this file to `STATUS: DONE <date>` and add one line under it saying what was produced and what could not be verified. Commit and push per the queue README (`git add jobs/mac-queue && git commit -m "Mac job 002 done" && git push`).

## Do NOT
Download any other model. Install anything outside `~/AI-Studio` except Homebrew python@3.12. Use sudo. Generate AI images or video. Sign in anywhere. Edit CLAUDE.md, the README hard limits, TASKS.md or any other venture's files. Leave the server running.
