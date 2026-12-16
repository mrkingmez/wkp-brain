"""Proxy numbers for 'is this video clip melting or banding'. Needs ffmpeg (brew). Standard library only.
usage: frame_stats.py CLIP.mp4 STRIP.jpg
Prints frame count, size, and per-frame saturation (SATAVG) and brightness (YAVG) from ffmpeg's signalstats for the first,
middle, last frame and the maximum; writes a 6-frame contact strip as a small jpg. These are proxies only: the 'clean' call is
made by looking at the strip. A saturation climb of more than 1.5 times from first to last frame is flagged SUSPECT."""
import re, subprocess, sys
clip, strip = sys.argv[1], sys.argv[2]
probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=width,height,nb_read_frames,codec_name", "-of", "default=nw=1", clip], capture_output=True, text=True).stdout
print(probe.strip())
n = int((re.search(r"nb_read_frames=(\d+)", probe) or [0, 0])[1])
out = subprocess.run(["ffmpeg", "-v", "error", "-i", clip, "-vf", "signalstats,metadata=print:file=-", "-f", "null", "-"],
                     capture_output=True, text=True).stdout
sat = [float(x) for x in re.findall(r"lavfi.signalstats.SATAVG=([\d.]+)", out)]
yav = [float(x) for x in re.findall(r"lavfi.signalstats.YAVG=([\d.]+)", out)]
if sat:
    print("frames_measured", len(sat), "SATAVG first/mid/last/max", sat[0], sat[len(sat)//2], sat[-1], max(sat))
    print("YAVG first/mid/last", yav[0], yav[len(yav)//2], yav[-1])
    ratio = sat[-1] / sat[0] if sat[0] else 0
    print("saturation last/first ratio", round(ratio, 2), "SUSPECT" if ratio > 1.5 else "no big climb")
k = max(n // 6, 1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-vf", "thumbnail=%d,scale=320:-2,tile=6x1" % k, "-frames:v", "1", "-q:v", "5", strip])
print("strip", strip)
