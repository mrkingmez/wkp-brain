"""Serves the dashboard static page and the current state.json snapshot
on localhost. Never calls MFL, ESPN, or anything else -- it only reads
files poller.py already wrote. Refreshing the browser costs zero
external API calls, on purpose (see SUNDAY-DASHBOARD-BUILD.md Section 1:
"the browser must never trigger a data pull").
"""
import http.server
import json
import os
import socketserver
import subprocess
import sys
import time
from pathlib import Path

import config
import dfs_entries
import dfs_week
import dfs_live

STATIC_DIR = config.DASHBOARD_DIR / "static"


def _poller_pid_alive() -> int | None:
    """Returns the poller's PID if config.POLLER_PID_FILE names a process
    that's actually still running, else None. Checked via `tasklist`
    (Windows) rather than trusting the file's mere existence -- a
    crashed poller can leave a stale PID file behind."""
    if not config.POLLER_PID_FILE.exists():
        return None
    try:
        pid = int(config.POLLER_PID_FILE.read_text(encoding="utf-8").strip())
    except (ValueError, OSError):
        return None
    result = subprocess.run(
        ["tasklist", "/FI", f"PID eq {pid}"], capture_output=True, text=True, timeout=10
    )
    return pid if str(pid) in result.stdout else None


def _ensure_poller_running():
    pid = _poller_pid_alive()
    if pid:
        print(f"Poller already running (PID {pid}) -- not starting a second one.", flush=True)
        return

    print("No live poller found -- starting one now (separate process, own console window).", flush=True)
    subprocess.Popen(
        [sys.executable, str(config.DASHBOARD_DIR / "poller.py")],
        cwd=str(config.DASHBOARD_DIR),
        creationflags=subprocess.CREATE_NEW_CONSOLE,
    )
    # Give it a moment to write the PID file before reporting back --
    # confirms it actually started rather than just assuming Popen succeeded.
    for _ in range(20):
        time.sleep(0.5)
        if _poller_pid_alive():
            print(f"Poller confirmed running (PID {_poller_pid_alive()}).", flush=True)
            return
    print("WARNING: poller.py was launched but no PID file appeared after 10s -- check its console window.", flush=True)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def _host_ok(self):
        # exact Host match (name and port), blocks DNS-rebinding style requests
        allowed = {f"localhost:{config.PORT}", f"127.0.0.1:{config.PORT}"}
        return (self.headers.get("Host") or "").lower() in allowed

    def _origin_ok(self):
        origin = self.headers.get("Origin")
        if not origin:
            return True
        return origin.lower() in {f"http://localhost:{config.PORT}", f"http://127.0.0.1:{config.PORT}"}

    def do_GET(self):
        if not self._host_ok():
            self._json(403, {"error": "not allowed"})
            return
        if self.path == "/state.json":
            self._serve_state()
            return
        if self.path.split("?")[0] == "/api/dfs":
            from urllib.parse import urlparse, parse_qs
            q = parse_qs(urlparse(self.path).query)
            self._json(200, dfs_entries.entries((q.get("date") or [None])[0]))
            return
        if self.path.split("?")[0] == "/api/dfs/weeks":
            self._json(200, self._weeks())
            return
        if self.path.split("?")[0] == "/api/dfs/week":
            from urllib.parse import urlparse, parse_qs
            q = parse_qs(urlparse(self.path).query)
            try:
                n = int((q.get("n") or [""])[0] or (self._weeks()["default"] or 0))
                self._json(200, dfs_week.week_view(n))
            except ValueError as e:
                self._json(400, {"error": str(e)})
            return
        if self.path.split("?")[0] == "/api/dfs/live":
            self._json(200, self._live())
            return
        if self.path.split("?")[0] == "/api/scoreboard/day":
            import scoreboard_day
            self._json(200, scoreboard_day.panel())
            return
        if self.path.split("?")[0] == "/api/bowl":
            import bowl_panel
            self._json(200, bowl_panel.panel())
            return
        if self.path.split("?")[0] == "/api/fantasy":
            import fantasy_panel
            self._json(200, fantasy_panel.all_())
            return
        if self.path == "/api/dfs/lines":
            self._json(200, dfs_entries.lines())
            return
        super().do_GET()

    def _weeks(self):
        """Week folders on disk, newest first. Default = the latest existing Week N folder."""
        ws = dfs_week.weeks()
        try:
            sw = json.loads(config.STATE_PATH.read_text(encoding="utf-8")).get("week")
        except (OSError, ValueError):
            sw = None
        return {"weeks": ws, "default": ws[0] if ws else None, "state_week": sw, "root": str(dfs_week.DK_ROOT)}

    def _live(self):
        """dfs_live.json (written by poller.py) plus DK's official points from a standings export, if one is in the week folder."""
        try:
            d = json.loads(dfs_live.LIVE_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"error": "no dfs_live.json yet (the poller writes it while games are live)", "entries": []}
        try:
            wv = dfs_week.week_view(d.get("week"))
            off = {e["entry_id"]: e.get("result") for e in wv.get("entries", [])}
            for e in d.get("entries", []):
                r = off.get(e["entry_id"])
                if r:
                    e["dk_points"], e["dk_rank"], e["dk_total"] = r.get("points"), r.get("rank"), r.get("total")
                    e["dk_file"] = r.get("file")
                    if r.get("points") is not None:
                        e["diff"] = round(e["total"] - r["points"], 2)
        except Exception as ex:
            d.setdefault("notes", []).append(f"DK standings not merged: {ex}")
        return d

    def _json(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        # Only the DFS entry form writes anything, and only to the local tracker csv (backup first).
        ctype = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        if self.path not in ("/api/dfs", "/api/dfs/manual") or not self._host_ok() or not self._origin_ok():
            self._json(403, {"error": "not allowed"})
            return
        if ctype != "application/json":
            self._json(415, {"error": "Content-Type must be application/json"})
            return
        try:
            n = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(min(n, 20000)).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self._json(400, {"error": "bad request body"})
            return
        if self.path == "/api/dfs/manual":
            res, err = dfs_week.save_manual(data)
        else:
            res, err = dfs_entries.save_entry(data)
        if err:
            self._json(400, {"error": err})
        else:
            self._json(200, res)

    def _serve_state(self):
        if not config.STATE_PATH.exists():
            self.send_response(503)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"error": "state.json does not exist yet -- poller.py has not completed a cycle"}')
            return
        body = config.STATE_PATH.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass  # keep the console readable; poller.py already logs


def main():
    if not STATIC_DIR.exists():
        raise SystemExit(f"{STATIC_DIR} does not exist -- static assets missing.")
    if os.environ.get("DASHBOARD_NO_POLLER") != "1":  # set to 1 to serve the page without starting the poller (tests, DFS-only use)
        _ensure_poller_running()
    with socketserver.TCPServer(("127.0.0.1", config.PORT), Handler) as httpd:
        print(f"Sunday Dashboard serving at http://localhost:{config.PORT} (Ctrl+C to stop)", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
