"""Smooth still move for Ian trailer (2026-12-03). Per-frame float affine, single Lanczos4 resample from the original, 16-bit pipe to ffmpeg."""
import sys, subprocess, numpy as np, cv2
SRC = sys.argv[1]; OUT_DIR = sys.argv[2]
N, FPS, W, H = 66, 24, 1920, 1080
BAND_Y, BAND_H = 133, 814          # matches v1 letterbox rows 133..946
img = cv2.imread(SRC, cv2.IMREAD_COLOR).astype(np.float32)
sh, sw = img.shape[:2]
k = W / sw                          # 1.2121 base fit to width
def ease(u, mix=0.6):               # blend of smoothstep and linear: soft ends, never fully stops
    s = u*u*u*(u*(6*u-15)+10)
    return mix*s + (1-mix)*u
def frame(scale, ax, ay, ox, oy):
    # screen = (src - a)*k*scale + a_screen + offset ; a is an anchor in source px, a_screen its place at scale 1
    M = np.array([[k*scale, 0, ax*k - ax*k*scale + ox],
                  [0, k*scale, ay*k - ay*k*scale + oy]], np.float32)
    band = cv2.warpAffine(img, M, (W, BAND_H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    out = np.zeros((H, W, 3), np.float32); out[BAND_Y:BAND_Y+BAND_H] = band
    return out
def push(i):
    e = ease(i/(N-1)); s = 1.0 + 0.10*e
    return frame(s, 0.52*sw, 0.50*sh, 0, 0)
def drift(i):
    e = ease(i/(N-1)); s = 1.07
    extra_x = W*(s-1); extra_y = BAND_H*(s-1)
    # window top-left moves from (0.10,0.15) to (0.90,0.85) of the spare room: diagonal down-right
    px = extra_x*(0.10+0.80*e); py = extra_y*(0.15+0.70*e)
    # screen = (src*k)*s - p  (anchor at origin)
    M = np.array([[k*s, 0, -px],[0, k*s, -py]], np.float32)
    band = cv2.warpAffine(img, M, (W, BAND_H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    out = np.zeros((H, W, 3), np.float32); out[BAND_Y:BAND_Y+BAND_H] = band
    return out
for name, fn in (("A-pushin", push), ("B-drift", drift)):
    base = f"{OUT_DIR}/Ian-Still-FatherSon-{name}-2s75-1920x1080-24p-v1"
    cmds = [
      ["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr48le","-s",f"{W}x{H}","-r","24","-i","-",
       "-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","slow","-crf","12","-profile:v","high",
       "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",base+"-h264.mp4"],
      ["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr48le","-s",f"{W}x{H}","-r","24","-i","-",
       "-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv422p10le","-c:v","prores_ks","-profile:v","3","-vendor","apl0",
       "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",base+"-prores422hq.mov"]]
    procs = [subprocess.Popen(c, stdin=subprocess.PIPE) for c in cmds]
    for i in range(N):
        f = fn(i)
        raw = np.clip(f*257.0+0.5, 0, 65535).astype(np.uint16).tobytes()
        for p in procs: p.stdin.write(raw)
    for p in procs: p.stdin.close(); p.wait()
    print(name, "done")
