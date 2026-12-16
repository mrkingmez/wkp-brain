#!/usr/bin/env python3
"""Send ONE music request to the local ACE-Step API server (127.0.0.1:8001), watch it with the
Mac guard, and download the result. Standard library only. Written on the PC, not yet run on a Mac.

usage: ace_gen.py SERVER_PID_FILE OUT_FILE SUMMARY_FILE LOG_FILE [thinking]
Request fields come from the maker's docs/en/API.md at the pinned commit (release_task, query_result,
/v1/audio). Same musical brief as the PC test (tags, [instrumental], 70 BPM, D minor, seed 77, 8 steps)
but 10 seconds. Stops the server (by the PID in SERVER_PID_FILE) on a guard trip or 5 minutes of silence.
"""
import json, os, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mac_guard as G

BASE = "http://127.0.0.1:8001"
TAGS = ("dark medieval, stealth, tense, suspense, cinematic underscore, instrumental, low drone, bowed cello tremolo, "
        "dulcimer plucks, muted frame drum, sparse heartbeat pulse, distant choir pad, minor key, slow burn, ominous, "
        "sparse, no vocals, loopable")


def main():
    pid_file, out, summ, log = sys.argv[1:5]
    thinking = len(sys.argv) > 5 and sys.argv[5] == "thinking"
    pid = int(open(pid_file).read().strip())
    w = G.Watch(30)
    body = {"prompt": TAGS, "lyrics": "[instrumental]", "audio_duration": 10, "inference_steps": 8,
            "thinking": thinking, "use_random_seed": False, "seed": 77, "bpm": 70, "key_scale": "D minor",
            "time_signature": "4", "vocal_language": "en", "audio_format": "flac"}
    if thinking:
        body["lm_backend"] = "mlx"   # request default is vllm; the Mac route is mlx
    try:
        r = G.post_json(BASE + "/release_task", body)
    except Exception as e:
        print("REJECTED", e)
        return G.finish(w, "failed", "release_task failed: %s" % e, None, summ)
    print("release_task reply", json.dumps(r)[:500])
    task = (r.get("data") or {}).get("task_id") or r.get("task_id")
    last_size, last_change = -1, time.time()
    while True:
        time.sleep(3)
        trip = w.sample(pid)
        if trip:
            G.kill_pid(pid)
            return G.finish(w, "trip", trip, {"killed_pid": pid}, summ)
        size = os.path.getsize(log) if os.path.exists(log) else 0
        if size != last_size:
            last_size, last_change = size, time.time()
        if time.time() - last_change > 300:
            G.kill_pid(pid)
            return G.finish(w, "stall", "server log silent for 300 s", {"killed_pid": pid}, summ)
        try:
            q = G.post_json(BASE + "/query_result", {"task_id_list": [task]})
        except Exception:
            continue
        item = (q.get("data") or [{}])[0]
        st = item.get("status")
        if st == 2:
            print("TASK FAILED", json.dumps(item)[:1500])
            return G.finish(w, "failed", "task status 2", None, summ)
        if st == 1:
            res = json.loads(item["result"])[0]
            print("result", json.dumps(res)[:600])
            url = BASE + res["file"] if res["file"].startswith("/") else res["file"]
            urllib.request.urlretrieve(url, out)
            return G.finish(w, "ok", "task status 1", {"file": out, "bytes": os.path.getsize(out)}, summ)


sys.exit(main())
