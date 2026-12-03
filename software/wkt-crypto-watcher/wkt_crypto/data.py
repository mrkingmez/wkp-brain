"""Data layer: bar parsing, the closed-bar rule, gaps, hashes, revision watch, quote health, the live feed.
UNKNOWN counts as FAIL: every doubtful input raises FeedError or returns a reason, and no trade follows."""
import datetime as dt
import hashlib
import math
import re

from .http_gate import GateError

UTC = dt.timezone.utc
HOUR = dt.timedelta(hours=1)


class FeedError(Exception):
    """A source failed or returned something unusable. The text is a short reason, never a key or a URL."""


def floor_hour(t):
    return t.replace(minute=0, second=0, microsecond=0)


def iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(s):
    """ISO time with Z, fractional seconds trimmed to 6 digits. Raises FeedError."""
    try:
        s = str(s).replace("Z", "+00:00")
        s = re.sub(r"(\.\d{6})\d+", r"\1", s)
        t = dt.datetime.fromisoformat(s)
        return t if t.tzinfo else t.replace(tzinfo=UTC)
    except ValueError:
        raise FeedError("time not readable")


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise FeedError("number not readable")
    if not math.isfinite(v):
        raise FeedError("number not finite")
    return v


def _epoch(x):
    try:
        return dt.datetime.fromtimestamp(_f(x), tz=UTC)
    except (OverflowError, OSError, ValueError):
        raise FeedError("timestamp out of range")


def parse_candles(rows, start=None):
    """Coinbase rows are [time, low, high, open, close, volume], newest first. Any other shape is UNKNOWN."""
    if not isinstance(rows, list):
        raise FeedError("candles response is not a list")
    out = {}
    for r in rows:
        if not isinstance(r, list) or len(r) != 6:
            raise FeedError("candle row does not have six values")
        t = _epoch(r[0])
        if start is not None and t < start:
            continue                      # docs: some rows may precede the requested start
        lo, hi, o, c, v = (_f(x) for x in r[1:])
        out[t] = {"t": t, "o": o, "h": hi, "l": lo, "c": c, "v": v}
    return [out[k] for k in sorted(out)]


def bar_hash(pair, b):
    txt = "|".join([pair, iso(b["t"])] + [repr(b[k]) for k in ("o", "h", "l", "c", "v")])
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()


def window_hash(pair, bars):
    return hashlib.sha256("".join(bar_hash(pair, b) for b in bars).encode("utf-8")).hexdigest()


def settled_window(raw, now, cfg):
    """Closed-bar rule. Returns (bars, None) or (None, reason). A bar is used only when its end is bar_settle_minutes in the past.
    The newest settled bar must be present and no hour may be missing in the last min_bars (max_gap_bars_in_window)."""
    d = cfg["data"]
    settle = dt.timedelta(minutes=d["bar_settle_minutes"])
    bars = [b for b in raw if b["t"] + HOUR + settle <= now]
    need = cfg["filters"]["min_bars"]
    if len(bars) < need:
        return None, "UNKNOWN: only %d settled bars, need %d" % (len(bars), need)
    expect = floor_hour(now - HOUR - settle)
    if bars[-1]["t"] != expect:
        return None, "UNKNOWN: newest settled bar missing (have %s, expected %s)" % (iso(bars[-1]["t"]), iso(expect))
    win = bars[-need:]
    missing = sum(max(0, int((win[i]["t"] - win[i - 1]["t"]) / HOUR) - 1) for i in range(1, len(win)))
    if missing > d["max_gap_bars_in_window"]:
        return None, "UNKNOWN: %d missing hourly bar(s) in the last %d" % (missing, need)
    return bars, None


def revisions(pair, bars, stored):
    """Compare closed bars to stored hashes. Returns (list of changed bar times, new stored dict limited to the window)."""
    changed, new = [], {}
    for b in bars:
        k, h = iso(b["t"]), bar_hash(pair, b)
        if k in stored and stored[k] != h:
            changed.append(k)
        new[k] = h
    keep = sorted(new)[-140:]
    return changed, {k: new[k] for k in keep}


def check_quote(q, now, skew, cross_mid, last_ts_iso, cfg):
    """Quote health. Returns (True, None) or (False, reason). q has bid, ask, ts. skew = server time minus local time (seconds) or None."""
    d = cfg["data"]
    if skew is None or abs(skew) > d["max_clock_skew_seconds"]:
        return False, "UNKNOWN: clock skew unreadable or too large"
    bid, ask = q.get("bid"), q.get("ask")
    if not all(isinstance(x, (int, float)) and math.isfinite(x) and x > 0 for x in (bid, ask)):
        return False, "UNKNOWN: bid or ask missing or not positive"
    if bid >= ask:
        return False, "UNKNOWN: crossed book (bid at or above ask)"
    mid = (bid + ask) / 2.0
    spread_bps = (ask - bid) / mid * 1e4
    if spread_bps > d["spread_insane_bps"]:
        return False, "UNKNOWN: spread %.0f bps is beyond the sanity ceiling" % spread_bps
    age = (now + dt.timedelta(seconds=skew) - q["ts"]).total_seconds()
    if age > d["quote_max_age_seconds"]:
        return False, "UNKNOWN: quote %.0f s old, limit %s" % (age, d["quote_max_age_seconds"])
    if age < -d["max_clock_skew_seconds"]:
        return False, "UNKNOWN: quote time is in the future"
    if last_ts_iso is not None and iso(q["ts"]) == last_ts_iso:
        return False, "UNKNOWN: frozen quote (timestamp did not move)"
    if cross_mid is None:
        return False, "UNKNOWN: no cross-check price"
    if abs(mid - cross_mid) / cross_mid * 1e4 > d["source_disagree_bps"]:
        return False, "UNKNOWN: sources disagree by more than %s bps" % d["source_disagree_bps"]
    return True, None


class LiveFeed:
    """Coinbase Exchange public data as primary, Kraken public ticker as the cross-check. GET only, through the gate."""
    CB = "api.exchange.coinbase.com"
    KR = "api.kraken.com"

    def __init__(self, gate, krakens, now_fn):
        self.gate, self.kr, self.now_fn = gate, krakens, now_fn

    def _get(self, host, path, params=None):
        try:
            return self.gate.get(host, path, params)
        except GateError as e:
            raise FeedError(str(e))

    def skew_seconds(self):
        t0 = self.now_fn()
        j = self._get(self.CB, "/time")
        t1 = self.now_fn()
        if not isinstance(j, dict):
            raise FeedError("time response not an object")
        if "epoch" in j:
            srv = _epoch(j["epoch"])
        elif "iso" in j:
            srv = parse_time(j["iso"])
        else:
            raise FeedError("time response has no clock")
        return (srv - (t0 + (t1 - t0) / 2)).total_seconds()

    def quote(self, pair):
        j = self._get(self.CB, "/products/%s/ticker" % pair)
        if not isinstance(j, dict) or not all(k in j for k in ("bid", "ask", "time")):
            raise FeedError("ticker response missing bid, ask or time")
        bid, ask = _f(j["bid"]), _f(j["ask"])
        return {"bid": bid, "ask": ask, "price": _f(j.get("price", (bid + ask) / 2)), "ts": parse_time(j["time"])}

    def bars(self, pair, now, hours):
        start = floor_hour(now - dt.timedelta(hours=hours))
        rows = self._get(self.CB, "/products/%s/candles" % pair,
                         {"granularity": 3600, "start": iso(start), "end": iso(now)})
        return parse_candles(rows, start)

    def cross_mid(self, pair):
        kp = self.kr[pair]
        j = self._get(self.KR, "/0/public/Ticker", {"pair": kp})
        if not isinstance(j, dict) or j.get("error") or not isinstance(j.get("result"), dict) or len(j["result"]) != 1:
            raise FeedError("kraken ticker unusable")
        v = next(iter(j["result"].values()))
        try:
            a, b = _f(v["a"][0]), _f(v["b"][0])
        except (KeyError, IndexError, TypeError):
            raise FeedError("kraken ticker shape unexpected")
        if a <= 0 or b <= 0 or b >= a:
            raise FeedError("kraken book unusable")
        return (a + b) / 2.0
