"""Voice test on the Mac: Qwen3-TTS CustomVoice on the Apple GPU (MPS). Written on the PC, not yet run on a Mac.
This is the PC script D:\\AI Studio\\voice\\say.py with ONE line changed: device_map cuda:0 -> mps. Same dtype as the PC (bfloat16)
first; float16 and float32 are retries (the Mac pull request 345 for Qwen3-TTS falls back to float16 on MPS).
usage (run through mac_guard.py cmd): python say_mac.py MODEL_DIR OUT_DIR
Env: QWEN_DTYPE=bfloat16 (default, same as the PC) then float16, then float32 as separate logged retries.
Prints a marker line at each stage so the guard can tell a stall from slow work.
"""
import os, sys, time, resource
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

model_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
LINE = "Stone walls, sleeping guards. The castle already belongs to me."
STYLE = ("Very low-pitched, deep chest voice, gravelly and raspy. Slow, measured pace with pauses. "
         "Near whisper that drops to a low growl. Cold, calm and menacing.")
dtype = {"bfloat16": torch.bfloat16, "float16": torch.float16, "float32": torch.float32}[os.environ.get("QWEN_DTYPE", "bfloat16")]
print("STAGE start dtype", dtype, "mps available", torch.backends.mps.is_available(), flush=True)

t = time.time()
m = Qwen3TTSModel.from_pretrained(model_dir, device_map="mps", dtype=dtype, attn_implementation="sdpa")
print("STAGE loaded in", round(time.time() - t, 1), "s; mps allocated MB", round(torch.mps.current_allocated_memory() / 1e6), flush=True)

runs = [("ryan_plain_1", ""), ("ryan_style", STYLE), ("ryan_plain_2", "")]
for tag, style in runs:
    torch.manual_seed(1234)
    kw = dict(text=LINE, language="English", speaker="Ryan")
    if style:
        kw["instruct"] = style
    print("STAGE generating", tag, flush=True)
    t = time.time()
    w, sr = m.generate_custom_voice(**kw)
    dt = time.time() - t
    a = w[0]
    nan = bool((a != a).any())
    path = os.path.join(out_dir, "qwen_mac_%s.wav" % tag)
    sf.write(path, a, sr)
    peak = float(abs(a).max()); rms = float((a.astype("float64") ** 2).mean() ** 0.5)
    print("RESULT", tag, "render_s", round(dt, 2), "audio_s", round(len(a) / sr, 2), "peak", round(peak, 3),
          "rms", round(rms, 4), "has_nan", nan, "mps_driver_MB", round(torch.mps.driver_allocated_memory() / 1e6), flush=True)
print("PEAK_RSS_MB", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6), "(bytes/1e6, macOS reports bytes)", flush=True)
print("STAGE done", flush=True)
