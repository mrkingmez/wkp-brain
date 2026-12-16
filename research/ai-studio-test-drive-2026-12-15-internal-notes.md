# AI Studio test drive 2026-12-15 (software-director, internal notes)

Prompts: ai-filmmaker (A wall climb, B window, C locked camera, seed 1234 fixed), music (ACE-Step tags, D minor 70 BPM), voice-director (Voice Design prompt, line). Machine: RTX 5060 8 GB, 32 GB RAM. VRAM peaks are whole-card nvidia-smi (include ~0.77 GB desktop).

| Run | Settings | Result | Time | Peak VRAM |
|---|---|---|---|---|
| A1 | 640x384, 49f, 20 steps, T2V | sampled OK, SaveVideo failed (needed format and format.codec), fixed, rerun was a cache hit (2 s, not a render) | 267 s first attempt incl. model load | 7404 MiB |
| A2 | 832x480, 73f | PASS, real climb | 152 s | 7340 |
| A3 | 1280x704, 121f (5 s) | plain VAEDecode stalled (cudaMallocAsync allocation-failure warnings), killed at 1500 s TIMEOUT; sampling alone ~28 s per step, 20 steps ~9.5 min | tiled decode rerun 98 s after cached sampling; real total ~12 min | 7389 (decode stall), 5160 (tiled) |
| B | 832x480, 73f, action changed to window entry | PASS, best | 154 s | 7275 |
| C | same as A, camera changed to locked wide | character stops climbing, worse | 144 s | 7303 |
| ESRGAN | 73 frames, 4x then lanczos to 1080p | cleaner edges, slightly plastic | 215 s (about 3 s a frame) | ~4.7 GB |
| ACE-Step | 20 s instrumental, 8 steps | OK, -20.6 LUFS, peak -6.6 dBFS; not listened to | 118 s | 6987 |

Final mux: video_up (1080p, 73f) plus music trimmed 3.04 s with fades, two-pass loudnorm to -14, measured result -13.9 LUFS, peak -1.8 dBFS (AAC). Drawtext TEST ONLY on frame.

Fixes: SaveVideo dynamic combo needs "format":"auto" and "format.codec":"auto". Use VAEDecodeTiled (tile 512, overlap 64, temporal 32, overlap 8) for large Wan clips. Scripts in scratch\testdrive.
Not verified: audio quality by ear, motion smoothness beyond 3 frame strips, whether tile seams show at 1280x704 (frames not inspected beyond 3), ACE-Step rights. Voice: not run, decision AISTUDIO-2026-12-15-01. Voice Studio at D:\Tools\Voice Studio (MIT) has no TTS weights on disk, so every engine needs a download.
ComfyUI started by me (PID 19368) and stopped by PID. Upscale input copies left in ComfyUI\input\td and B0.png.

## Voice Studio addendum (Zac yes, same day)
Sources: huggingface.co KittenML/kitten-tts-mini-0.8 @c0272566 (Apache-2.0, 78.3 MB onnx + 3.3 MB voices) and Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice @0c0e3051 (Apache-2.0, 3.83 GB + 0.68 GB tokenizer). Neither gated. Downloaded to _quarantine\voice, every LFS sha256 matched the HF API, ClamAV 1.5.5: Kitten 0 infected; Qwen 0 infected, 1 error = the over 2 GB model.safetensors not scanned (header parse OK, data end equals file size). Qwen runs in its own venv D:\AI Studio\voice\venv-qwen (torch 2.11 cu128 from download.pytorch.org, qwen-tts 0.1.1 Apache-2.0, transformers 4.57.3), models at voice\models\qwen. Kitten ran in Voice Studio's venv (kittentts was already installed there, not mine, left alone).
Same three lines, seed 1234, one change at a time. Kitten: voice change (2-m 182 Hz, 3-m 122, 4-m 164, 5-m 223 median F0), then speed 1.0 to 0.8 on 3-m. Qwen: plain Ryan, then Ryan plus style words, then Uncle_Fu with same style words.
| Engine | Load | Render per line | Memory | Style control |
| Kitten 3-m | 3.4 s warm (102 s cold, disk busy) | 0.2 to 0.6 s, CPU | CPU only | none, voice and speed only |
| Qwen Ryan plain | 2.8 s | 27.8 s first, 6 s after | 4.7 GB card peak | n/a |
| Qwen Ryan style | same | 7 to 12 s | 4.8 GB | yes: L1 6.24 s (1.9 words/s) vs plain 5.28 s (2.3), F0 p10-p90 97-189 Hz vs 101-146; L2 median 111 Hz vs 224 |
Proxies: no clipping in any file, peaks -3 to -8 dBFS (Qwen), noise floor -44 to -75 dBFS (Qwen plain L1 -44 is the noisiest). Uncle_Fu in English measured 369 Hz median, rejected. Rasp and whisper not measurable by these proxies; Zac auditions. Kitten 3-m is the lowest stock voice (122 Hz) but does not change with instructions.
Verdict: Qwen3-TTS kept (style controllable). Kitten (installed copy and quarantine copy) moved to Recycle Bin. Qwen quarantine copy (4.5 GB) left in _quarantine\voice\qwen, Zac may delete. Install size: venv 5.1 GB + model 4.3 GB.
Mux: Assassin_Test_Drive_WITH_VOICE_TEST_ONLY.mp4, 7.25 s, 1080p, video 3.04 s then last frame held 4.2 s (fade out), voice line (ryan_style L1, 6.24 s) at 2.0 s, music under at -14 dB, two-pass loudnorm, measured -14.5 LUFS, peak -0.9 dBFS (AAC). Not verified: voice and music by ear, lip or mouth sync (none, face is in shadow).
