#!/usr/bin/env python3
"""Write a Wan 2.2 5B text-to-video ComfyUI graph (API format). Standard library only.
Same nodes and settings as the PC test (Wan22ImageToVideoLatent, shift 8, cfg 5, 20 steps, 24 fps)
with ONE Mac change: sampler euler instead of uni_pc (ComfyUI issue 16573: uni_pc blows out colours on Mac).

usage: make_wan_graph.py OUT.json WIDTH HEIGHT FRAMES SEED PREFIX PROMPT_TEXT_FILE [tiled]
Frames must be 4n+1 (17, 25, 49). Width and height multiples of 16 (these job sizes are).
Add the word tiled as the last argument to use VAEDecodeTiled (tile 512, overlap 64, temporal 32, overlap 8).
"""
import json, sys

NEG = "色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走"


def main():
    out, w, h, n, seed, prefix, pf = sys.argv[1:8]
    tiled = len(sys.argv) > 8 and sys.argv[8] == "tiled"
    prompt = open(pf, encoding="utf-8").read().strip()
    g = {
        "37": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_fp16.safetensors", "weight_dtype": "default"}},
        "38": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "39": {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "48": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["37", 0], "shift": 8}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["38", 0]}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["38", 0]}},
        "55": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["39", 0], "width": int(w), "height": int(h), "length": int(n), "batch_size": 1}},
        "3": {"class_type": "KSampler", "inputs": {"model": ["48", 0], "seed": int(seed), "steps": 20, "cfg": 5, "sampler_name": "euler", "scheduler": "simple", "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["55", 0], "denoise": 1}},
        "57": {"class_type": "CreateVideo", "inputs": {"images": ["8", 0], "fps": 24}},
        "58": {"class_type": "SaveVideo", "inputs": {"video": ["57", 0], "filename_prefix": prefix, "format": "auto", "format.codec": "auto"}},
    }
    if tiled:
        g["8"] = {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["3", 0], "vae": ["39", 0], "tile_size": 512, "overlap": 64, "temporal_size": 32, "temporal_overlap": 8}}
    else:
        g["8"] = {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["39", 0]}}
    json.dump(g, open(out, "w"), indent=1)
    print("wrote", out, w, h, n, "frames, seed", seed, "tiled" if tiled else "plain decode")


main()
