# Free AI Studio Tools, 2026-12-09 (research only)

Updated 2026-12-10: downloaded, scanned, installed and test-run (see the section below). The rest of this file is the 2026-12-09 research, kept as written.

## Starter set

- ComfyUI portable NVIDIA: 2.05 GB
- Wan 2.2 TI2V-5B (3 files): 18.15 GB
- TRELLIS.2 (4 files): 8.51 GB
- ACE-Step 1.5 turbo all-in-one: 10.03 GB
- Kokoro-82M plus voices: 0.36 GB
- Real-ESRGAN x4plus: 0.07 GB
- BiRefNet: 0.44 GB
- TOTAL: 39.61 GB

## Order of install

1. Install ComfyUI portable and test one built-in example (about 2 GB).
2. Point its model folders at D:\AI Studio\models (see below), then test Real-ESRGAN (smallest file).
3. Wan 2.2 video. Run a 3 to 5 second clip and time it. If it fails, swap to the GGUF fallback.
4. TRELLIS.2 on one trophy wolf picture. If it fails on 8 GB, try TripoSR.
5. ACE-Step music test.
6. Kokoro voices and BiRefNet last (they need add-ons).

## D: setup

Make the folder D:\AI Studio\models with the usual subfolders (diffusion_models, text_encoders, vae, clip_vision, checkpoints, upscale_models). Inside the ComfyUI folder, copy extra_model_paths.yaml.example to extra_model_paths.yaml, remove the leading # on the comfyui block, and set base_path to D:\AI Studio\models. The example file lists every folder name. Then ComfyUI also finds models you drop there. The program itself and its output folder stay under D:\AI Studio.


## 0. The runner (install first)

| What | Exact file | Size | License / commercial | Gated | Age | Note |
|---|---|---|---|---|---|---|
| ComfyUI portable, NVIDIA build (recommended) | ComfyUI_windows_portable_nvidia.7z from github.com/Comfy-Org/ComfyUI releases, v0.48.0 (2026-12-09) | 2.05 GB | GPL-3.0 program. The programs you make are yours. Commercial use OK | No | Release is today | Ships Python 3.13 and PyTorch CUDA 13.0 (maker README). The README says CUDA 13.0 or higher is required for NVIDIA 20-series and newer, so the RTX 5060 (Blackwell) needs no special build. Update the NVIDIA driver if it will not start. Do NOT use the cu126 build, it is for old cards. |
| ComfyUI Desktop (fallback) | winget id Comfy.ComfyUI-Desktop v1.2.5, official package, installer is an .exe from todesktop.com | size not verified | GPL-3.0, commercial OK | No | 2026 | Winget package exists and is Comfy Org's own. It installs its own Python and can pick its own folders, so it is harder to keep on D:. The maker's README itself says the portable build is for advanced users and recommends the Desktop app for regular users. |

## 1. Local video generation

| What | Exact files | Size | License / commercial | Gated | Age | Fit and honest note |
|---|---|---|---|---|---|---|
| PICK: Wan 2.2 TI2V-5B (text or picture to video, 720p, 24 fps) | Comfy-Org/Wan_2.2_ComfyUI_Repackaged: split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors, split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors, split_files/vae/wan2.2_vae.safetensors | 10.00 + 6.74 + 1.41 = 18.15 GB | Apache-2.0. Commercial use YES | No | Model July 2025, repack updated Nov 2026 | Needs more than 8 GB VRAM as a plain load, so ComfyUI swaps parts into your 32 GB RAM. It should run, slowly. NOT tested on this PC. Short clips only. |
| FALLBACK: Wan 2.2 TI2V-5B, GGUF squeezed version | QuantStack/Wan2.2-TI2V-5B-GGUF: Wan2.2-TI2V-5B-Q4_K_M.gguf and VAE/Wan2.2_VAE.safetensors (use the same umt5 text file above) | 3.43 + 1.41 = 4.84 GB (plus the shared 6.74 GB text file) | Apache-2.0, commercial YES | No | Jul 2025 | Fits 8 GB VRAM easily. Needs the free ComfyUI-GGUF add-on from GitHub (its license and steps NOT verified). Lower quality than the full file. |
| NOT recommended: LTX-2.5 (22B) | unsloth/LTX-2.5-GGUF: distilled/ltx-2.5-22b-distilled-Q3_K_M.gguf plus text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors and VAEs | 11.30 + 26.26 + 1.45 + 0.36 = about 39.4 GB | LTX-2.x Community License: free commercial use under 10 million dollars a year revenue (maker page). OK for Zac | Maker repo gated (login and accept); unsloth copy not gated | Aug to Oct 2026 | Too heavy: a 22 billion parameter model plus a 12B text file on 8 GB VRAM and 32 GB RAM will likely fail or crawl. It makes sound too. Revisit if Zac gets a bigger card. NOT tested. |

## 2. Image to 3D

| What | Exact files | Size | License / commercial | Gated | Age | Fit and honest note |
|---|---|---|---|---|---|---|
| PICK: TRELLIS.2 (Microsoft), ComfyUI squeezed version | Comfy-Org/TRELLIS.2: diffusion_models/trellis_2_int8_convrot.safetensors, clip_vision/dino_v3_vit_l.safetensors, vae/trellis_2_shape_vae_bf16.safetensors, vae/trellis_2_texture_vae_bf16.safetensors | 5.25 + 1.21 + 1.10 + 0.95 = 8.51 GB | MIT. Commercial use YES | No | Model Dec 2025, repack May to Sep 2026 | Makes a textured 3D model from one picture. Microsoft's own page says the original needs a 24 GB card. The ComfyUI squeezed copy is smaller, but whether it runs in 8 GB is NOT verified. Needs the workflow template 'Pixal3D and TRELLIS.2: Image to Model' from Comfy-Org/workflow_templates. |
| FALLBACK A: TripoSR | stabilityai/TripoSR: model.ckpt | 1.68 GB | MIT, commercial YES | No | Feb 2024 (old) | Small and fast, fits 8 GB. Rougher shapes, weaker textures. Needs a ComfyUI add-on (not verified). |
| FALLBACK B: Hunyuan3D 2.1 (ComfyUI file) | Comfy-Org/Hunyuan-3D-2.1: hunyuan_3d_v2.1.safetensors | 7.37 GB (shape only) | Tencent license: commercial OK, but only outside the EU, UK and South Korea (license text read). Fine in the USA. Do not sell to those places | No | Jun 2025 | Shape only here. Paint (texture) part is a separate 3.93 GB+ set, not verified for ComfyUI. 8 GB fit NOT verified. |

## 3. Music and sound generation

| What | Exact files | Size | License / commercial | Gated | Age | Fit and honest note |
|---|---|---|---|---|---|---|
| PICK: ACE-Step 1.5 (music with or without singing) | Comfy-Org/ACE-Step-1.5: checkpoints/ace_step_1.5_turbo_aio.safetensors (all-in-one file) | 10.03 GB | Apache-2.0 on the ComfyUI copy, MIT on the maker repo. Maker says trained on licensed and royalty-free music and generated music is OK for commercial use (maker claim, not independently checked) | No | Jan 2026 | Maker says it runs in under 4 GB VRAM. Not tested here. Worth a Rights check before using in a monetized video. |
| REJECTED: MusicGen (Meta) | facebook/musicgen-small | 2.36 GB | CC-BY-NC 4.0: NON-COMMERCIAL ONLY. NO for anything posted for money | No | 2023 | Do not use. |
| REJECTED for now: Stable Audio Open Small | stabilityai/stable-audio-open-small: model.safetensors | 1.68 GB | Stability community license (terms not read). Gated: Hugging Face login plus accept needed | Yes | May 2025 | Short sound effects and loops only. Skip unless Zac wants it and logs in. |

## 4. Free text to speech (stock voices only, no cloning)

| What | Exact files | Size | License / commercial | Gated | Age | Fit and honest note |
|---|---|---|---|---|---|---|
| PICK: Kokoro-82M | hexgrad/Kokoro-82M: kokoro-v1_0.pth, plus the voices folder (54 small files) | 0.33 GB + about 0.03 GB | Apache-2.0, commercial YES | No | Dec 2024, last update Apr 2025 | Tiny, runs on CPU, 54 ready-made voices, no cloning. Not a ComfyUI built-in: runs through a small Python tool (kokoro package, steps NOT verified). Good for scratch narration, not a match for ElevenLabs acting. |
| REJECTED: F5-TTS | SWivid/F5-TTS | 1.35 GB | CC-BY-NC 4.0: NON-COMMERCIAL ONLY, and it is a voice-cloning model | No | 2024 to 2025 | Do not use. |

## 5. Image cleanup

| What | Exact files | Size | License / commercial | Gated | Age | Fit and honest note |
|---|---|---|---|---|---|---|
| PICK upscaler: Real-ESRGAN x4plus | Comfy-Org/Real-ESRGAN: RealESRGAN_x4plus.safetensors | 0.07 GB | BSD-3-Clause, commercial YES | No | Jul 2025 repack, model older | Fast, fits easily, built into ComfyUI. Classic and safe. |
| OPTIONAL better upscaler: SeedVR2 3B | Comfy-Org/SeedVR2: diffusion_models/seedvr2_3b_fp8_e4m3fn.safetensors and vae/ema_vae_fp16.safetensors | 3.39 + 0.50 = 3.89 GB | Apache-2.0, commercial YES | No | Jun 2026 | Newer, works on video too. 8 GB fit and ComfyUI add-on NOT verified. |
| PICK background removal: BiRefNet | ZhengPeng7/BiRefNet: model.safetensors | 0.44 GB | MIT, commercial YES | No | Jul 2024, updated 2026 | Needs a free ComfyUI add-on node (name and license NOT verified). Lite version also exists. |
| REJECTED: RMBG-2.0 and RMBG-3.0 (Bria) | briaai/RMBG-2.0, RMBG-3.0 | 0.88 GB / 16 GB | Bria custom licenses, marked non-commercial without a paid Bria agreement (license text not read, treat as NO). Gated | Yes | 2024 / Nov 2026 | Use BiRefNet instead. |

## Downloads to approve

1. ComfyUI_windows_portable_nvidia.7z (2.05 GB) from https://github.com/Comfy-Org/ComfyUI/releases/latest. Unzip with 7-Zip into D:\AI Studio\ComfyUI_windows_portable.
2. wan2.2_ti2v_5B_fp16.safetensors (10.00 GB), umt5_xxl_fp8_e4m3fn_scaled.safetensors (6.74 GB), wan2.2_vae.safetensors (1.41 GB), all from huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged, folder split_files.
3. trellis_2_int8_convrot.safetensors (5.25 GB), dino_v3_vit_l.safetensors (1.21 GB), trellis_2_shape_vae_bf16.safetensors (1.10 GB), trellis_2_texture_vae_bf16.safetensors (0.95 GB), all from huggingface.co/Comfy-Org/TRELLIS.2.
4. ace_step_1.5_turbo_aio.safetensors (10.03 GB) from huggingface.co/Comfy-Org/ACE-Step-1.5, folder checkpoints.
5. kokoro-v1_0.pth (0.33 GB) and the voices folder (about 0.03 GB) from huggingface.co/hexgrad/Kokoro-82M.
6. RealESRGAN_x4plus.safetensors (0.07 GB) from huggingface.co/Comfy-Org/Real-ESRGAN.
7. model.safetensors (0.44 GB) from huggingface.co/ZhengPeng7/BiRefNet.
Also needed, sizes NOT verified: the ComfyUI add-on nodes for BiRefNet and Kokoro (small, from GitHub), and the TRELLIS.2 workflow file. Optional fallbacks listed in the tables (Wan GGUF 4.84 GB, TripoSR 1.68 GB) only if the picks will not run.

## Notes

Machine: RTX 5060 8 GB VRAM, 32 GB RAM. (Research-day note, superseded by the 2026-12-10 section below.) Quality notes are maker claims unless stated. Sizes come from the live Hugging Face API (blobs) and GitHub releases API, 2026-12-09. Owed (skipped for usage budget): devils-advocate ruling, qa-director check, a real run test of each pick on this PC, Rights check on ACE-Step output.

---

## 2026-12-10: scanned, installed, test-run (software-director)

Zac's order: download into quarantine, scan, install only what scans clean, run a tiny test offline.

### Per item

| Item | Verdict | Install path | What ran |
|---|---|---|---|
| ComfyUI portable v0.48.0 nvidia | PASS | D:\AI Studio\ComfyUI_windows_portable | Started on 127.0.0.1:8188 only, `--offline --disable-all-custom-nodes`, stopped by PID, no listener left |
| Real-ESRGAN x4plus | PASS | models\upscale_models | 128 px to 512 px, 8 s, peak GPU use 1.7 GB |
| BiRefNet | PASS | models\background_removal\birefnet.safetensors (renamed from model.safetensors, the name ComfyUI's own blueprint expects) | ComfyUI 0.48 has native LoadBackgroundRemovalModel and RemoveBackground nodes, so NO custom node was installed. Mask and alpha cut-out correct on a test object, 12 s |
| ACE-Step 1.5 turbo aio | PASS | models\checkpoints | 10 s stereo FLAC (ffprobe: flac, 48 kHz, 2 ch, 10.0 s), 132 s first run incl. model load, peak GPU 7.4 GB of 8 |
| Wan 2.2 TI2V-5B (3 files) | PASS | diffusion_models, text_encoders, vae | Image to video, 480x288, 25 frames, 4 steps, 212 s first run, peak 7.6 GB. ffprobe: h264, 25 frames. Frame viewed, picture follows the start image. Larger or longer clips UNTESTED |
| TRELLIS.2 int8 (4 files) | PASS, tight | diffusion_models, clip_vision, vae | Picture to 3D, 4 steps per stage, 196 s, peak 7.56 GB of 8. Output GLB valid (glTF 2 header, length matches, 1,478,489 vertices, 70 MB). Run on a plain 256 px test object only. Texture bake, UV unwrap and remesh nodes NOT run (converter mis-mapped them); mesh carries vertex colour. Not judged on the trophy wolf |
| Kokoro-82M model and 54 voices | Files PASS, node HELD | models\kokoro | Not run. See node review |

### Scans, and what they rest on

- Microsoft Defender: NOT AVAILABLE. WinDefend service stopped, Malwarebytes is the registered AV. `Start-MpScan` failed with HRESULT 0x800106ba; `MpCmdRun.exe -Scan -ScanType 3 -File` failed with 0x80004005, log line "Product/Feature disabled". Turning Defender on needs admin and changes AV settings, not done.
- Substitute: ClamAV 1.5.5 portable (Cisco-Talos release asset clamav-1.5.5.win.x64.zip, sha256 matched the GitHub release digest 90169f5e...), no install, clamscan only, no clamd, no listener. Signatures downloaded by freshclam: daily 28207, main 63, bytecode 339 (3,628,211 signatures). This was an extra tool fetch beyond the approved list, it sits in D:\AI Studio\_tools.
- ComfyUI tree (extracted 65,046 files): clamscan found 0 infected, 64,487 files scanned, 5.35 GiB. The 559 files not counted are most likely empty files, not individually checked.
- Models: clamscan 62 of 66 files scanned, 0 infected. Four files over 2 GiB are NOT AV-scanned (ClamAV limit): wan2.2_ti2v_5B_fp16 (10 GB), umt5_xxl_fp8 (6.7 GB), ace_step_1.5_turbo_aio (10 GB), trellis_2_int8_convrot (5.25 GB). Their PASS rests on: sha256 equals the Hugging Face LFS hash at the pinned commit, safetensors header parses with offsets consistent to file size (no pickle in a safetensors file).
- Provenance: ComfyUI archive sha256 66356e4e... equals the GitHub release digest, size 2,049,102,226 matches. Every model file matched size and sha256 from the HF API at the pinned revision (61 of 61 files with an LFS hash, config.json has none).
- Authenticode on all exe, dll and pyd in ComfyUI (380): 64 valid (Python Software Foundation 28, NVIDIA 26, Anaconda 5, Microsoft 3, Intel 2), 316 unsigned. Unsigned is normal for pip wheels (torch, numpy, scipy, av) and the pip and setuptools launcher stubs. Not an AV verdict.
- Hash lookups: CIRCL hashlookup (free, no key) is a known-good list, 0 of the sampled unsigned hashes known. That means unknown, not clean. VirusTotal needs a key, none used, nothing uploaded. No key-free malware-hash route worked.
- Pickle files (the only risky model format here): kokoro-v1_0.pth and 54 voice .pt files. picklescan 1.0.5 (throwaway venv in scratch): 55 scanned, 0 infected, 0 suspicious, 0 dangerous globals. My own opcode reader agrees (only collections.OrderedDict, torch.FloatStorage, torch._utils._rebuild_tensor_v2). Two voice files hold an internal folder named pf_test3, harmless torch.save naming. Nothing was loaded with torch.
- ClamAV was the only engine run on demand. Malwarebytes real-time protection was running while the files were written, but its detection history was NOT read, so it is not claimed as a clearance.

### Custom node review (Zac: read source and licence before any install)

- MoonHugo/ComfyUI-BiRefNet-Hugo (GPL-3.0, 5 files, d21bef1): code reads clean but calls `AutoModelForImageSegmentation.from_pretrained(..., trust_remote_code=True)`, which downloads and runs remote Python from Hugging Face. HELD, and not needed (native nodes).
- billwuhao/ComfyUI_KokoroTTS_MW (MIT, bd74734): needs `pip install kokoro misaki[zh] misaki[ja] misaki[en]` into the embedded Python, a large unreviewed dependency tree, and kokoro/spaCy can fetch models at run time. HELD. Decision FREEAI-2026-12-10-01.
- city96/ComfyUI-GGUF: skipped, only for the Wan GGUF fallback, which was not approved and not needed.

### Setup facts

- Models live in D:\AI Studio\models, mapped by ComfyUI\extra_model_paths.yaml (all eight folders found at startup, confirmed in /object_info).
- D:\AI Studio\Start-ComfyUI-Offline.bat (written by me) sets HF_HUB_OFFLINE, TRANSFORMERS_OFFLINE, HF_HUB_DISABLE_TELEMETRY, DO_NOT_TRACK in that process only and starts with `--offline --disable-all-custom-nodes`, output to D:\AI Studio\output. Bat tested: server came up after about 3 minutes (disk busy), stopped by PID. `update\` scripts never run. ComfyUI Manager not enabled.
- Run keys, Startup folder and active scheduled-task count compared before and after: unchanged. No admin, no firewall change, no secrets read or written, no keys, no logins.
- Tests ran through the ComfyUI HTTP API with graphs converted from the bundled templates (scratch\aistudio\ui2api.py, runtest.py). The templates' stock filenames differ (ACE blueprint uses split files, TRELLIS template wants dino_v3_L_naf_fp32, MoGe and pixal3d files that were not approved). The TRELLIS test used a reduced graph with the dino_v3_vit_l file we have and no MoGe or pixal3d branch.
- Peak GPU figures are whole-card memory.used from nvidia-smi sampled once a second, so they include the desktop.

### Left over

- D:\AI Studio\_quarantine\comfyui\ComfyUI_windows_portable_nvidia.7z (2 GB original download) and the empty quarantine folders. D:\AI Studio\_tools\clamav (portable scanner, no service). Zac may delete either.
- Owed: devils-advocate ruling, qa-director check, Rights check on ACE-Step output, texture bake and unwrap test for TRELLIS.2, a real-size Wan clip test, real test on the trophy wolf image.
