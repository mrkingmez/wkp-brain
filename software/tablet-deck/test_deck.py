"""Run: python test_deck.py  (loopback only, no real key presses)."""
import http.client
import threading
import unittest
from urllib.parse import urlencode

import deck


class DeckTests(unittest.TestCase):
    def setUp(self):
        self.ran = []
        self.srv = deck.Deck("127.0.0.1", 0, "123456", {"play": ("Play", lambda: self.ran.append("play"))})
        self.port = self.srv.server_address[1]
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()

    def req(self, method, path, form=None, cookie=None, host=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        headers = {"Host": host or f"127.0.0.1:{self.port}"}
        if cookie:
            headers["Cookie"] = cookie
        c.request(method, path, urlencode(form or {}), headers)
        r = c.getresponse()
        out = r.status, r.read().decode(), r.getheader("Set-Cookie")
        c.close()
        return out

    def sign_in(self):
        return self.req("POST", "/login", {"pin": "123456"})[2].split(";")[0]

    def test_no_buttons_without_pin(self):
        self.assertNotIn("name='a'", self.req("GET", "/")[1])
        self.assertEqual(self.req("POST", "/do", {"a": "play", "t": self.srv.session})[0], 403)
        self.assertEqual(self.ran, [])

    def test_button_runs(self):
        cookie = self.sign_in()
        self.assertIn("value='play'", self.req("GET", "/", cookie=cookie)[1])
        self.assertEqual(self.req("POST", "/do", {"a": "play", "t": self.srv.session}, cookie)[0], 303)
        self.assertEqual(self.ran, ["play"])

    def test_unknown_action_and_missing_token_blocked(self):
        cookie = self.sign_in()
        self.assertEqual(self.req("POST", "/do", {"a": "calc.exe", "t": self.srv.session}, cookie)[0], 400)
        self.assertEqual(self.req("POST", "/do", {"a": "play"}, cookie)[0], 403)
        self.assertEqual(self.ran, [])

    def test_wrong_host_name_blocked(self):
        self.assertEqual(self.req("GET", "/", host="evil.example")[0], 404)

    def test_pin_locks(self):
        for _ in range(deck.MAX_PIN_TRIES):
            self.req("POST", "/login", {"pin": "000000"})
        self.assertEqual(self.req("POST", "/login", {"pin": "123456"})[0], 403)

    def test_outside_subnet_refused(self):
        self.assertFalse(self.srv.verify_request(None, ("192.168.1.9", 5000)))

    def test_stop_button(self):
        cookie = self.sign_in()
        self.req("POST", "/stop", {"t": self.srv.session}, cookie)
        self.thread.join(5)
        self.assertFalse(self.thread.is_alive())


if __name__ == "__main__":
    unittest.main()
