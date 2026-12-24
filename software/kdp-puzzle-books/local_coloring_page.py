"""Make coloring page art on the local ComfyUI (Z-Image-Turbo, free, offline).

Start D:\\AI Studio\\Start-ComfyUI-Offline.bat first. Needs Pillow, numpy, scipy.

  python local_coloring_page.py gen  "<prompt>" <prefix> <seed> [<seed> ...]
  python local_coloring_page.py page <raw.png> <out.png>
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

API = "http://127.0.0.1:8188"
OUT = Path(r"D:\AI Studio\output")


def graph(prompt, prefix, seed):
    n = lambda c, **i: {"class_type": c, "inputs": i}
    return {
        "1": n("UNETLoader", unet_name="z_image_turbo_int8_convrot.safetensors", weight_dtype="default"),
        "2": n("CLIPLoader", clip_name="qwen_3_4b_fp8_mixed.safetensors", type="lumina2"),
        "3": n("VAELoader", vae_name="ae.safetensors"),
        "4": n("CLIPTextEncode", text=prompt, clip=["2", 0]),
        "5": n("ConditioningZeroOut", conditioning=["4", 0]),
        "6": n("EmptySD3LatentImage", width=1184, height=1536, batch_size=1),
        "7": n("ModelSamplingAuraFlow", model=["1", 0], shift=3),
        "8": n("KSampler", model=["7", 0], positive=["4", 0], negative=["5", 0], latent_image=["6", 0],
               seed=seed, steps=8, cfg=1, sampler_name="res_multistep", scheduler="simple", denoise=1),
        "9": n("VAEDecode", samples=["8", 0], vae=["3", 0]),
        "10": n("SaveImage", images=["9", 0], filename_prefix=prefix),
    }


def call(path, data=None):
    req = urllib.request.Request(API + path, json.dumps(data).encode() if data else None,
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def generate(prompt, prefix, seeds):
    for seed in seeds:
        start = time.time()
        pid = call("/prompt", {"prompt": graph(prompt, prefix, seed)})["prompt_id"]
        while not (hist := call("/history/" + pid)):
            time.sleep(3)
        item = hist[pid]
        if item["status"]["status_str"] != "success":
            sys.exit(json.dumps(item["status"])[:3000])
        name = item["outputs"]["10"]["images"][0]["filename"]
        print(f"seed {seed}: {OUT / name}  {time.time() - start:.0f} s", flush=True)


def page(src, dst, threshold=150, min_speck=120):
    """Upscale, force pure black and white, drop specks, centre on 8.5x11 at 300 dpi."""
    import numpy as np
    from PIL import Image
    from scipy import ndimage

    dst = Path(dst)
    if dst.exists():
        sys.exit(f"{dst} already exists, not overwritten")
    im = Image.open(src).convert("L")
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    black = np.asarray(im) < threshold
    ys, xs = np.nonzero(black)
    im = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    # 0.5 inch margin on every side
    scale = min((2550 - 300) / im.width, (3300 - 300) / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    black = np.asarray(im) < threshold
    labels, _ = ndimage.label(black)
    sizes = np.bincount(labels.ravel())
    black &= sizes[labels] >= min_speck
    canvas = Image.new("L", (2550, 3300), 255)
    canvas.paste(Image.fromarray(np.where(black, 0, 255).astype("uint8")),
                 ((2550 - im.width) // 2, (3300 - im.height) // 2))
    canvas.convert("1", dither=Image.Dither.NONE).save(dst, dpi=(300, 300))
    print(f"saved {dst}, black {black.mean():.1%} of art area")


if __name__ == "__main__":
    if sys.argv[1] == "gen":
        generate(sys.argv[2], sys.argv[3], [int(s) for s in sys.argv[4:]])
    else:
        page(sys.argv[2], sys.argv[3])
