"""Crypto watcher GUARD. Reads the watcher's state file and Task Scheduler. Never edits the watcher, its code, config or data.
Writes only Investing\\crypto-guard\\. No keys, no network, no orders.
Does: (1) detect and log gaps (watcher silent too long), (2) flag open paper positions while the watcher is silent,
(3) optionally start the watcher task if it is NOT running (auto_restart, default OFF until Zac says yes, TRADING-2026-12-14-01)."""
import json, os, subprocess, sys, time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "Investing", "crypto-guard"))
WATCH_STATE = os.path.abspath(os.path.join(HERE, "..", "..", "Investing", "watch-week", "crypto", "state.json"))
TASK = "WKT-Crypto-Watcher"

def parse_z(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()

def open_positions(state):
    out = {}
    for name, led in (state.get("ledgers") or {}).items():
        p = led.get("positions")
        n = len(p) if isinstance(p, (list, dict)) else int(p or 0)
        if n:
            out[name] = n
    return out

def assess(state, now, cfg):
    """Pure function. Returns a dict describing the situation."""
    last = parse_z(state["last_scan"]) if state.get("last_scan") else None
    age = None if last is None else now - last
    stale = last is None or age > cfg["stale_minutes"] * 60
    pos = open_positions(state)
    return {"last_scan_age_min": None if age is None else round(age / 60, 1), "stale": stale, "open_positions": pos,
            "unprotected": bool(stale and pos)}

def task_state():
    r = subprocess.run(["powershell", "-NoProfile", "-Command", f"(Get-ScheduledTask -TaskName '{TASK}').State"],
                       capture_output=True, text=True, timeout=30)
    return r.stdout.strip()

def start_task():
    subprocess.run(["powershell", "-NoProfile", "-Command", f"Start-ScheduledTask -TaskName '{TASK}'"], capture_output=True, text=True, timeout=30)

def decide(a, tstate, cfg):
    """Returns (event, restart). Never kills a running task (only flags it HUNG)."""
    if not a["stale"]:
        return "OK", False
    if tstate == "Running":
        return "STALE_BUT_TASK_RUNNING (possible hang, no kill)", False
    return "STALE_TASK_NOT_RUNNING", bool(cfg["auto_restart"])

def main():
    with open(os.path.join(HERE, "config.json")) as fh:
        cfg = json.load(fh)
    os.makedirs(OUT, exist_ok=True)
    now = time.time()
    try:
        with open(WATCH_STATE) as fh:
            state = json.load(fh)
    except Exception as e:
        state = {}
        err = f"{type(e).__name__}"
    else:
        err = None
    a = assess(state, now, cfg)
    try:
        ts = task_state()
    except Exception as e:
        ts = f"unknown ({type(e).__name__})"
    event, restart = decide(a, ts, cfg)
    if err:
        event = "STATE_FILE_UNREADABLE " + err
    started = False
    if restart:
        try:
            start_task(); started = True
        except Exception as e:
            event += f" restart failed {type(e).__name__}"
    line = {"t_utc": datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "event": event, "task_state": ts,
            "restart_started": started, "auto_restart_setting": cfg["auto_restart"], **a}
    sp = os.path.join(OUT, "guard-state.json")
    prev = {}
    if os.path.exists(sp):
        try:
            prev = json.load(open(sp))
        except Exception:
            prev = {}
    changed = prev.get("event") != event or prev.get("unprotected") != a["unprotected"]
    if changed or started:  # log changes only, so the file stays small
        with open(os.path.join(OUT, "guard-log.jsonl"), "a") as fh:
            fh.write(json.dumps(line) + "\n")
    with open(sp, "w") as fh:
        json.dump(line, fh, indent=1)
    flag = os.path.join(OUT, "UNPROTECTED-OPEN-POSITIONS.flag")
    if a["unprotected"]:
        with open(flag, "w") as fh:
            fh.write(json.dumps(line, indent=1))
    elif os.path.exists(flag):
        os.remove(flag)

if __name__ == "__main__":
    main()
