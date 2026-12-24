"""Tablet button deck: big buttons on an old tablet, actions run on this PC.

Home network only. Plain HTML forms (no JavaScript), so an Android 4.x
browser can run it. Only the actions listed in ACTIONS can run; the tablet
sends a short name, never a command or a path.

Run:  python deck.py      (or double-click Start-Tablet-Deck.bat)
It prints the address and a new PIN. It stops from the Stop button, Ctrl+C,
or after 2 hours with no taps.
"""
import argparse
import html
import ipaddress
import os
import secrets
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

PORT = 8791
IDLE_EXIT_SECONDS = 2 * 60 * 60
MAX_PIN_TRIES = 5


def _key(vk):
    def press():
        import ctypes
        ctypes.windll.user32.keybd_event(vk, 0, 1, 0)      # key down
        ctypes.windll.user32.keybd_event(vk, 0, 1 | 2, 0)  # key up
    return press


def _open(target):
    def go():
        os.startfile(target)
    return go


# name: (button label, what it does). Add a button by adding a line here.
ACTIONS = {
    "prev": ("Previous", _key(0xB1)),
    "play": ("Play / Pause", _key(0xB3)),
    "next": ("Next", _key(0xB0)),
    "vol_down": ("Volume -", _key(0xAE)),
    "mute": ("Mute", _key(0xAD)),
    "vol_up": ("Volume +", _key(0xAF)),
    "reports": ("WKP Reports", _open(r"D:\WKP Reports")),
    "wwd": ("WWD Folder", _open(r"L:\Winter Wolfs Den review show")),
    "studio": ("YouTube Studio", _open("https://studio.youtube.com")),
    "streamyard": ("StreamYard", _open("https://streamyard.com")),
}

PAGE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>WKP Deck</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{{background:#111;color:#eee;font-family:sans-serif;margin:8px;text-align:center}}
table{{width:100%;border-collapse:separate;border-spacing:8px;table-layout:fixed}}
button{{width:100%;height:90px;font-size:20px;background:#2b3a55;color:#fff;border:1px solid #6b7fa8;border-radius:8px}}
input{{font-size:28px;width:180px;text-align:center}}
.small{{height:50px;width:200px;background:#552b2b;font-size:16px}}
</style></head><body>{body}</body></html>"""


class Deck(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False  # on Windows, reuse would let a second copy share the port

    def __init__(self, host, port, pin, actions=ACTIONS):
        super().__init__((host, port), Handler)
        self.pin = pin
        self.actions = actions
        self.session = secrets.token_hex(16)
        self.bad_tries = 0
        self.last_tap = time.monotonic()
        self.lock = threading.Lock()
        self.net = ipaddress.ip_network(f"{host}/24", strict=False)

    def verify_request(self, request, client_address):
        return ipaddress.ip_address(client_address[0]) in self.net  # same home subnet only

    def stop(self):
        threading.Thread(target=self.shutdown, daemon=True).start()


class Handler(BaseHTTPRequestHandler):
    timeout = 10

    def log_message(self, *args):
        pass

    def _host_ok(self):
        host, port = self.server.server_address[:2]
        return self.headers.get("Host") == f"{host}:{port}"

    def _signed_in(self):
        want = f"deck={self.server.session}"
        return any(secrets.compare_digest(c.strip().encode("utf-8", "replace"), want.encode())
                   for c in self.headers.get("Cookie", "").split(";"))

    def _send(self, code, body, extra=()):
        data = PAGE.format(body=body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        for k, v in extra:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def _go_home(self, extra=()):
        self._send(303, "", [("Location", "/"), *extra])

    def _login_form(self, note=""):
        return (f"<h2>WKP Deck</h2><p>{html.escape(note)}</p><form method='post' action='/login'>"
                "<p><input type='tel' name='pin' maxlength='6' autocomplete='off'></p>"
                "<button class='small' type='submit'>Enter PIN</button></form>")

    def _buttons(self):
        token = self.server.session
        cells = [f"<td><form method='post' action='/do'><input type='hidden' name='t' value='{token}'>"
                 f"<button type='submit' name='a' value='{name}'>{html.escape(label)}</button></form></td>"
                 for name, (label, _) in self.server.actions.items()]
        rows = "".join(f"<tr>{''.join(cells[i:i + 3])}</tr>" for i in range(0, len(cells), 3))
        return (f"<table>{rows}</table><form method='post' action='/stop'>"
                f"<input type='hidden' name='t' value='{token}'>"
                "<button class='small' type='submit'>Stop the deck</button></form>")

    def do_GET(self):
        if not self._host_ok() or self.path != "/":
            return self._send(404, "Not found")
        self._send(200, self._buttons() if self._signed_in() else self._login_form())

    def do_POST(self):
        if not self._host_ok():
            return self._send(404, "Not found")
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = -1
        if not 0 <= length <= 1024:
            return self._send(400, "Bad request")
        form = {k: v[0] for k, v in parse_qs(self.rfile.read(length).decode("utf-8", "replace")).items()}
        srv = self.server

        if self.path == "/login":
            with srv.lock:
                if srv.bad_tries >= MAX_PIN_TRIES:
                    return self._send(403, "Locked. Restart the deck on the PC.")
                if not secrets.compare_digest(form.get("pin", "").encode(), srv.pin.encode()):
                    srv.bad_tries += 1
                    return self._send(403, self._login_form("Wrong PIN"))
                srv.bad_tries = 0
            return self._go_home([("Set-Cookie", f"deck={srv.session}; HttpOnly; Path=/")])

        if not self._signed_in() or not secrets.compare_digest(form.get("t", "").encode(), srv.session.encode()):
            return self._send(403, self._login_form("Sign in again"))
        if self.path == "/stop":
            self._send(200, "<h2>Deck stopped.</h2>")
            return srv.stop()
        if self.path == "/do" and form.get("a") in srv.actions:
            srv.last_tap = time.monotonic()
            try:
                srv.actions[form["a"]][1]()
            except Exception as e:  # missing drive or folder: say so on the tablet
                return self._send(500, f"<p>Did not work: {html.escape(type(e).__name__)}</p><p><a href='/'>Back</a></p>")
            return self._go_home()
        self._send(400, "Unknown button")


def lan_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect(("192.168.255.255", 9))  # sends nothing, only picks the network card
        return s.getsockname()[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", help="home network address of this PC (found automatically)")
    ap.add_argument("--port", type=int, default=PORT)
    args = ap.parse_args()
    host = args.host or lan_ip()
    addr = ipaddress.ip_address(host)
    if not addr.is_private or addr.is_unspecified:
        sys.exit(f"Refusing to start: {host} is not a home network address.")
    pin = f"{secrets.randbelow(1_000_000):06d}"
    server = Deck(host, args.port, pin)

    def idle_watch():
        while time.monotonic() - server.last_tap < IDLE_EXIT_SECONDS:
            time.sleep(30)
        server.shutdown()

    threading.Thread(target=idle_watch, daemon=True).start()
    print(f"On the tablet open:  http://{host}:{args.port}\nPIN:  {pin}\nCtrl+C or the Stop button closes it.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    print("Deck stopped.")


if __name__ == "__main__":
    main()
