# Job 004 RESULT

## Authorization
Zac named job 004 in session (2026-12-16); naming the job is the approval (memory/feedback-job-named-is-approval.md).

## Part A (2026-12-16)
arm64; hw.memsize 17179869184; 294Gi free; brew 7.0.21; python@3.12 3.12.16; uv not yet installed; ~/AI-Studio and venv present, ACE-Step-1.5 absent; nothing on 8188/8001; git clean; job 002 `STATUS: DONE`; probe `free_memory_pct 73 swap_used_mb 0.0 disk_free_gb 315.6` exit 0.

| Gate | Result |
|---|---|
| 1 arm64 | PASS |
| 2 RAM | PASS |
| 3 disk | PASS (294 GiB) |
| 4 brew + python@3.12 | PASS |
| 5 AI-Studio yes, ACE-Step-1.5 no | PASS |
| 6 ports free | PASS |
| 7 git clean | PASS |
| 8 probe exit 0 | PASS |

## Part B step log
1. `brew install uv`: uv 0.13.16.
2. Clone ACE-Step-1.5, HEAD 2e59c9d00d62c86ddb3d3b779203a20663f001f7 (matches), uv.lock present.
3. `uv sync --frozen --python /opt/homebrew/bin/python3.12 --no-python-downloads`: OK, 22 s. torch 2.10.0, mps True, mlx 0.30.6, mlx-lm 0.29.1. Freeze in ~/AI-Studio/ace-pip-freeze.txt (125 lines).
4. Models (pinned revision 19671f40..., no token), 282 s download. All hashes and sizes match: DiT 3f6e0797...22d7 (4787825604 bytes), silence_latent.pt a778e9dd..., VAE da17edb6..., Qwen3-Embedding 0437e45c..., both .py git hashes match, `find` for pickle-type files printed nothing.
5. Vetting: silence_latent.pt is a pickle file, sha256 matches the maker's published hash (that is the real check). Grep of the two model .py files: only license URLs in comments, one paper link, and `model.eval()` (PyTorch inference mode). No network or process calls.
6. Server start (LM off, MLX, offline, 127.0.0.1:8001): /health answered in 37 s. Models lazy-load on first request, so MLX DiT / MLX VAE status lines did NOT appear before the stop. MLX status: NOT VERIFIED.

## Step 7 attempts (clip)
| # | Change | Outcome | Wall s |
|---|---|---|---|
| 1 | as written | Guard trip: swap grew 3322 MB in 30 s. Server killed by PID. Log showed `Main model not found, starting automatic download` (offline, nothing downloaded). | 10.1 |
| 2 | downloaded the missing folder acestep-5Hz-lm-1.7B (see below), restart | "Main model not found" gone, DiT load began (`Keeping main model on mps`). Guard trip: swap grew 3394 MB in 30 s (swap was already 3334 MB at start), max swap 7024 MB, peak memory used 13.9 GB, min free 32 %. Server killed by PID. | 32.9 |

**File the server wanted (the job's STOP rule):** `acestep-5Hz-lm-1.7B`. The server's "main model" check (`MAIN_MODEL_COMPONENTS` in `acestep/model_downloader.py`) requires FOUR folders: acestep-v15-turbo, vae, Qwen3-Embedding-0.6B and acestep-5Hz-lm-1.7B, even with the LM switched off. It tried to download, but offline mode blocked any network call, so nothing was fetched. I then downloaded exactly that folder from the same pinned revision (the job's own Part C list), 142 s, hashes all match (model.safetensors f161689d..., tokenizer.json 35af56c3..., tokenizer_config.json 6cd70cdd...), no pickle or code files. Job file should list it under Part B.

## Result: STOPPED at step 7 (memory)
The guard did its job both times and I did not loosen it. Loading the DiT alone takes this 16 GB Mac to about 14 GB in use and into swap (about 3.3 GB per attempt; swap total 5120 MB, 3400 MB still used afterwards). Nothing else heavy was running (biggest process 291 MB). The server itself reported "11.8 GB unified memory", enabled CPU offload, and still tripped. Clip was NOT produced. Part C skipped (needs Part B passed). Steps 8 and 9 not applicable (no file; server stopped by guard, no listener, no api_server process).

Ways through, none run (each is a one-change retry for Zac to approve naming it):
- Reboot the Mac first to clear the 3.4 GB leftover swap, then retry (cheapest, same files).
- Retry with the maker's smaller-footprint settings only if the docs show one for 16 GB (NOT checked).
- Use the ComfyUI route (PC's 10 GB all-in-one file on MPS), the job's named comparison path (likely heavier, NOT tested).
- Leave music on the PC (it ran there at about 7 GB GPU, 118 s for 20 s of audio).

## PC versus Mac
| | PC | Mac |
|---|---|---|
| clip | 20 s, 118 s total, 6987 MiB GPU, -20.6 LUFS, peak -6.6 dBFS | none produced |
| memory | 6987 MiB GPU peak | peak 13.9 GB used (DiT load), swap to 7 GB, guard trip |
| MLX active | n/a | NOT VERIFIED (log stopped before status lines) |

## Key packages
torch 2.10.0, mlx 0.30.6, mlx-lm 0.29.1, transformers 4.57.6, numpy 2.3.5.

## Disk
~/AI-Studio 19G; ACE-Step-1.5 11G; checkpoints 9.4G.

## Cleanup
No api_server process, nothing on 8001. git status clean apart from jobs/mac-queue; nothing named AI-Studio in ~/WKP. Logs kept: ~/AI-Studio/ace-server-attempt1.log, ace-server.log, ace-guard-summary.jsonl.

## NOT VERIFIED
Whether MLX DiT/VAE were active, sound quality, output rights, any clip at all.

## Next
Zac decides which way through above. 005 and 006 need Zac naming them.
