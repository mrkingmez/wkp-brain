STATUS: DONE 2026-12-15
Produced 3 wavs via Qwen3-TTS on M1 MPS (bfloat16, first attempt); sound by ear NOT VERIFIED. Guard command in this file needs options before `cmd`.
# 003 Voice on the Mac: Qwen3-TTS, one test line

## READ FIRST: permission and order
- Scoped exception to the queue README ("No ComfyUI", "do not touch files outside ~/WKP"), same as job 002. Runs ONLY when Zac's message in this Mac session names job 003 and says yes, for example: "Pull, then do job 003 in jobs/mac-queue. I approve installing the Qwen voice in ~/AI-Studio." If his message does not say that, run nothing, tell him what to say, stop.
- Job 001 is older and still open. When Zac names 003, do 003 and leave 001 alone.
- Source for every choice: `research/mac-ai-studio-2026-12-15.md` (section 1, Qwen3-TTS row) and the PC voice setup (`D:\AI Studio\voice\say.py`, copied as `jobs/mac-queue/tools/say_mac.py` with the device line changed). The PC test: Qwen3-TTS-12Hz-1.7B-CustomVoice, speaker Ryan, seed 1234, same line, plain and style.

## Goal
Run the same voice test as the PC on the M1: plain Ryan and Ryan with the style words, on the line "Stone walls, sleeping guards. The castle already belongs to me." Report real seconds, memory, and whether the audio is sane. Nothing else.

## Hard limits for this job
- No sudo. If anything asks for a password, stop and tell Zac.
- No spending, no sign-ins, no keys, no accounts, no browser logins. Do not set or print any Hugging Face token (run downloads with `env -u HF_TOKEN`).
- Install only inside `~/AI-Studio`, plus `brew install sox`. Never touch system Python (/usr/bin/python3). Never `pip install` outside the venv.
- Nothing from `~/AI-Studio` goes into `~/WKP` (no copies, no symlinks). Repo writes: `jobs/mac-queue/` only.
- Download ONLY: sox (brew), python packages named below, and the one model repo `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` at the pinned revision. Not the ComfyUI venv: this job uses its OWN venv, because qwen-tts 0.1.1 pins `transformers==4.57.3` and ComfyUI's venv has 5.27.1 (installing there would break ComfyUI).
- Honesty: every number comes from a command you ran. Anything not run is NOT VERIFIED. You cannot listen to audio: say so, do not describe how it sounds.
- Kill only what this job started, by PID. The guard does this for you.

Shorthand used below (zsh):
```
T=~/WKP/jobs/mac-queue/tools
PY=~/AI-Studio/venv/bin/python        # ComfyUI venv python, used only to run the stdlib guard
V=~/AI-Studio/venv-qwen/bin/python
```
Never use bare `python3` (it is the old system 3.8). Call tool files as `zsh $T/x.sh` (files made on Windows have no exec bit).

## Part A: read-only gates (change nothing). Paste raw output under "Part A" in the RESULT file
```
cd ~/WKP && git pull && git status --porcelain
uname -m; sysctl -n hw.memsize; df -h ~
brew --version; brew list --versions python@3.12
ls -d ~/AI-Studio ~/AI-Studio/venv ~/AI-Studio/ComfyUI ~/AI-Studio/venv-qwen 2>&1
lsof -nP -iTCP:8188 -sTCP:LISTEN; lsof -nP -iTCP:8001 -sTCP:LISTEN
head -3 ~/WKP/jobs/mac-queue/002-comfyui-check-and-install.md
$PY $T/mac_guard.py probe
```
Gates, PASS or STOP with the number:
1. `uname -m` is `arm64`.
2. `hw.memsize` is 17179869184 or more.
3. Free disk at least 30 GB.
4. brew works and python@3.12 is listed.
5. `~/AI-Studio` EXISTS (job 002 done: first line of the 002 file says `STATUS: DONE`) and `~/AI-Studio/venv-qwen` does NOT exist (if it does, STOP, never overwrite).
6. Nothing listening on 8188 or 8001.
7. `git status --porcelain` printed nothing before you start (if it printed paths outside `jobs/mac-queue/`, STOP and tell Zac).
8. The guard probe printed three readings and exited 0.

If any gate says STOP: write the RESULT file (Part A plus the reason), put `STATUS: STOPPED <date> at Part A, reason` on line 1 of this file, commit and push (`git add jobs/mac-queue && git commit -m "Mac job 003 stopped at check" && git push`), tell Zac in plain words, finish. Do not start Part B.
If all PASS: commit and push the Part A report first (`git commit -m "Mac job 003 check"`), then Part B.

## Part B: install and test. Stop at the first failure, copy the exact error into the RESULT file, mark STOPPED, push, tell Zac.
1. Sox (free, needed by the qwen-tts package): `brew install sox`, then `sox --version`. If it asks for a password, stop.
2. Own venv: `/opt/homebrew/bin/python3.12 -m venv ~/AI-Studio/venv-qwen`, then `$V --version` must say 3.12.x.
3. Packages, official PyPI only:
```
$V -m pip install --upgrade pip
$V -m pip install "torch==2.13.0" torchaudio
mkdir -p ~/AI-Studio/voice/dl
$V -m pip download qwen-tts==0.1.1 --no-deps -d ~/AI-Studio/voice/dl
shasum -a 256 ~/AI-Studio/voice/dl/qwen_tts-0.1.1-py3-none-any.whl
```
   The wheel hash must equal `11a290d8dabc7ef91a90c54478c8ab19b3edb1d85c0882313721892bdc4af15d` (from the PyPI JSON). If not, STOP. Then:
```
$V -m pip install ~/AI-Studio/voice/dl/qwen_tts-0.1.1-py3-none-any.whl
$V -m pip freeze > ~/AI-Studio/voice/pip-freeze.txt
$V -m pip check
$V -c "import transformers,accelerate,torch;print(transformers.__version__,accelerate.__version__,torch.__version__,torch.backends.mps.is_available())"
```
   Expect transformers 4.57.3, accelerate 1.12.0, torch 2.13.0, True. Anything else: STOP.
4. Model download. SIZE FIRST: 4.52 GB (model.safetensors 3,833,402,552 bytes plus speech_tokenizer/model.safetensors 682,293,092 bytes plus small files). Official source only, pinned revision, no token:
```
mkdir -p ~/AI-Studio/voice/models
env -u HF_TOKEN $V -c "import os;from huggingface_hub import snapshot_download as s;s('Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice',revision='0c0e3051f131929182e2c023b9537f8b1c68adfe',local_dir=os.path.expanduser('~/AI-Studio/voice/models/qwen'))"
shasum -a 256 ~/AI-Studio/voice/models/qwen/model.safetensors ~/AI-Studio/voice/models/qwen/speech_tokenizer/model.safetensors
ls -l ~/AI-Studio/voice/models/qwen/model.safetensors ~/AI-Studio/voice/models/qwen/speech_tokenizer/model.safetensors
find ~/AI-Studio/voice/models/qwen \( -name "*.bin" -o -name "*.pt" -o -name "*.pth" -o -name "*.pkl" -o -name "*.pickle" -o -name "*.py" \) -not -path "*/.cache/*"
```
   Hashes must equal `38b1d5971bdbd982b561cccec982669a53b0537c3cf5e9bd4778ed07bb2f5137` (model.safetensors) and `836b7b357f5ea43e889936a3709af68dfe3751881acefe4ecf0dbd30ba571258` (speech_tokenizer/model.safetensors). The `find` must print nothing (safetensors only, no pickle files, no code files). Any mismatch or output: delete the downloaded model folder only (`~/AI-Studio/voice/models/qwen`), STOP.
5. Read the script before running it: `cat ~/WKP/jobs/mac-queue/tools/say_mac.py`. It is the PC `say.py` with the device line changed (`cuda:0` to `mps`), the same line, speaker Ryan, seed 1234, and the style words from the PC test. If you see anything that is not that, STOP.
6. Run, through the guard (kills the python process by its PID on a stall over 5 minutes with no new output, or on low memory, thrashing swap, or disk under 30 GB). First try is bfloat16, exactly like the PC:
```
$PY $T/mac_guard.py cmd --stall 300 --disk-min 30 --summary ~/AI-Studio/voice/guard-summary.jsonl --log ~/AI-Studio/voice/run-bf16.log -- env HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 QWEN_DTYPE=bfloat16 $V $T/say_mac.py ~/AI-Studio/voice/models/qwen ~/AI-Studio/output/voice
```
   The script prints `STAGE` and `RESULT` lines, then `PEAK_RSS_MB`. The guard prints `GUARD_SUMMARY` with wall seconds, minimum free memory, peak memory used (vm_stat active + wired + compressed), max swap.
7. Retry ladder, ONE change per retry, each logged as its own attempt in the RESULT file (attempt, change, outcome, seconds):
   - If attempt 1 errors, stalls, produces NaN (`has_nan True`), a silent file (peak under 0.01) or an audio length outside 3 to 10 seconds, retry with `QWEN_DTYPE=float16` (same command, log `run-fp16.log`).
   - If that fails the same way, retry with `QWEN_DTYPE=float32` (about 7 GB of weights, watch memory).
   - If the error text says an operation is not implemented for MPS, add ONE retry that adds `PYTORCH_ENABLE_MPS_FALLBACK=1` to the env list (slower, CPU for that op) and write that it was needed.
   - Do not try anything else. If all fail, record the three errors and STOP. That is a valid result.
8. Sanity check each wav with the venv: read it with soundfile, print duration, sample rate, peak, RMS. Compare with the PC numbers: plain 5.28 s of audio, style 6.24 s; plain peak between -3 and -8 dBFS. State only what you measured. You cannot judge rasp or pace by ear: write "NOT listened to, Zac auditions" and give the file paths.
9. Disk: `du -sh ~/AI-Studio/venv-qwen ~/AI-Studio/voice/models ~/AI-Studio/voice`.
10. Nothing left running: `ps aux | grep -i say_mac | grep -v grep` prints nothing. `lsof -nP -iTCP -sTCP:LISTEN | grep -i python` shows nothing from this job.
11. Git check: `git -C ~/WKP status --porcelain` shows only `jobs/mac-queue/` paths, and `ls -la ~/WKP | grep -i AI-Studio` prints nothing. If anything else changed, do not commit, tell Zac.

## Output
`jobs/mac-queue/003-voice-qwen3-tts-RESULT.md`, plain markdown, sections: Part A raw output and gate table; Part B step log with real output; attempts table; a PC versus Mac table:

| | PC (RTX 5060, 8 GB, CUDA, bfloat16) | Mac (M1, 16 GB, MPS, dtype used) |
|---|---|---|
| model load seconds | 2.8 | measured |
| plain line, first render | 27.8 s (5.28 s of audio) | measured |
| plain line, warm render | about 6 s | measured (ryan_plain_2) |
| style line render | 7 to 12 s (6.24 s of audio) | measured |
| memory | 4.7 GB card | peak memory used, min free memory, swap, from GUARD_SUMMARY |

Also: pip freeze key packages (torch, torchaudio, transformers, accelerate, qwen-tts, soundfile, numpy), disk used, output file paths, NOT VERIFIED list (sound quality by ear, anything not run), and a "next" line: 004 music, 005 background removal, 006 video experiment, each needs Zac naming it.

## Done when
RESULT file has real output for every step you reached, the wavs exist in `~/AI-Studio/output/voice/` and were read back, no process left running, git status shows only `jobs/mac-queue/`. Change line 1 of this file to `STATUS: DONE <date>` (or `STATUS: STOPPED <date> at <step>, reason`) with one line under it saying what was produced and what could not be verified. Commit and push: `git add jobs/mac-queue && git commit -m "Mac job 003 done" && git push`.

## Do NOT
Install into the ComfyUI venv. Download any other model. Use sudo. Use `curl | sh` installers. Sign in anywhere. Clone the voice from a real person (Ryan is a stock voice, style words describe qualities only). Edit CLAUDE.md, the README hard limits, TASKS.md or other ventures' files. Leave anything running.
