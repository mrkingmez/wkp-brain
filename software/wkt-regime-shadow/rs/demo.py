"""Offline demo with FICTIONAL bars. No network, no keys. Deterministic."""
import datetime as dt
import math
import random

from .common import ET, HOUR, UTC, iso


def _walk(rng, price, drift, vol):
    o = price
    c = max(5.0, o * (1 + drift + rng.gauss(0, vol)))
    h = max(o, c) * (1 + abs(rng.gauss(0, vol / 2)))
    l = min(o, c) * (1 - abs(rng.gauss(0, vol / 2)))
    return round(o, 4), round(h, 4), round(l, 4), round(c, 4)


class FakeFeed:
    """Same face as feed.Feed. Prices trend up, then chop, then fall."""

    def __init__(self, end, days=520, seed=7):
        self.end, self.days, self.seed = end, days, seed
        self._cache = {}

    def _drift(self, k):
        return (0.0006, 0.0, -0.0004)[(k // 70) % 3]

    def _stock(self, sym):
        if sym not in self._cache:
            rng = random.Random("%s-%s" % (self.seed, sym))
            price, hourly, daily = 100.0, [], []
            day = (self.end - dt.timedelta(days=self.days)).date()
            k = 0
            while day <= self.end.date():
                if day.weekday() < 5:
                    bars = []
                    for hour in range(9, 16):
                        o, h, l, c = _walk(rng, price, self._drift(k), 0.006)
                        t = dt.datetime(day.year, day.month, day.day, hour, tzinfo=ET).astimezone(UTC)
                        bars.append({"t": iso(t), "o": o, "h": h, "l": l, "c": c, "v": int(20000 * (1 + 2 * rng.random() ** 3))})
                        price = c
                    hourly += bars
                    daily.append({"t": iso(dt.datetime(day.year, day.month, day.day, tzinfo=ET)), "o": bars[0]["o"],
                                  "h": max(b["h"] for b in bars), "l": min(b["l"] for b in bars), "c": bars[-1]["c"], "v": 1000000})
                    k += 1
                day += dt.timedelta(days=1)
            self._cache[sym] = (hourly, daily)
        return self._cache[sym]

    def alpaca_bars(self, symbols, timeframe, start, end, adjustment="split"):
        i = 0 if timeframe == "1Hour" else 1
        return {s: [r for r in self._stock(s)[i] if iso(start) <= r["t"] <= iso(end)] for s in symbols}

    def coinbase_candles(self, pair, start, end):
        if pair not in self._cache:
            rng = random.Random("%s-%s" % (self.seed, pair))
            price, rows = {"BTC-USD": 50000.0, "ETH-USD": 2000.0}.get(pair, 100.0), []
            t = (self.end - dt.timedelta(days=self.days)).replace(minute=0, second=0, microsecond=0)
            k = 0
            while t <= self.end:
                o, h, l, c = _walk(rng, price, self._drift(k // 24) / 7, 0.007)
                rows.append([int(t.timestamp()), l, h, o, c, round(200 * (1 + 3 * rng.random() ** 3) * math.sqrt(50000 / price), 4)])
                price, t, k = c, t + HOUR, k + 1
            self._cache[pair] = rows
        return [r for r in self._cache[pair] if int(start.timestamp()) <= r[0] <= int(end.timestamp())]
