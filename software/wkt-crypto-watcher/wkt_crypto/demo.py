"""Offline demo with FICTIONAL prices. No network, no keys. Proves the plumbing: fills, stops, kill switch, outage breaker, frozen quote.
DemoFeed also serves the tests: pass explicit hourly price knots to script any price path. Prices are straight lines between hourly knots."""
import datetime as dt
import math
import random

from .data import UTC, FeedError
from .engine import ET, Watcher

BASES = {"BTC-USD": 60000.0, "ETH-USD": 3000.0, "SOL-USD": 150.0}
VOLS = {"BTC-USD": 60.0, "ETH-USD": 1200.0, "SOL-USD": 24000.0}   # base units per hour, about 3.6M USD an hour each


def make_knots(pairs, n_hours, seed=11, crash_at=None, crash_pct=0.0, drift_amp=0.0009, noise=0.006):
    """Return {pair: [price at each hourly boundary]}. A shared market factor makes the pairs move together.
    crash_at is an hour index. The price drops crash_pct (for example 0.22) in one hour and is back within three."""
    rng = random.Random(seed)
    mkt = [rng.gauss(0, 1) for _ in range(n_hours + 1)]
    out = {}
    for j, pair in enumerate(pairs):
        r = random.Random(seed * 100 + j)
        lp, ks = math.log(BASES.get(pair, 100.0)), []
        for i in range(n_hours + 1):
            mu = drift_amp * math.sin(2 * math.pi * i / (24 * 9) + j)
            lp += mu + noise * (0.7 * mkt[i] + 0.7 * r.gauss(0, 1)) / 1.0
            ks.append(math.exp(lp))
        if crash_at is not None and pair == pairs[0]:
            for off, m in enumerate((1.0 - crash_pct, 1.0 - crash_pct * 0.6, 1.0 - crash_pct * 0.2)):
                k = crash_at + 1 + off
                if k <= n_hours:
                    ks[k] *= m
        out[pair] = ks
    return out


class DemoFeed:
    """Same interface as the live feed: skew_seconds, quote, bars, cross_mid. Set .now before each scan."""

    def __init__(self, knots, t0, vol=None, spread_bps=2.0):
        self.knots, self.t0 = knots, t0           # t0 = time of knot 0, on the hour, UTC
        self.vol = vol or VOLS
        self.spread = spread_bps
        self.now = t0
        self.down = []            # [(start, end)] whole source down
        self.frozen = []          # [(pair, start, end)] quote timestamp stops moving
        self.skew_bad = []        # [(start, end)] the server clock reads 10 s off
        self.cross_off = []       # [(pair, start, end, factor)] Kraken reads a different price
        self.missing_bar = []     # [(pair, hour_index)] one hourly bar is not returned
        self.calls = 0

    def _in(self, spans):
        return any(a <= self.now < b for a, b in spans)

    def _price(self, pair, t):
        x = (t - self.t0).total_seconds() / 3600.0
        i = int(math.floor(x))
        i = max(0, min(i, len(self.knots[pair]) - 2))
        f = x - i
        a, b = self.knots[pair][i], self.knots[pair][i + 1]
        return a + (b - a) * f

    def skew_seconds(self):
        if self._in(self.down):
            raise FeedError("demo source down")
        return 10.0 if self._in(self.skew_bad) else 0.2

    def quote(self, pair):
        if self._in(self.down):
            raise FeedError("demo source down")
        ts = self.now - dt.timedelta(seconds=1)
        for p, a, b in self.frozen:
            if p == pair and a <= self.now < b:
                ts = a - dt.timedelta(seconds=1)
        mid = self._price(pair, self.now)
        half = mid * self.spread / 2e4
        return {"bid": mid - half, "ask": mid + half, "price": mid, "ts": ts}

    def cross_mid(self, pair):
        if self._in(self.down):
            raise FeedError("demo source down")
        mid = self._price(pair, self.now)
        for p, a, b, fct in self.cross_off:
            if p == pair and a <= self.now < b:
                mid *= fct
        return mid

    def bars(self, pair, now, hours):
        if self._in(self.down):
            raise FeedError("demo source down")
        rows = []
        n = len(self.knots[pair]) - 1
        for i in range(n):
            t = self.t0 + dt.timedelta(hours=i)
            if t + dt.timedelta(hours=1) > now or t < now - dt.timedelta(hours=hours):
                continue
            if (pair, i) in self.missing_bar:
                continue
            o, c = self.knots[pair][i], self.knots[pair][i + 1]
            w = 0.0015 + 0.001 * abs(math.sin(i * 12.9898 + len(pair)))
            h, l = max(o, c) * (1 + w), min(o, c) * (1 - w)
            v = self.vol[pair] * (1.0 + 0.5 * math.sin(i * 0.7) + (1.5 if i % 37 == 0 else 0.0))
            rows.append({"t": t, "o": o, "h": h, "l": l, "c": c, "v": v})
        return rows


def run_demo(cfg, outdir, root=None, days=14, seed=11):
    """Fictional 14 day run, one scan per scan_interval. Includes a flash crash, a frozen ETH quote, a source outage and a bad clock."""
    pairs = [p["id"] for p in cfg["pairs"]]
    start = dt.datetime(2026, 3, 2, 17, 0, tzinfo=UTC)       # Monday 12:00 ET
    pre = 220
    t0 = start - dt.timedelta(hours=pre)
    n_hours = pre + days * 24 + 2
    knots = make_knots(pairs, n_hours, seed=seed, crash_at=pre + 24 * 6 + 5, crash_pct=0.22)
    feed = DemoFeed(knots, t0)
    h = lambda d, hh: start + dt.timedelta(days=d, hours=hh)
    feed.down = [(h(3, 2), h(3, 6))]
    feed.frozen = [("ETH-USD", h(4, 10), h(4, 12))]
    feed.skew_bad = [(h(9, 3), h(9, 4))]
    w = Watcher(cfg, outdir, "demo", root=root, commit="demo")
    step = dt.timedelta(seconds=cfg["scan_interval_seconds"])
    now, end, n = start, start + dt.timedelta(days=days), 0
    while now < end and not w.st.get("ended"):
        feed.now = now
        w.scan(now, feed)
        now += step
        n += 1
    totals = {"scans": n}
    return w, totals
