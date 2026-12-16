# Free AI Studio on the Mac: feasibility and install plan (2026-12-15, software-director)

Research and plan only. Nothing was installed, downloaded to the PC models folder, or run. Nothing spent. All sources fetched 2026-12-15 (GitHub API, raw repo files, PyPI JSON, Hugging Face API). Anything not retrieved is marked NOT AVAILABLE.

## 0. The deciding fact: RAM (NOT ON FILE)

LOCAL-PATHS.md gives chip (Apple M1, arm64), macOS 27.0.1, 305 GB free disk. It does NOT give RAM. The M1 line ships in several memory sizes (Apple spec pages not fetched, so the exact list is NOT AVAILABLE here). RAM decides almost everything below because the Mac has no separate video memory: the model, the text encoder and the picture all share one pool.

Command to read it (Terminal on the Mac, or the Mac Claude session):

    sysctl -n hw.memsize

It prints bytes. 17179869184 is 16 GB, 8589934592 is 8 GB, 34359738368 is 32 GB. Fuller view: `system_profiler SPHardwareDataType | grep -E "Chip|Memory|Cores"`. Gate used in the job: under 17179869184 means stop and report.

## 1. Feasibility per tool on an M1

| Tool | Runs on Apple Silicon? | Verdict for this Mac | Evidence |
|---|---|---|---|
| ComfyUI (runner) | Yes, official support | WORKS. Install by hand (venv). | Official install doc, section "Apple Mac silicon" (M1, M2, M3, M4), raw.githubusercontent.com/Comfy-Org/ComfyUI/master/docs/installation.md. README line 24: Windows, Linux and macOS. The Windows portable build and its 2 GB 7z do NOT apply. Its pinned packages (v0.48.0 requirements.txt) have Mac-installable files: comfy-aimdo 0.6.2 and comfy-kitchen 0.2.43 ship pure-Python `py3-none-any` wheels, av 19.1.0 has `macosx_14_0_arm64`, comfy-angle 0.1.1 has `macosx_11_0_arm64`, torch 2.13.0 has `cp312 macosx_14_0_arm64` (PyPI JSON). Whether those pure-Python wheels run well on Mac is NOT TESTED. |
| Real-ESRGAN upscale | Yes | WORKS (best bet). Use ComfyUI's built-in upscale-with-model node and the same 64 MB file as the PC (BSD-3-Clause). A plain convolution network, nothing exotic. NOT TESTED on this M1. | HF API: Comfy-Org/Real-ESRGAN, RealESRGAN_x4plus.safetensors, 66,857,836 bytes, sha256 37f9a931c215f040aa6d50f711f2cb115f713c46df1d0d6469a8bd7bfe9a60bb, license bsd-3-clause. The ncnn-vulkan Mac zip is NOT recommended: the only Mac builds are v0.2.0 (2022-04-24, 8,532,236 bytes) and v0.1.3.2, no published hash or digest, CPU architecture inside NOT VERIFIED, unsigned so macOS Gatekeeper will complain, repo last pushed 2024-05-10. Its LICENSE file reads MIT. MoltenVK is how Vulkan runs on Mac; this build's use of it was not checked. |
| BiRefNet background removal | Probably, through ComfyUI's native nodes (same as the PC) | UNPROVEN. No M1 report retrieved. Search of the BiRefNet repo issues for "mps" found 3 results, none an M1 report. The model uses deformable convolution, which can be missing on the Mac GPU path; the usual fix is `PYTORCH_ENABLE_MPS_FALLBACK=1` (slower, CPU for those ops). NOT VERIFIED either way. MIT, commercial OK (README). Weights 0.44 GB. Inference memory 3.5 GB in half precision, 4.8 GB in full (maker table, on NVIDIA). |
| ACE-Step 1.5 music | YES, maker supports it, but NOT through ComfyUI | WORKS in principle, 16 GB or more advised. The maker ships a Mac route using MLX (Apple's own framework): `start_gradio_ui_macos.sh` and `start_api_server_macos.sh` (README launch table, INSTALL.md section "macOS (Apple Silicon / MLX)"). Apache-2.0 on the ComfyUI copy, MIT on the maker repo (README line 299). Speed on an M1: NOT AVAILABLE, no report found. The maker's tiers (README "Which Model Should I Choose") are written in GPU VRAM; a Mac's unified memory tier is NOT stated. Download about 10 GB of models. Cautions: the launch scripts check for updates by default and auto-download models, so the job turns that off and fetches pinned files by hand. The "portable Mac zip" has no published hash, so skip it and clone the repo at a pinned commit (latest main when checked: 2e59c9d00d62c86ddb3d3b779203a20663f001f7, 2026-12-14; latest release v0.1.8). Python 3.11 to 3.12 only. |
| Qwen3-TTS voice (Qwen3-TTS-12Hz-1.7B-CustomVoice) | Partly. Official code assumes an NVIDIA card. | WORKS WITH EDITS, slow on CPU. Code is Apache-2.0 (qwen-tts 0.1.1 on PyPI, Apache-2.0). The model repo is 4.52 GB (3.83 GB model plus a 0.68 GB speech tokenizer; HF API, Apache-2.0). The official README examples hard-code `cuda:0`. Two Mac pull requests are open and NOT merged: #124 (macOS support, 2026-01-28) and #345 (MPS and MLX, 2026-07-14). Issue #69: one user on an M4 Pro ran the CPU route for over 20 minutes with no finish; two commenters said `device_map="mps"` with bfloat16 works on M3 Ultra and M4 Pro. bfloat16 on a plain M1 is NOT VERIFIED (PR #345 falls back to float16 on MPS). Needs `brew install sox`. Our PC script `say.py` would need its device line changed. Speed on M1: NOT AVAILABLE. |
| Wan 2.2 5B video | Runs, but the output is not trustworthy | DO NOT RELY ON IT. See below. |
| TRELLIS.2 image to 3D | NO | WILL NOT WORK. The maker README (microsoft/TRELLIS.2, MIT) says an NVIDIA GPU with at least 24 GB is necessary, verified only on A100 and H100, needs the CUDA Toolkit to compile packages, and uses nvdiffrast (CUDA rendering) and CUDA mesh tools. The 8.5 GB ComfyUI "int8 convrot" copy that ran on the PC is an NVIDIA-tuned format; running it on a Mac is NOT VERIFIED and unlikely. Keep this tool on the PC. |

### Wan 2.2 5B on a Mac, in detail

What the files say (ComfyUI GitHub issues, fetched live):

- Issue 15793, open, last updated 2026-10-15: silent progressive output corruption on Apple Silicon. Tested M3 Pro 36 GB and M4 Pro 24 GB, macOS 26.6 and 26.7, torch 2.12.1, 2.13.0 and a 2.15 nightly, ComfyUI master. The clip melts into smeared colour at 7 or more latent frames (25 video frames) on the M4 Pro; the M3 Pro was clean at 9 frames and corrupt on longer clips. Precision (fp16, bf16, fp32), attention type, torch version, GGUF and tiled decoding did NOT fix it. The reporter suspects a Metal kernel size overflow. No M1 result in the thread.
- Issue 15010, open, 2026-07-20: vertical banding and oversaturation from about frame 16 on an M4 Max 64 GB, 49 frames at 512 by 896.
- Issue 16573, open, last updated 2026-12-12: the `uni_pc` sampler gives blown-out clips on Mac; `euler` is fine; a fix PR 16574 is open.
- Issue 11770, open: Wan 2.2 at 1280 by 720 on an M1 Ultra failed with "Can't be indexed using 32-bit iterator". The only M1-family report found. 
- Older fp8 errors (issues 8988 and 9255, 2025) are closed and 15010 shows the same fp8 text encoder file now loads on Mac, so those are not the problem today.

Memory arithmetic from the file sizes already on record (research\free-ai-studio-tools-2026-12-09.md): 10.00 GB model plus 6.74 GB text encoder plus 1.41 GB VAE is 18.15 GB of files. On a 16 GB Mac that does not fit without heavy swapping to the SSD. Time per clip on an M1: NOT AVAILABLE, no report found.

Bottom line: even if it loads, only very short clips (about 9 frames, under half a second) were clean on one chip and not on another, so it is not useful for the real jobs (the PC makes 3 to 5 second clips). Keep video on the PC. If Zac ever wants to test the Mac anyway, use the `euler` sampler, 9 or fewer frames, and expect to throw the result away if colours smear.

### What will not work, and what is too slow

- Will NOT work: TRELLIS.2 (NVIDIA only). The Windows portable ComfyUI bundle. The `.bat` files (Mac needs shell scripts).
- Too unreliable to be useful: Wan 2.2 5B video (above).
- Too slow to be useful (if the Mac has 8 GB): everything that loads a model over 4 GB. Qwen3-TTS on the CPU route. Speeds on an M1 are NOT AVAILABLE for any tool, so the first measured numbers come from the job.
- Fine on any RAM: ComfyUI itself and the 64 MB upscaler.

## 2. Safe install plan

Principles (Zac's rules): free, official sources only, no keys, no sign-in, nothing outside the one folder, system Python untouched, nothing in the git repo.

1. Folder: `~/AI-Studio` (no space in the name, so paths need no quotes). It is OUTSIDE `~/WKP`, so git never sees it. No symlinks from the repo into it and none from it into the repo. Layout: `~/AI-Studio/ComfyUI`, `~/AI-Studio/venv`, `~/AI-Studio/models` later, `~/AI-Studio/output`.
2. Python: Homebrew `python@3.12` in a venv at `~/AI-Studio/venv`. Reason: ComfyUI wants 3.12 to 3.14 (README), ACE-Step wants 3.11 to 3.12, qwen-tts needs 3.9 or newer. 3.12 satisfies all three. The system Python 3.8.2 is never touched and never used (it is also too old for ComfyUI). The queue README says the Mac already has python3.12 and ffmpeg, but LOCAL-PATHS.md (checked 2026-12-13) says system Python 3.8.2 and no ffmpeg. The two files disagree, so the job's read-only check prints `brew list --versions python@3.12 ffmpeg` and settles it.
3. Pinned versions, same as the PC where possible:
   - ComfyUI v0.48.0, commit 96489a738aa2b10cf8505d63348543d5d9e0595a (checked equal to the tag on GitHub). The PC runs 0.48.0. v0.49.0 came out today, 2026-12-15, so it is not pinned.
   - torch 2.13.0, with torchvision and torchaudio chosen by pip to match. Conflict to state: ComfyUI's Mac doc says to install the PyTorch NIGHTLY. Zac's rule says pinned. Choice: stable 2.13.0, because the Mac report 15793 tested 2.12.1 and 2.13.0 on Mac. The job records `pip freeze` so the exact set is on file. Whether 2.13.0 is the best choice for an M1 is NOT VERIFIED.
   - qwen-tts 0.1.1 (it itself pins transformers 4.57.3 and accelerate 1.12.0). Later phase only.
   - ACE-Step commit 2e59c9d00d62c86ddb3d3b779203a20663f001f7. Later phase only, via `git clone` and `uv sync` (the maker's own route).
4. Official sources only: github.com/Comfy-Org/ComfyUI, pypi.org, huggingface.co/Comfy-Org, github.com/ACE-Step/ACE-Step-1.5, huggingface.co/Qwen. No third-party mirrors, no zip from an unknown host, no ComfyUI Manager, no custom nodes (the PC already holds the BiRefNet and Kokoro custom nodes for review reasons).
5. Offline after install: `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_HUB_DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`, server on `127.0.0.1` only, `--disable-all-custom-nodes`, `--offline`, never the update scripts (same as the PC's Start-ComfyUI-Offline.bat).
6. Hashes: every model file is checked against the sha256 Hugging Face publishes (HF API LFS hash) before it is used. The upscaler hash is in the job file. Package files come through pip, which verifies PyPI; the job saves `pip freeze`.
7. Scanning: Mac has Gatekeeper and XProtect built in, which cover apps and downloaded executables, not model weights. A free optional scanner is ClamAV (`brew install clamav`), but it cannot read files over 2 GB, the same limit seen on the PC (see the 2026-12-10 section of the PC tools file). So for the big files the check is the sha256 match plus the safetensors header read (no pickle code in a safetensors file). The Qwen voice weights are `.safetensors`. Not installing ClamAV in this job (extra tool, not needed for a 64 MB file). Zac may ask for it.
8. Model sizes, disk (from HF API and earlier PC research): upscaler 0.07 GB, Qwen3-TTS 4.52 GB, ACE-Step about 10 GB (PC file 10.03 GB; Mac route fetches its own files, exact set NOT VERIFIED), BiRefNet 0.44 GB, Wan 18.15 GB (not recommended), TRELLIS 8.51 GB (will not work). Realistic Mac set: 0.07 + 4.52 + 10 + 0.44 is about 15 GB of models, plus Python packages (about 2 to 5 GB, NOT MEASURED; the PC's Qwen venv was 5.1 GB with NVIDIA files, a Mac venv should be smaller). Free disk is 305 GB, so disk is no problem.
9. .gitignore check: `~/AI-Studio` is outside the repo, so no ignore line is needed and none is added. The job proves it by running `git -C ~/WKP status --porcelain` before commit and confirming only `jobs/mac-queue/` paths changed.
10. Order of work after the RAM check passes: (a) ComfyUI plus the upscaler test (job 002), (b) Qwen3-TTS voice with a one-line device edit, (c) ACE-Step through the maker's Mac scripts, (d) BiRefNet. Each is a separate later job with its own report. Wan and TRELLIS are not planned for the Mac.

## 3. Licences (commercial use)

| Item | Licence | Commercial | Source |
|---|---|---|---|
| ComfyUI | GPL-3.0 | Yes, outputs are yours | earlier PC research, 2026-12-09 |
| Real-ESRGAN x4plus weights | BSD-3-Clause | Yes | HF API, repo license BSD-3-Clause |
| BiRefNet | MIT | Yes (maker's own note) | README |
| ACE-Step 1.5 | MIT (maker repo), Apache-2.0 (ComfyUI copy) | Yes, per maker; not independently checked | README line 299 |
| Qwen3-TTS | Apache-2.0 | Yes | HF API |
| Wan 2.2 | Apache-2.0 | Yes (not recommended on Mac) | README |
| TRELLIS.2 | MIT, with separate terms on nvdiffrast and nvdiffrec | Yes, but will not run | README |

## 4. What leaves the machine

Install pulls packages from PyPI and Hugging Face. Pip and git contact those sites; no keys, no account, no personal data are sent. After install the server runs on `127.0.0.1` with offline flags. Nothing is posted or uploaded.

## 5. Job written

`jobs/mac-queue/002-comfyui-check-and-install.md`. First step read-only RAM and disk check, stops if RAM is under 16 GB or anything fails, then ComfyUI only plus one 64 MB upscale test. Needs Zac's message in the Mac session naming job 002 (the queue README says "No ComfyUI on the Mac"; Zac's own message in that session is the permission; decision AISTUDIO-MAC-2026-12-15-01 asks Jarvis to amend the README line). Also note the queue takes the OLDEST open job first, and job 001 (KDP) is still open, so "do the next job" would run 001. The docx tells Zac to name 002.

## 6. Not verified, in one list

Mac RAM. Any M1 speed for any tool. ComfyUI v0.48.0 with torch 2.13.0 on this Mac. The pure-Python comfy-aimdo and comfy-kitchen wheels on Mac. Real-ESRGAN node on MPS. BiRefNet on MPS. bfloat16 for Qwen on M1. ACE-Step on 8 GB or 16 GB. Disk used by the Python packages. Real-ESRGAN ncnn Mac build architecture. Apple's list of M1 memory sizes.
