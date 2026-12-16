#!/usr/bin/env python3
"""Mac job guard. Python standard library only. Written on the Windows PC, NOT yet run on a Mac:
run `python3 mac_guard.py probe` first in every job; if it fails, STOP the job.

It watches memory, swap, disk and stalls while a job step runs, and kills ONLY the process the
job started (by PID). It never kills anything else.

Modes
  probe                      print memory, swap, disk readings; exit 0 only if every reading parsed
  cmd   [opts] -- command    run a command, stop it on a guard trip or a stall (no new output)
  comfy [opts]               send one ComfyUI graph to 127.0.0.1:8188, watch it, stop the server on a trip
  (ace_gen.py imports this file for the music job)

Guards (defaults, change with options): free memory under 6 percent of RAM (about 1 GB of 16 GB),
swap growth over 3072 MB in 30 s, swap used over 12288 MB, free disk under --disk-min GB,
no new output for --stall seconds.
Memory notes: the free-memory gate uses memory_pressure's free percentage, which counts reclaimable pages, so it is a proxy for 'free memory under 1 GB'.
The vm_stat figure (active + wired + compressed) is reported as the peak 'memory used' estimate; process RSS can undercount Metal buffers and is secondary.
Exit codes: 0 ok, 2 step failed, 3 guard trip, 4 stall, 5 probe failed.
"""
import argparse, json, os, re, shutil, signal, subprocess, sys, threading, time, urllib.request, urllib.error

FREE_MIN_PCT = 6
SWAP_RATE_MB = 3072     # growth inside SWAP_WINDOW seconds
SWAP_WINDOW = 30
SWAP_ABS_MB = 12288


def sh(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return ""


def parse_free_pct(text):
    m = re.search(r"free percentage:\s*(\d+)%", text)
    return int(m.group(1)) if m else None


def parse_swap_used_mb(text):
    m = re.search(r"used = ([\d.]+)([MGK])", text)
    if not m:
        return None
    v = float(m.group(1))
    return v * {"K": 1 / 1024, "M": 1, "G": 1024}[m.group(2)]


def free_pct():
    return parse_free_pct(sh(["memory_pressure"]))


def swap_used_mb():
    return parse_swap_used_mb(sh(["sysctl", "-n", "vm.swapusage"]))


def parse_vm_used_gb(text):
    """active + wired + compressed pages, in GB. Close to Activity Monitor 'Memory Used' but includes some file cache, so a high figure is an upper estimate."""
    m = re.search(r"page size of (\d+) bytes", text)
    ps = int(m.group(1)) if m else 16384
    tot = 0
    for key in ("Pages active", "Pages wired down", "Pages occupied by compressor"):
        mm = re.search(key + r":\s+(\d+)", text)
        if not mm:
            return None
        tot += int(mm.group(1))
    return tot * ps / 1e9


def vm_used_gb():
    return parse_vm_used_gb(sh(["vm_stat"]))


def disk_free_gb():
    return shutil.disk_usage(os.path.expanduser("~")).free / 1e9   # decimal GB


def rss_mb(pid):
    out = sh(["ps", "-o", "rss=", "-p", str(pid)]).strip()
    return int(out) / 1024 if out.isdigit() else 0.0


class Watch:
    def __init__(self, disk_min):
        self.disk_min = disk_min
        self.t0 = time.time()
        self.swap_hist = []
        self.min_free_pct = 100
        self.max_swap_mb = 0.0
        self.peak_rss_mb = 0.0
        self.min_disk_gb = 1e9
        self.peak_used_gb = 0.0
        self.base_swap = swap_used_mb() or 0.0
        self.samples = 0

    def sample(self, pid=None):
        """Take one reading. Returns a trip reason string, or None."""
        f, s, d = free_pct(), swap_used_mb(), disk_free_gb()
        now = time.time()
        self.samples += 1
        if pid:
            self.peak_rss_mb = max(self.peak_rss_mb, rss_mb(pid))
        self.min_disk_gb = min(self.min_disk_gb, d)
        u = vm_used_gb()
        if u is not None:
            self.peak_used_gb = max(self.peak_used_gb, u)
        if d < self.disk_min:
            return "free disk %.1f GB is under %s GB" % (d, self.disk_min)
        if f is not None:
            self.min_free_pct = min(self.min_free_pct, f)
            if f < FREE_MIN_PCT:
                return "free memory %d percent is under %d percent (about 1 GB)" % (f, FREE_MIN_PCT)
        if s is not None:
            self.max_swap_mb = max(self.max_swap_mb, s)
            self.swap_hist.append((now, s))
            self.swap_hist = [(t, v) for (t, v) in self.swap_hist if now - t <= SWAP_WINDOW]
            if self.swap_hist and s - self.swap_hist[0][1] > SWAP_RATE_MB:
                return "swap grew %.0f MB in %d s (thrashing)" % (s - self.swap_hist[0][1], SWAP_WINDOW)
            if s > SWAP_ABS_MB:
                return "swap used %.0f MB is over %d MB" % (s, SWAP_ABS_MB)
        return None

    def summary(self):
        return {
            "wall_s": round(time.time() - self.t0, 1),
            "peak_vm_used_gb_active_wired_compressed": round(self.peak_used_gb, 1),
            "peak_rss_mb_of_watched_process_secondary": round(self.peak_rss_mb),
            "min_free_memory_pct": self.min_free_pct,
            "min_free_memory_gb_approx": round(self.min_free_pct * 16 / 100, 1),
            "swap_used_mb_at_start": round(self.base_swap),
            "max_swap_used_mb": round(self.max_swap_mb),
            "min_free_disk_gb": round(self.min_disk_gb, 1),
            "samples": self.samples,
        }


def kill_pid(pid):
    """Stop ONE process by PID, politely first."""
    try:
        os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    for _ in range(20):
        time.sleep(0.5)
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return
    try:
        os.kill(pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def post_json(url, obj, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(obj).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def get_json(url, timeout=30):
    return json.load(urllib.request.urlopen(url, timeout=timeout))


def finish(w, status, reason, extra=None, summary_path=None):
    s = w.summary()
    s.update({"status": status, "reason": reason})
    if extra:
        s.update(extra)
    print("GUARD_SUMMARY " + json.dumps(s))
    if summary_path:
        with open(summary_path, "a") as fh:
            fh.write(json.dumps(s) + "\n")
    return {"ok": 0, "failed": 2, "trip": 3, "stall": 4}[status]


def mode_probe(a):
    f, s, d = free_pct(), swap_used_mb(), disk_free_gb()
    print("free_memory_pct", f, "swap_used_mb", s, "disk_free_gb", round(d, 1))
    return 0 if (f is not None and s is not None) else 5


def mode_cmd(a):
    cmd = a.rest[1:] if a.rest and a.rest[0] == "--" else a.rest
    w = Watch(a.disk_min)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    last = [time.time()]
    log = open(a.log, "a") if a.log else None

    def pump():
        for line in p.stdout:
            last[0] = time.time()
            sys.stdout.write(line)
            sys.stdout.flush()
            if log:
                log.write(line)
                log.flush()
    t = threading.Thread(target=pump, daemon=True)
    t.start()
    while p.poll() is None:
        time.sleep(3)
        trip = w.sample(p.pid)
        if trip:
            kill_pid(p.pid)
            return finish(w, "trip", trip, {"killed_pid": p.pid}, a.summary)
        if time.time() - last[0] > a.stall:
            kill_pid(p.pid)
            return finish(w, "stall", "no new output for %d s" % a.stall, {"killed_pid": p.pid}, a.summary)
    t.join(5)
    return finish(w, "ok" if p.returncode == 0 else "failed", "exit code %s" % p.returncode, None, a.summary)


def mode_comfy(a):
    base = "http://127.0.0.1:%d" % a.port
    g = json.load(open(a.graph))
    for item in a.patch or []:
        k, v = item.split("=", 1)
        nid, inp = k.split(".", 1)
        try:
            v = json.loads(v)
        except Exception:
            pass
        g[nid]["inputs"][inp] = v
    server_pid = int(open(a.server_pid_file).read().strip())
    w = Watch(a.disk_min)
    try:
        r = post_json(base + "/prompt", {"prompt": g})
    except urllib.error.HTTPError as e:
        print("REJECTED", e.read().decode()[:2000])
        return finish(w, "failed", "graph rejected by server", None, a.summary)
    pid_ = r["prompt_id"]
    print("prompt_id", pid_)
    last_size, last_change = -1, time.time()
    while True:
        time.sleep(3)
        trip = w.sample(server_pid)
        if trip:
            try:
                post_json(base + "/interrupt", {})
            except Exception:
                pass
            kill_pid(server_pid)
            return finish(w, "trip", trip, {"killed_pid": server_pid}, a.summary)
        size = os.path.getsize(a.log) if a.log and os.path.exists(a.log) else 0
        if size != last_size:
            last_size, last_change = size, time.time()
        over_cap = a.max_total > 0 and time.time() - w.t0 > a.max_total
        if time.time() - last_change > a.stall or over_cap:
            why = "server log silent for %d s" % a.stall if time.time() - last_change > a.stall else "TOTAL TIME CAP %d s reached (still progressing, not a stall)" % a.max_total
            try:
                post_json(base + "/interrupt", {})
            except Exception:
                pass
            kill_pid(server_pid)
            return finish(w, "stall", why, {"killed_pid": server_pid}, a.summary)
        try:
            h = get_json(base + "/history/" + pid_)
        except Exception:
            continue
        if pid_ in h:
            st = h[pid_]["status"]
            msgs = [m[1] for m in st.get("messages", []) if m[0] == "execution_error"]
            outs = h[pid_].get("outputs", {})
            print("outputs", json.dumps(outs)[:800])
            if msgs:
                print("EXECUTION_ERROR", json.dumps(msgs)[:2000])
            ok = st.get("status_str") == "success"
            return finish(w, "ok" if ok else "failed", st.get("status_str"), {"outputs": outs}, a.summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["probe", "cmd", "comfy"])
    ap.add_argument("--disk-min", type=float, default=30)
    ap.add_argument("--stall", type=int, default=300)
    ap.add_argument("--max-total", type=int, default=0, help="0 = no cap")
    ap.add_argument("--log")
    ap.add_argument("--summary")
    ap.add_argument("--graph")
    ap.add_argument("--patch", action="append")
    ap.add_argument("--port", type=int, default=8188)
    ap.add_argument("--server-pid-file")
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    sys.exit({"probe": mode_probe, "cmd": mode_cmd, "comfy": mode_comfy}[a.mode](a))


if __name__ == "__main__":
    main()
