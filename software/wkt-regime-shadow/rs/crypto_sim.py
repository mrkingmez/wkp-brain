"""Crypto replay: a RE-IMPLEMENTATION of the frozen crypto watcher's rules from hourly bars (the live engine needs live
quotes). Scoring and indicators are the copied frozen modules, sizing starts from the copied size_crypto. See README for every
simplification. Time step H is the start of an hourly bar. The 'quote' at H is that bar's open (zero spread). A bar is used
for a signal once it ended 60 minutes ago, so the bar starting at H-2h is judged at H and the main ledger fills at the open of H.
Order inside a step: exits that can be decided at the open, new signals and fills at the open, then what the bar's range did."""
import bisect
import datetime as dt
import math

from vendor.crypto import risk
from vendor.stock import scoring

from . import detector
from .brakes import Brakes
from .common import ET, HOUR, iso

WD = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
_CACHE = {}


class CryptoSim:
    def __init__(self, rcfg, ccfg, market, variant, hourly, allow_entry, stop_intervals=(), cleared_at=None, data_id="x"):
        self.rcfg, self.cfg, self.market, self.variant, self.allow_entry = rcfg, ccfg, market, variant, allow_entry
        self.data_id = data_id
        self.pairs = [p["id"] for p in ccfg["pairs"]]
        self.cap = {p["id"]: p["cap_pct"] for p in ccfg["pairs"]}
        self.gauge = ccfg["market_gauge"]
        self.bars = {p: hourly.get(p) or [] for p in self.pairs}
        self.times = {p: [b["t"] for b in v] for p, v in self.bars.items()}
        self.lcfg = {L["name"]: L for L in ccfg["ledgers"] if L["name"] in ("main", "zac")}
        self.books = {n: {"cash": float(L["equity"]), "start": float(L["equity"]), "positions": {}, "pending": {},
                          "day": None, "day_start": None, "week": None, "week_start": None} for n, L in self.lcfg.items()}
        cleared_at = cleared_at or {}
        self.brakes = {n: Brakes(rcfg, b["start"], stop_intervals, cleared_at.get(n, ())) for n, b in self.books.items()} if variant == "C" else {}
        self.marks, self.last_close = {}, {}
        self.closed_rows, self.snapshots, self.events = [], [], []
        self.next_trade = self.next_signal = 0
        self.min_signal_bar = None   # shadow: bars that started before this are warm-up and make no signal

    # ---------- helpers
    def _event(self, now, action, pair, ledger, reason):
        self.events.append({"ts_utc": iso(now), "action": action, "symbol": pair, "ledger": ledger, "reason": reason})

    def tags(self, now):
        d = now.astimezone(ET)
        T = self.cfg["tags"]
        return {"weekend": WD[d.weekday()] in T["weekend_days"], "weekday": WD[d.weekday()],
                "low_liq": T["low_liq_start_hour_et"] <= d.hour < T["low_liq_end_hour_et"]}

    def in_window(self, now):
        h = now.astimezone(ET).hour
        return any(a <= h < b for a, b in self.cfg["zac_ledger"]["windows_et"])

    def equity(self, name):
        bk = self.books[name]
        return bk["cash"] + sum(p["qty"] * self.marks.get(p["pair"], p["fill"]) for p in bk["positions"].values())

    def _blocked(self, now, name):
        bk = self.books[name]
        eq = self.equity(name)
        if risk.kill_switch_tripped(bk["day_start"], eq, self.cfg):
            self._event(now, "KILL", "*", name, "daily kill switch")
            return "daily kill switch"
        if risk.weekly_limit_hit(bk["week_start"], eq, self.cfg):
            self._event(now, "WEEK_LIMIT", "*", name, "weekly loss cap")
            return "weekly loss cap"
        if self.variant == "C":
            return self.brakes[name].blocked(now)
        return None

    def _bar_at(self, pair, t):
        ts = self.times[pair]
        i = bisect.bisect_left(ts, t)
        return self.bars[pair][i] if i < len(ts) and ts[i] == t else None

    def window(self, pair, now):
        """Settled bars as the live watcher would hold them, or None (UNKNOWN: short, missing newest, or a gap)."""
        d = self.cfg["data"]
        expect = now - HOUR - dt.timedelta(minutes=d["bar_settle_minutes"])
        expect = expect.replace(minute=0, second=0, microsecond=0)
        ts = self.times[pair]
        j = bisect.bisect_left(ts, now - dt.timedelta(hours=d["bars_lookback_hours"]))
        i = bisect.bisect_right(ts, expect)
        bars = self.bars[pair][j:i]
        need = self.cfg["filters"]["min_bars"]
        if len(bars) < need or bars[-1]["t"] != expect:
            return None
        if (bars[-1]["t"] - bars[-need]["t"]) != (need - 1) * HOUR and d["max_gap_bars_in_window"] == 0:
            return None
        return bars

    # ---------- signals
    def _candidate(self, pair, now):
        key = (self.data_id, pair, now)
        if key not in _CACHE:
            bars = self.window(pair, now)
            res = None
            if bars is not None and not scoring.hard_filters(bars, self.cfg, now):
                gb = self.window(self.gauge, now)
                mood = scoring.market_mood(gb, self.cfg, now) if gb else None
                cand, _note = scoring.evaluate(bars, mood, self.cfg)
                if cand is not None and cand["score"] >= self.cfg["rules"]["min_score_to_trade"]:
                    res = dict(cand, usd24=sum(b["c"] * b["v"] for b in bars[-24:]))
            _CACHE[key] = res
        return _CACHE[key]

    def _signal(self, now, pair, regime, have_quote):
        cfg = self.cfg
        R, F, sc = cfg["rules"], cfg["filters"], cfg["scorecard"]
        cand = self._candidate(pair, now)
        if cand is None or (self.min_signal_bar is not None and cand["bar_t"] < self.min_signal_bar):
            return
        tg = self.tags(now)
        if risk.gate_reason(cand["score"], tg["weekday"], cfg):
            return
        if (tg["weekend"] or tg["low_liq"]) and cand["score"] < cfg["tags"]["extra_gate_score"]:
            return
        if not have_quote or cand["usd24"] < F["min_24h_usd"]:
            return
        if self.variant in ("B", "C") and not detector.allowed(regime, cand["setup"], self.rcfg):
            return
        stop_dist = R["atr_stop_multiple"] * cand["atr"]
        if 2 * sc["pass_haircut_bps"] / 1e4 * cand["entry"] / stop_dist > F["max_cost_to_risk"]:
            return
        self.next_signal += 1
        sid = "S%06d" % self.next_signal
        day = now.date()
        sig = {"id": sid, "pair": pair, "setup": cand["setup"], "score": cand["score"], "close": cand["entry"], "atr": cand["atr"],
               "created": now, "mult": self.market.size_mult(pair, day) if self.variant == "C" else 1.0}
        for name, bk in self.books.items():
            if self._blocked(now, name):
                continue
            if len(bk["positions"]) + len(bk["pending"]) >= R["max_open_positions"]:
                continue
            if any(p["pair"] == pair for p in bk["positions"].values()) or any(p["pair"] == pair for p in bk["pending"].values()):
                continue
            bk["pending"][sid] = dict(sig)

    # ---------- fills
    def _fill(self, now, name, regime, allow):
        cfg, bk, LC = self.cfg, self.books[name], self.lcfg[name]
        PB, R = cfg["paper_book"], cfg["rules"]
        kind = LC["kind"]
        for sid in sorted(bk["pending"]):
            sig = bk["pending"][sid]
            pair = sig["pair"]

            def drop(why):
                bk["pending"].pop(sid, None)
                self._event(now, "DROPPED", pair, name, why)

            limit = cfg["zac_ledger"]["ticket_max_age_hours"] * 3600 if kind == "zac" else PB["signal_max_age_minutes"] * 60
            if (now - sig["created"]).total_seconds() > limit:
                drop("expired")
                continue
            if not allow:
                drop("entry date is outside the tested set")
                continue
            if self.variant in ("B", "C"):
                if not detector.allowed(regime, sig["setup"], self.rcfg):
                    drop("router: %s not allowed in %s on the fill day" % (sig["setup"], regime))
                    continue
                if self.variant == "C":
                    sig["mult"] = min(sig["mult"], self.market.size_mult(pair, now.date()))
            if kind == "zac" and not self.in_window(now):
                continue
            bar = self._bar_at(pair, now)
            if bar is None:
                continue
            blk = self._blocked(now, name)
            if blk:
                drop(blk)
                continue
            q = bar["o"]
            if abs(q - sig["close"]) > PB["max_gap_atr"] * sig["atr"]:
                drop("gap over %s ATR" % PB["max_gap_atr"])
                continue
            if q <= sig["close"] - R["atr_stop_multiple"] * sig["atr"]:
                drop("price already at or under the stop")
                continue
            tg = self.tags(now)
            h = LC["haircut_bps"] + (PB["weekend_extra_bps"] if (tg["weekend"] or tg["low_liq"]) else 0)
            fill = q * (1 + h / 1e4)
            eq = self.equity(name)
            open_risk = sum(p["risk_usd"] for p in bk["positions"].values())
            qty, det = risk.size_crypto(eq, bk["cash"], fill, sig["atr"], sig["score"], cfg, self.cap[pair], open_risk)
            if qty > 0 and self.variant == "C":
                m = max(0.0, min(1.0, sig["mult"]))
                raw = min(min(det["by_risk"], det["by_cap"]) * m, det["by_cash"], det["by_headroom"])
                f = 10 ** PB["qty_decimals"]
                qty = math.floor(raw * f) / f
                if qty * fill < PB["min_order_usd"]:
                    qty = 0.0
            if qty <= 0:
                drop("no size")
                continue
            bk["pending"].pop(sid)
            self.next_trade += 1
            tid = "T%06d" % self.next_trade
            rpu = R["atr_stop_multiple"] * sig["atr"]
            fee_in = qty * fill * PB["fee_bps_each_side"] / 1e4
            bk["cash"] -= qty * fill + fee_in
            bk["positions"][tid] = {"market": "crypto", "ledger": name, "trade_id": tid, "pair": pair, "symbol": pair, "setup": sig["setup"],
                                    "score": sig["score"], "qty": qty, "entry_raw": q, "entry_fill": fill, "fill": fill, "stop": fill - rpu,
                                    "target": fill + R["reward_multiple"] * rpu, "risk_usd": qty * rpu, "entry_t": iso(now), "entry_dt": now,
                                    "regime": regime, "mult": round(sig["mult"], 6), "touched": None, "fee_in": fee_in, "h": LC["haircut_bps"]}
            self._event(now, "FILL", pair, name, tid)

    # ---------- exits
    def _close(self, now, name, tid, raw, reason, gapped):
        bk = self.books[name]
        p = bk["positions"].pop(tid)
        h = p["h"]
        fx = raw * (1 - h / 1e4)
        fee_out = p["qty"] * fx * self.cfg["paper_book"]["fee_bps_each_side"] / 1e4
        net = (fx - p["fill"]) * p["qty"] - p["fee_in"] - fee_out
        bk["cash"] += p["qty"] * fx - fee_out
        row = {k: v for k, v in p.items() if k not in ("pair", "fill", "entry_dt", "touched", "fee_in", "h")}
        row.update(exit_raw=raw, exit_t=iso(now), reason=reason, gapped=bool(gapped))
        self.closed_rows.append(row)
        if self.variant == "C":
            self.brakes[name].realized(net)

    def _exits_at_open(self, now, name):
        bk, kind = self.books[name], self.lcfg[name]["kind"]
        tstop = dt.timedelta(hours=self.cfg["rules"]["time_stop_hours"])
        for tid in sorted(bk["positions"]):
            p = bk["positions"][tid]
            bar = self._bar_at(p["pair"], now)
            if bar is None:
                continue
            o, timed = bar["o"], now - p["entry_dt"] >= tstop
            if kind == "main":
                if o <= p["stop"]:
                    self._close(now, name, tid, o, "stop", o < p["stop"])
                elif o >= p["target"]:
                    self._close(now, name, tid, p["target"], "target", False)
                elif timed:
                    self._close(now, name, tid, o, "time_stop", False)
            else:
                adj = o * (1 - p["h"] / 1e4)
                if adj <= p["stop"]:
                    p["touched"] = "stop"
                elif adj >= p["target"] and p["touched"] is None:
                    p["touched"] = "target"
                if self.in_window(now):
                    if p["touched"] == "stop":
                        self._close(now, name, tid, o, "stop", o < p["stop"])
                    elif p["touched"] == "target":
                        self._close(now, name, tid, o, "target", False)
                    elif timed:
                        self._close(now, name, tid, o, "time_stop", False)

    def _intrabar(self, now, name):
        bk, kind = self.books[name], self.lcfg[name]["kind"]
        for tid in sorted(bk["positions"]):
            p = bk["positions"][tid]
            bar = self._bar_at(p["pair"], now)
            if bar is None:
                continue
            if kind == "main":
                if bar["l"] <= p["stop"]:        # stop first when one bar holds stop and target
                    raw = min(p["stop"], bar["o"])
                    self._close(now, name, tid, raw, "stop", raw < p["stop"])
                elif bar["h"] >= p["target"] * (1 + p["h"] / 1e4):
                    self._close(now, name, tid, p["target"], "target", False)
            else:                                 # no resting stop: only remember what happened
                if bar["l"] * (1 - p["h"] / 1e4) <= p["stop"]:
                    p["touched"] = "stop"
                elif bar["h"] * (1 - p["h"] / 1e4) >= p["target"] and p["touched"] is None:
                    p["touched"] = "target"

    # ---------- the step
    def step(self, now):
        allow = self.allow_entry(now)
        if not allow and not any(b["pending"] or b["positions"] for b in self.books.values()):
            return
        present = {p: self._bar_at(p, now) for p in self.pairs}
        for p, b in present.items():
            if b is not None:
                self.marks[p] = b["o"]
        et = now.astimezone(ET)
        day, week = et.date(), et.date() - dt.timedelta(days=et.weekday())
        for name, bk in self.books.items():
            if bk["day"] != day:
                bk["day"], bk["day_start"] = day, self.equity(name)
            if bk["week"] != week:
                bk["week"], bk["week_start"] = week, self.equity(name)
            if self.variant == "C":
                self.brakes[name].new_day(now.date())          # crypto days are UTC days
                self.brakes[name].mark(now, self.equity(name))
        for name in self.books:
            self._exits_at_open(now, name)
        regime = self.market.regime(now.date())["regime"]
        if self.variant == "C":
            for name, bk in self.books.items():
                self.brakes[name].mark(now, self.equity(name))
                why = self.brakes[name].blocked(now)
                if why:
                    for sid in sorted(bk["pending"]):
                        self._event(now, "DROPPED", bk["pending"][sid]["pair"], name, "brake: " + why)
                    bk["pending"].clear()
        if allow:
            for pair in self.pairs:
                self._signal(now, pair, regime, present[pair] is not None)
        for name in self.books:
            self._fill(now, name, regime, allow)
        for name in self.books:
            self._intrabar(now, name)
        for p, b in present.items():
            if b is not None:
                self.marks[p] = b["c"]
        if self.variant == "C":
            for name in self.books:
                self.brakes[name].mark(now, self.equity(name))

    def snapshot(self, day):
        snap = {n: [(p["qty"], p["entry_raw"], self.last_close.get(p["pair"], p["entry_raw"])) for _t, p in sorted(bk["positions"].items())]
                for n, bk in self.books.items()}
        self.snapshots.append((day, snap, len(self.closed_rows)))

    def run(self, start, end, close_at_end=True):
        steps = sorted({t for ts in self.times.values() for t in ts if start <= t < end})
        for i, t in enumerate(steps):
            self.step(t)
            for p in self.pairs:
                b = self._bar_at(p, t)
                if b is not None:
                    self.last_close[p] = b["c"]
            if i + 1 == len(steps) or steps[i + 1].date() != t.date():
                self.snapshot(t.date())
        if close_at_end and steps:
            for name, bk in self.books.items():
                for tid in sorted(bk["positions"]):
                    p = bk["positions"][tid]
                    self._close(steps[-1], name, tid, self.last_close.get(p["pair"], p["entry_raw"]), "end_of_replay", False)
            if self.snapshots:
                d = self.snapshots[-1][0]
                self.snapshots[-1] = (d, {n: [] for n in self.books}, len(self.closed_rows))
        return self

    def kill_days(self):
        return sorted({(e["ledger"], e["ts_utc"][:10]) for e in self.events if e["action"] in ("KILL", "WEEK_LIMIT")})
