"""The ONLY module in this program that touches the network. Read-only: one verb, GET. Host plus path allowlist.
A disallowed host, path, parameter or method raises GateError BEFORE any network call. No keys, no headers beyond a generic client name.
Tests prove: no other module imports a network library, and no disallowed request reaches the transport."""
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

PAIRS_ALLOWED = ("BTC-USD", "ETH-USD", "SOL-USD")
_P = "|".join(re.escape(p) for p in PAIRS_ALLOWED)

# host -> list of (path regex, allowed query parameter names)
ALLOW = {
    "api.exchange.coinbase.com": [
        (re.compile(r"^/products/(%s)/candles$" % _P), ("granularity", "start", "end")),
        (re.compile(r"^/products/(%s)/ticker$" % _P), ()),
        (re.compile(r"^/time$"), ()),
    ],
    "api.kraken.com": [
        (re.compile(r"^/0/public/Ticker$"), ("pair",)),
    ],
}
MIN_INTERVAL = {"api.exchange.coinbase.com": 0.2, "api.kraken.com": 1.0}   # self limit: 5 per second and 1 per second
MAX_BYTES = 2_000_000
TIMEOUT = 10


class GateError(Exception):
    pass


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None   # a redirect could leave the allowlist, so none is followed


def _urllib_transport(url, timeout):
    req = urllib.request.Request(url, method="GET", headers={"Accept": "application/json", "User-Agent": "wkt-paper-watcher/1.0"})
    try:
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=timeout) as r:
            return r.status, r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # network errors: report the exception TYPE only
        raise GateError("network error " + type(e).__name__)


class Gate:
    def __init__(self, transport=None, sleep=time.sleep, clock=time.monotonic):
        self.transport = transport or _urllib_transport
        self.sleep, self.clock = sleep, clock
        self._last = {}
        self.calls = 0

    def check(self, host, path, params):
        """Raise GateError unless host, path and parameter names are on the allowlist."""
        rules = ALLOW.get(host)
        if rules is None:
            raise GateError("host not on the allowlist")
        for rx, names in rules:
            if rx.match(path):
                bad = [k for k in (params or {}) if k not in names]
                if bad:
                    raise GateError("query parameter not allowed")
                return True
        raise GateError("path not on the allowlist")

    def get(self, host, path, params=None, method="GET"):
        if method != "GET":
            raise GateError("only GET is allowed")
        params = params or {}
        self.check(host, path, params)              # before any network call
        last = self._last.get(host)
        wait = MIN_INTERVAL[host]
        now = self.clock()
        if last is not None and now - last < wait:
            self.sleep(wait - (now - last))
        self._last[host] = self.clock()
        url = "https://" + host + path
        if params:
            url += "?" + urllib.parse.urlencode(sorted(params.items()))
        self.calls += 1
        try:
            status, body = self.transport(url, TIMEOUT)
        except GateError:
            raise
        except Exception as e:  # any transport failure: report the exception TYPE only, never its text
            raise GateError("network error " + type(e).__name__)
        if status != 200:
            raise GateError("http status %d" % status)
        if len(body) > MAX_BYTES:
            raise GateError("response too large")
        try:
            return json.loads(body.decode("utf-8"))
        except ValueError:
            raise GateError("response is not JSON")
