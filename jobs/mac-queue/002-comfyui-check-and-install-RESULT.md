# Job 002 RESULT

## Part A (read-only, run 2026-12-15)
- macOS 27.0.1 (26A434), arm64, Apple M1, Mac mini, 8 cores (4P+4E)
- hw.memsize 17179869184 (16 GB)
- Disk: 460Gi size, 304Gi free on ~
- Homebrew 7.0.21; python@3.12 3.12.16 installed; ffmpeg 9.1_1 installed; system python3 3.8.2
- ~/AI-Studio does not exist

| Gate | Result |
|---|---|
| 1 arm64 | PASS |
| 2 RAM >= 16 GB | PASS (17179869184) |
| 3 free disk >= 30 GB | PASS (304 GiB) |
| 4 brew works | PASS (7.0.21) |
| 5 ~/AI-Studio absent | PASS |

## Part B (run 2026-12-15, Zac approved in session)
1. python@3.12 already installed (3.12.16), no install needed. Venv at ~/AI-Studio/venv: Python 3.12.16.
2. ComfyUI v0.48.0 cloned, HEAD 96489a738aa2b10cf8505d63348543d5d9e0595a (matches pin).
3. Packages installed from PyPI, stable torch 2.13.0 (not nightly, as pinned). Full freeze in ~/AI-Studio/pip-freeze.txt.
4. GPU check: `2.13.0 True True` (MPS built and available).
5. Model RealESRGAN_x4plus.safetensors: sha256 37f9a931c215f040aa6d50f711f2cb115f713c46df1d0d6469a8bd7bfe9a60bb, size 66857836 bytes. Both match.
6. Test picture gradient64.png (64x64) made with Pillow.
7. Server on 127.0.0.1:8188, offline, no custom nodes. /system_stats answered; devices entry type `mps`, ram_total 17179869184, ram_free about 6.6 GB at start. ComfyUI 0.48.0, pytorch 2.13.0.
8. Upscale through the API: no node errors, node names worked unchanged.
9. Output macupscale_00001_.png read back with Pillow: 256 x 256.
10. Server stopped by pid; `lsof -nP -iTCP:8188 -sTCP:LISTEN` printed nothing.
11. Disk: ~/AI-Studio 2.2G, venv 2.0G.
12. git status in ~/WKP clean apart from jobs/mac-queue; nothing named AI-Studio in ~/WKP.

## Timings
- Server start to first answer: 15 s (wait loop, 3 s steps)
- Upscale POST to done: 3 s (loop granularity 3 s)

## Key packages
torch 2.13.0, torchvision 0.28.0, torchaudio 2.11.1, numpy 2.5.5, av 19.1.0, comfy-aimdo 0.6.2, comfy-kitchen 0.2.43, transformers 5.27.1, safetensors 0.8.0, pillow 13.0.0

## NOT VERIFIED
- Anything beyond a 64x64 gradient (real image sizes, memory pressure, speed at scale).
- No generative model run. No other models downloaded.
- Upscale seconds is coarse (3 s polling).

## Next
Qwen3-TTS voice, ACE-Step music, BiRefNet are later jobs and need Zac's yes.
