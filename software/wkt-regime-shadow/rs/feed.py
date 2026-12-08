"""The only module that touches the network. GET only, two hosts, exact paths, no redirects, throttled.
Alpaca keys are read from the environment by NAME, sent only to the Alpaca data host, never logged or printed."""
import datetime as dt
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from .common import UTC, iso

ALPACA = "data.alpaca.markets"
COINBASE = "api.exchange.coinbase.com"
ALLOW = {ALPACA: re.compile(r"^/v2/stocks/bars$"), COINBASE: re.compile(r"^/products/(BTC|ETH|SOL)-USD/candles$")}
PAUSE = {ALPACA: 2.5, COINBASE: 0.5}


class FeedError(RuntimeError):
    """Short reason only, never a URL, header or key."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def _transport(url, headers):
    req = urllib.request.Request(url, headers=headers, method="GET")
    r = _OPENER.open(req, timeout=30)
    return r.status, r.read()


class Feed:
    def __init__(self, transport=None, sleep=time.sleep):
        self._transport = transport or _transport
        self._sleep = sleep

    def __repr__(self):
        return "Feed(read-only, keys hidden)"

    def _headers(self, host):
        if host != ALPACA:
            return {"User-Agent": "wkt-research/1.0"}
        k, s = os.environ.get("APCA_API_KEY_ID"), os.environ.get("APCA_API_SECRET_KEY")
        if not k or not s:
            raise FeedError("missing environment variables APCA_API_KEY_ID and APCA_API_SECRET_KEY")
        return {"APCA-API-KEY-ID": k, "APCA-API-SECRET-KEY": s, "accept": "application/json"}

    def get(self, host, path, params):
        if host not in ALLOW or not ALLOW[host].match(path):
            raise FeedError("blocked: not an allowed read-only endpoint")
        url = "https://%s%s?%s" % (host, path, urllib.parse.urlencode(params))
        headers = self._headers(host)
        last = "no attempt"
        for attempt in range(4):
            try:
                status, body = self._transport(url, headers)
                self._sleep(PAUSE[host])
                if status != 200:
                    raise FeedError("http %s from %s" % (status, host))
                return json.loads(body.decode("utf-8"))
            except FeedError:
                raise
            except urllib.error.HTTPError as e:
                last = "http %s" % e.code
                if e.code not in (429, 500, 502, 503, 504):
                    break
            except Exception as e:
                last = type(e).__name__
            self._sleep(10 * (attempt + 1))
        raise FeedError("%s failed: %s" % (host, last))

    def alpaca_bars(self, symbols, timeframe, start, end, adjustment="split"):
        out, token = {s: [] for s in symbols}, None
        for _ in range(200):
            p = {"symbols": ",".join(symbols), "timeframe": timeframe, "start": iso(start), "end": iso(end),
                 "feed": "iex", "adjustment": adjustment, "limit": "10000"}
            if token:
                p["page_token"] = token
            d = self.get(ALPACA, "/v2/stocks/bars", p)
            if not isinstance(d, dict) or not isinstance(d.get("bars") or {}, dict):
                raise FeedError("unexpected bars response")
            for s, rows in (d.get("bars") or {}).items():
                if s in out:
                    out[s] += rows or []
            token = d.get("next_page_token")
            if not token:
                return out
        raise FeedError("too many pages")

    def coinbase_candles(self, pair, start, end):
        """Hourly rows [time, low, high, open, close, volume] with start <= time <= end."""
        t = start.astimezone(UTC).replace(minute=0, second=0, microsecond=0)
        rows = {}
        while t <= end:
            stop = min(t + dt.timedelta(hours=299), end)
            got = self.get(COINBASE, "/products/%s/candles" % pair, {"granularity": 3600, "start": iso(t), "end": iso(stop)})
            if not isinstance(got, list) or any(not isinstance(r, list) or len(r) != 6 for r in got):
                raise FeedError("unexpected candle response")
            for r in got:
                rows[int(r[0])] = r
            t += dt.timedelta(hours=300)
        return [rows[k] for k in sorted(rows) if k >= int(start.timestamp()) - 3599]
