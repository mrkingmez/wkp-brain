# Job 003 RESULT

## Part A (2026-12-15)
arm64; hw.memsize 17179869184; 300Gi free; brew 7.0.21; python@3.12 3.12.16; ~/AI-Studio, venv, ComfyUI present, venv-qwen absent; nothing on 8188/8001; git clean; job 002 line 1 `STATUS: DONE`; guard probe `free_memory_pct 77 swap_used_mb 0.0 disk_free_gb 322.4`, exit 0.

| Gate | Result |
|---|---|
| 1 arm64 | PASS |
| 2 RAM | PASS |
| 3 disk >= 30 GB | PASS (300 GiB) |
| 4 brew + python@3.12 | PASS |
| 5 AI-Studio yes, venv-qwen no | PASS |
| 6 ports free | PASS |
| 7 git clean | PASS |
| 8 probe exit 0 | PASS |

## Authorization
Zac named job 003 in his pull message and confirmed in session that naming the job is the approval (2026-12-15). See memory/feedback-job-named-is-approval.md.

## Part B step log
1. `brew install sox`: sox 14.4.2_6 installed, no password asked.
2. Own venv ~/AI-Studio/venv-qwen: Python 3.12.16.
3. torch 2.13.0 + torchaudio; qwen_tts-0.1.1 wheel sha256 11a290d8dabc7ef91a90c54478c8ab19b3edb1d85c0882313721892bdc4af15d (matches). Installed. `pip check`: no broken requirements. Versions: transformers 4.57.3, accelerate 1.12.0, torch 2.13.0, mps True (all as expected).
4. Model Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice at revision 0c0e3051..., no HF token. Download about 4 min. model.safetensors sha256 38b1d597...f5137, 3833402552 bytes; speech_tokenizer/model.safetensors sha256 836b7b35...71258, 682293092 bytes. Both match. `find` for bin/pt/pth/pkl/py printed nothing.
5. Read say_mac.py in full: PC script with device cuda:0 to mps only. As described.
6. Ran through the guard. NOTE: the job's guard command put `cmd` before the options and failed (`FileNotFoundError: '--stall'`). Guard needs options first: `mac_guard.py --stall 300 ... cmd -- env ... $V say_mac.py`. Same arguments, only reordered. Job file text should be fixed.

## Attempts
| # | Change | Outcome | Seconds |
|---|---|---|---|
| 0 | guard args mode-first | guard argparse error, nothing ran | 0 |
| 1 | bfloat16, options-first | OK, no NaN, audio 7.36 / 6.64 / 7.36 s, all inside 3 to 10 s | 118.3 wall |

No retry ladder step triggered.

## PC versus Mac
| | PC (RTX 5060, 8 GB, CUDA, bfloat16) | Mac (M1, 16 GB, MPS, bfloat16) |
|---|---|---|
| model load seconds | 2.8 | 4.5 |
| plain line, first render | 27.8 s (5.28 s of audio) | 37.11 s (7.36 s of audio) |
| plain line, warm render | about 6 s | 29.68 s (ryan_plain_2) |
| style line render | 7 to 12 s (6.24 s of audio) | 27.63 s (6.64 s of audio) |
| memory | 4.7 GB card | MPS driver 6340 MB, peak vm used 13.3 GB, min free 35 % (5.6 GB), max swap 0 MB |

Audio length differs from the PC (7.36 vs 5.28 s plain, 6.64 vs 6.24 s style) with the same seed and line: NOT explained, may be a pace difference on MPS. Not judged by ear.

## Wav read-back (soundfile)
- qwen_mac_ryan_plain_1.wav: 7.36 s, 24000 Hz, peak -7.7 dBFS, rms 0.0695
- qwen_mac_ryan_plain_2.wav: 7.36 s, 24000 Hz, peak -7.7 dBFS, rms 0.0695 (identical to plain_1 in these numbers)
- qwen_mac_ryan_style.wav: 6.64 s, 24000 Hz, peak -7.9 dBFS, rms 0.0652
Plain peak is inside the -3 to -8 dBFS PC range.
Paths: ~/AI-Studio/output/voice/. NOT listened to, Zac auditions.

## Key packages
torch 2.13.0, torchaudio 2.11.1, transformers 4.57.3, accelerate 1.12.0, soundfile 0.14.0, numpy 2.5.5, qwen-tts 0.1.1 (installed from the hash-checked wheel).

## Disk
venv-qwen 1.4G, voice/models 4.2G, voice total 4.2G (du, models folder inside voice).

## Cleanup
No say_mac process, no python listener. git status only jobs/mac-queue and memory paths; nothing named AI-Studio in ~/WKP.

## NOT VERIFIED
Sound quality, rasp, pace by ear. Why audio is longer than on the PC. Any dtype other than bfloat16. Whether the guard's stall/low-memory kill works (never triggered).

## Next
004 music (ACE-Step), 005 background removal (BiRefNet), 006 video experiment (Wan), each needs Zac naming it.
