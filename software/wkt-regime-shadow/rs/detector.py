"""Regime detector, router and volatility multiplier. Daily bars COMPLETED BEFORE the day being routed, past only.
Daily bars here are dicts with d (date), o, h, l, c, v and optionally n (hours, crypto).
Any missing input makes the day UNCLEAR. "checks" is a count out of 5, never a probability."""
import bisect
import datetime as dt
import math
import statistics

from vendor.stock import indicators

from .common import ET

NAMES = ("TREND_UP", "TREND_DOWN", "CHOP", "SQUEEZE")


def stock_daily(bars):
    """Parsed Alpaca daily bars to dated bars (ET date)."""
    return [dict(b, d=b["t"].astimezone(ET).date()) for b in bars]


def utc_daily(hourly):
    """UTC days built from hourly candles."""
    out = []
    for b in hourly:
        d = b["t"].date()
        if not out or out[-1]["d"] != d:
            out.append({"d": d, "o": b["o"], "h": b["h"], "l": b["l"], "c": b["c"], "v": b["v"], "n": 1})
        else:
            x = out[-1]
            x["h"], x["l"], x["c"], x["v"], x["n"] = max(x["h"], b["h"]), min(x["l"], b["l"]), b["c"], x["v"] + b["v"], x["n"] + 1
    return out


class Series:
    """Daily bars of one symbol with a past-only slice."""

    def __init__(self, daily):
        self.bars = daily
        self.dates = [b["d"] for b in daily]

    def before(self, day, lookback_days):
        i = bisect.bisect_left(self.dates, day)
        j = bisect.bisect_left(self.dates, day - dt.timedelta(days=lookback_days))
        return self.bars[j:i]


def _sma(xs, n):
    return sum(xs[-n:]) / n


def _ok_bars(bars):
    return all(isinstance(b.get(k), (int, float)) and math.isfinite(b[k]) for b in bars for k in ("o", "h", "l", "c")) \
        and all(b["c"] > 0 and b["h"] >= b["l"] for b in bars)


def classify(checks, bw_pct, cfg):
    """checks: dict regime -> list of 5 booleans. The leader needs checks_needed of 5 and no tie.
    A SQUEEZE that leads (or ties the lead) while the bandwidth percentile is too high cannot be active."""
    D = cfg["detector"]
    counts = {k: sum(1 for x in v if x) for k, v in checks.items()}
    top = max(counts.values())
    leaders = [k for k, v in counts.items() if v == top]
    if top < D["checks_needed"] or len(leaders) != 1:
        return "UNCLEAR", counts
    if leaders[0] == "SQUEEZE" and bw_pct > D["bw_squeeze_pct"]:
        return "UNCLEAR", counts
    return leaders[0], counts


def regime_for(market, gauge, breadth_series, day, cfg):
    """market: 'stocks' or 'crypto'. gauge: Series. breadth_series: list of Series (stocks) or None.
    Returns dict(regime, checks ('4 of 5 checks'), counts, why)."""
    D, M = cfg["detector"], cfg["detector"][market]

    def unclear(why):
        return {"regime": "UNCLEAR", "checks": None, "counts": None, "why": why}

    g = gauge.before(day, D["lookback_days"])
    need = max(D["sma_long"], D["sma_mid"] + D["slope_days"], D["bw_pct_window"] + D["bb_period"], D["atr_median_days"] + D["atr_period"], D["range_long_days"])
    if len(g) < need:
        return unclear("only %d completed daily bars, need %d" % (len(g), need))
    if not _ok_bars(g):
        return unclear("bad daily bar values")
    if (day - g[-1]["d"]).days > M["max_daily_age_days"]:
        return unclear("latest daily bar %s is too old" % g[-1]["d"].isoformat())
    if market == "crypto" and g[-1].get("n", 0) < M["min_hours_in_latest_day"]:
        return unclear("latest UTC day has only %s hours" % g[-1].get("n"))
    closes = [b["c"] for b in g]
    c = closes[-1]
    s20, s50, s200 = _sma(closes, D["sma_short"]), _sma(closes, D["sma_mid"]), _sma(closes, D["sma_long"])
    s50_prev = _sma(closes[:-D["slope_days"]], D["sma_mid"])
    adx = indicators.adx(g, D["adx_period"])[-1]
    n, k = D["bb_period"], D["bb_k"]
    bw = []
    for i in range(len(closes) - D["bw_pct_window"], len(closes)):
        w = closes[i - n + 1:i + 1]
        m = sum(w) / n
        bw.append(2 * k * statistics.stdev(w) / m)
    bw_pct = 100.0 * sum(1 for x in bw if x <= bw[-1]) / len(bw)
    atrs = indicators.atr(g, D["atr_period"])
    pct = [a / b["c"] for a, b in zip(atrs, g)]
    atr_now, atr_med = pct[-1], statistics.median(pct[-D["atr_median_days"]:])
    rng = [b["h"] - b["l"] for b in g]
    r_short, r_long = _sma(rng, D["range_short_days"]), _sma(rng, D["range_long_days"])
    if market == "stocks":
        above = total = 0
        for s in breadth_series:
            sb = s.before(day, D["lookback_days"])
            if len(sb) >= D["sma_mid"] and _ok_bars(sb[-D["sma_mid"]:]) and (day - sb[-1]["d"]).days <= M["max_daily_age_days"]:
                total += 1
                above += 1 if sb[-1]["c"] > sum(x["c"] for x in sb[-D["sma_mid"]:]) / D["sma_mid"] else 0
        if total < D["min_breadth_symbols"]:
            return unclear("breadth has only %d symbols" % total)
        breadth = above / total
        up5, down5 = breadth >= M["breadth_up_min"], breadth <= M["breadth_down_max"]
        chop4 = M["breadth_chop"][0] <= breadth <= M["breadth_chop"][1]
    else:
        up5, down5 = c > s20, c < s20
        chop4 = abs(c / s20 - 1) * 100 <= M["chop_dist_sma_short_pct"]
    trend_adx = adx >= D["adx_trend_min"]
    checks = {
        "TREND_UP": [c > s50, s50 > s200, s50 > s50_prev, trend_adx, up5],
        "TREND_DOWN": [c < s50, s50 < s200, s50 < s50_prev, trend_adx, down5],
        "CHOP": [adx < D["adx_trend_min"], abs(s50 / s50_prev - 1) * 100 < M["chop_slope_max_pct"],
                 abs(c / s50 - 1) * 100 <= M["chop_dist_sma_mid_pct"], chop4, bw_pct > D["bw_squeeze_pct"]],
        "SQUEEZE": [bw_pct <= D["bw_squeeze_pct"], atr_now < atr_med, adx < D["squeeze_adx_max"], r_short < r_long,
                    abs(c / s20 - 1) * 100 <= M["squeeze_dist_sma_short_pct"]],
    }
    name, counts = classify(checks, bw_pct, cfg)
    return {"regime": name, "checks": None if name == "UNCLEAR" else "%d of 5 checks" % counts[name], "counts": counts, "why": ""}


def allowed(regime, setup, cfg):
    return setup in cfg["router"].get(regime, cfg["router"]["UNCLEAR"])["setups"]


def vol_mult(series, day, cfg):
    """min(1, median daily ATR% / current daily ATR%), floored. Unknown inputs give the floor (smaller size)."""
    D, V = cfg["detector"], cfg["volatility_size"]
    g = series.before(day, D["lookback_days"]) if series else []
    if len(g) < V["median_days"] + D["atr_period"] or not _ok_bars(g):
        return V["floor"]
    pct = [a / b["c"] for a, b in zip(indicators.atr(g, D["atr_period"]), g)]
    cur, med = pct[-1], statistics.median(pct[-V["median_days"]:])
    if not cur > 0:
        return V["floor"]
    return max(V["floor"], min(1.0, med / cur))


class Market:
    """Cached per-day regime and per-symbol size multiplier for one market."""

    def __init__(self, market, daily_by_symbol, cfg):
        self.market, self.cfg = market, cfg
        self.series = {s: Series(v) for s, v in daily_by_symbol.items()}
        self.gauge_name = cfg["detector"][market]["gauge"]
        self._r, self._v = {}, {}

    def regime(self, day):
        if day not in self._r:
            g = self.series.get(self.gauge_name)
            if g is None:
                self._r[day] = {"regime": "UNCLEAR", "checks": None, "counts": None, "why": "no gauge data"}
            else:
                self._r[day] = regime_for(self.market, g, list(self.series.values()) if self.market == "stocks" else None, day, self.cfg)
        return self._r[day]

    def vmult(self, symbol, day):
        """Conservative reading: the smaller of the gauge's and the symbol's own volatility multiplier."""
        key = (symbol, day)
        if key not in self._v:
            self._v[key] = min(vol_mult(self.series.get(self.gauge_name), day, self.cfg), vol_mult(self.series.get(symbol), day, self.cfg))
        return self._v[key]

    def size_mult(self, symbol, day):
        return self.cfg["router"][self.regime(day)["regime"]]["size_mult"] * self.vmult(symbol, day)
