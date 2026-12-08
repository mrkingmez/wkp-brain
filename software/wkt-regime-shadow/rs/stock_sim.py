"""Stock replay: the COPIED frozen Watcher (vendor\\stock, unmodified) driven bar by bar with an in-memory logger.
Variant A is the frozen rules. B adds the router. C adds size multipliers and extra brakes.
The router, sizing and brakes are wrapped around the copy through two proxy objects and a subclass.

No lookahead: at the start of each hourly bar T the engine sees only bars that ended by T, plus the bar at T as
open-only (o=h=l=c=open, v=0). Its high, low and close become visible at the next boundary."""
import bisect
import copy
import datetime as dt
import math

from vendor.stock import engine as eng
from vendor.stock import risk as _risk
from vendor.stock import scoring as _scoring

from . import detector
from .brakes import Brakes
from .common import ET, HOUR, UTC, iso

_CTX = {"sim": None}
_EVAL_CACHE, _MOOD_CACHE = {}, {}


class MemOut:
    """Same face as the frozen Out class, keeps records in memory. Nothing is written to disk."""

    def __init__(self, outdir, mode):
        self.mode = mode
        self.events = []
        self.trades = []

    def load_state(self, default):
        return default

    def recover(self, st):
        return 0

    def append_history(self, rec):
        pass

    def save_state(self, st):
        pass

    def decision(self, st, rec):
        st["next_decision"] += 1
        did = "D%06d" % st["next_decision"]
        if rec.get("action") in ("KILL", "WEEK_LIMIT", "CANCEL", "FILL", "EXIT", "TRADE", "LEDGER_SKIP", "HOLD_UNKNOWN"):
            self.events.append(dict(rec, decision_id=did))
        return did

    def trade(self, row):
        sim = _CTX["sim"]
        sim.on_trade(dict(row))


class _ScoringProxy:
    def __getattr__(self, k):
        return getattr(_scoring, k)

    @staticmethod
    def market_mood(bars, cfg, now_utc):
        if _scoring.hard_filters(bars, cfg, now_utc):
            return None
        key = (_CTX["sim"].data_id, bars[0]["t"], bars[-1]["t"], len(bars))
        if key not in _MOOD_CACHE:
            _MOOD_CACHE[key] = _scoring.market_mood(bars, cfg, now_utc)
        return _MOOD_CACHE[key]

    @staticmethod
    def evaluate(bars, mood, cfg):
        sim = _CTX["sim"]
        sym = sim.sym_of(bars[-1])
        key = (sim.data_id, sym, bars[0]["t"], bars[-1]["t"], len(bars), mood)
        if key not in _EVAL_CACHE:
            _EVAL_CACHE[key] = _scoring.evaluate(bars, mood, cfg)
        cand, note = _EVAL_CACHE[key]
        if cand is None:
            return None, note
        if sim.variant in ("B", "C") and not detector.allowed(sim.today_regime, cand["setup"], sim.rcfg):
            return None, "router: %s not allowed in %s" % (cand["setup"], sim.today_regime)
        return copy.deepcopy(cand), note


class _RiskProxy:
    def __getattr__(self, k):
        return getattr(_risk, k)

    @staticmethod
    def size_shares(equity, cash, entry_price, atr_value, score, cfg, risk_pct=None, fractional=False):
        shares, det = _risk.size_shares(equity, cash, entry_price, atr_value, score, cfg, risk_pct=risk_pct, fractional=fractional)
        sim = _CTX["sim"]
        if sim.variant != "C" or "by_risk" not in det:
            return shares, det
        m = max(0.0, min(1.0, sim.cur_mult))
        raw = min(min(det["by_risk"], det["by_cap"]) * m, det["by_cash"])    # multipliers also bite when the cap binds
        det = dict(det, regime_vol_mult=round(m, 6))
        return int(math.floor(raw + 1e-9)), det


class StockSim(eng.Watcher):
    def __init__(self, rcfg, scfg, market, variant, hourly, allow_entry, stop_intervals=(), cleared_at=None, data_id="x"):
        """hourly: dict symbol -> parsed bars (already session filtered or not). market: detector.Market for stocks.
        allow_entry(datetime) -> bool: may a NEW entry be signalled or filled at this time (replay set or shadow start)."""
        eng.Out, eng.scoring, eng.risk = MemOut, _ScoringProxy(), _RiskProxy()
        self.rcfg, self.market, self.variant, self.allow_entry = rcfg, market, variant, allow_entry
        self.data_id = data_id
        self.closed_rows, self.open_rows = [], {}
        self.today_regime, self.cur_mult = "UNCLEAR", 1.0
        _CTX["sim"] = self
        super().__init__(copy.deepcopy(scfg), "unused", "replay")
        self.bars_all, self.times, self.owner = {}, {}, {}
        for s in self.cfg["symbols"]:
            sb, _ = eng.filter_session(hourly.get(s) or [], self.cfg)
            self.bars_all[s] = sb
            self.times[s] = [b["t"] for b in sb]
            for b in sb:
                self.owner[id(b)] = s
        cleared_at = cleared_at or {}
        self.brakes = {}
        if variant == "C":
            for name, bk in self.books():
                self.brakes[name] = Brakes(rcfg, bk["starting_equity"], stop_intervals, cleared_at.get(name, ()))
        self.min_signal_bar = None   # shadow: bars that started before this are warm-up and make no signal
        self.snapshots = []          # (ET date, {ledger: [open position tuples]})

    def sym_of(self, bar):
        return self.owner.get(id(bar))

    def on_trade(self, row):
        key = (row["ledger"], row["trade_id"])
        if row["event"] == "OPEN":
            pos = None
            for name, bk in self.books():
                if name == row["ledger"]:
                    pos = bk["positions"].get(row["symbol"])
            self.open_rows[key] = {"market": "stocks", "ledger": row["ledger"], "trade_id": row["trade_id"], "symbol": row["symbol"],
                                   "setup": row["setup"], "score": row["score"], "qty": row["shares"], "entry_raw": row["price_raw"],
                                   "entry_fill": row["price_filled"], "stop": pos["stop"], "target": pos["target"],
                                   "risk_usd": pos["risk_usd"], "entry_t": row["bar_t"], "regime": self.today_regime,
                                   "mult": round(self.cur_mult, 6) if self.variant == "C" else 1.0}
        else:
            t = self.open_rows.pop(key)
            t.update(exit_raw=row["price_raw"], exit_t=row["bar_t"], reason=row["reason"],
                     gapped=bool(row["reason"] == "stop" and row["price_raw"] < t["stop"] - 1e-9 * max(1.0, t["stop"])))
            self.closed_rows.append(t)
            if self.variant == "C":
                self.brakes[t["ledger"]].realized(row["pnl_net"])

    def _try_fill(self, now, common, name, bk, sym, sb, summary):
        self.cur_mult = bk["pending"][sym].get("rmult", 0.0 if self.variant == "C" else 1.0)
        return super()._try_fill(now, common, name, bk, sym, sb, summary)

    def _window(self, sym, boundary, now):
        sb, ts = self.bars_all[sym], self.times[sym]
        i = bisect.bisect_left(ts, boundary)
        j = bisect.bisect_left(ts, now - dt.timedelta(days=self.cfg["bars_lookback_days"]))
        out = sb[j:i]
        if i < len(ts) and ts[i] == boundary:
            o = sb[i]["o"]
            out = out + [{"t": boundary, "o": o, "h": o, "l": o, "c": o, "v": 0}]
        return out

    def _cancel_pending(self, now, name, bk, sym, why):
        self.out.decision(self.st, {"ts_utc": iso(now), "symbol": sym, "action": "CANCEL", "reason": why, "ledger": name,
                                    "decision_ref": bk["pending"][sym]["decision_id"]})
        del bk["pending"][sym]

    def _guard_books(self, now):
        """The checks the next live scan makes before it fills: day kill switch, week limit, then the C brakes."""
        day = now.astimezone(ET).date().isoformat()
        for name, bk in self.books():
            eq = self.equity(bk)
            common = self._common(now, [], True, {"tag": "UNKNOWN"})
            if not bk["day"]["killed"] and _risk.kill_switch_tripped(bk["day"]["start_equity"], eq, self.cfg):
                bk["day"]["killed"], bk["last_kill_date"] = True, day
                self._log(now, common, "*", "KILL", "daily kill switch tripped", ledger=name)
            if not bk["week"]["blocked"] and _risk.weekly_limit_hit(bk["week"]["start_equity"], eq, self.cfg):
                bk["week"]["blocked"] = True
                self._log(now, common, "*", "WEEK_LIMIT", "weekly loss limit hit", ledger=name)
            why = "daily kill switch tripped" if bk["day"]["killed"] else ("weekly loss limit hit" if bk["week"]["blocked"] else None)
            if self.variant == "C":
                self.brakes[name].mark(now, eq)
                why = why or self.brakes[name].blocked(now)
            if why:
                for sym in sorted(bk["pending"]):
                    self._cancel_pending(now, name, bk, sym, why)

    def _settle_closed_bars(self, now, boundary, bars):
        """The frozen scan fills waiting signals before it checks exits. Live has already seen every completed bar by then
        (it scans each minute); the replay learns of a bar only now. So book those exits first, then run the checks."""
        if not any(bk["positions"] for _n, bk in self.books()):
            return
        day = now.astimezone(ET).date()
        today, monday = day.isoformat(), (day - dt.timedelta(days=day.weekday())).isoformat()
        for s, sb in bars.items():
            if sb:
                self.st["marks"][s] = sb[-1]["c"]
        for _name, bk in self.books():      # same day and week baselines the scan would set
            base = bk.get("last_equity") or self.equity(bk)
            if bk["day"]["date"] != today:
                bk["day"] = {"date": today, "start_equity": base, "killed": False}
            if bk["week"]["start"] != monday:
                bk["week"] = {"start": monday, "start_equity": base, "blocked": False}
            if self.variant == "C":
                self.brakes[_name].new_day(day)
        common = self._common(now, [], True, {"tag": "UNKNOWN"})
        summ = {"trades_closed": 0, "zac_trades_closed": 0}
        for name, bk in self.books():
            for sym in sorted(bk["positions"]):
                done = [b for b in bars.get(sym) or [] if b["t"] < boundary]
                if done:
                    self._check_exit(now, common, name, bk, sym, done, summ)
        self._guard_books(now)

    def _fill_pass(self, later, bars, allow):
        """Live scans every minute: a signal made at this boundary fills at this bar's open on the next scan."""
        _CTX["sim"] = self
        self._guard_books(later)
        for name, bk in self.books():
            for sym in sorted(bk["pending"]):
                if bars.get(sym) and allow:
                    summ = {"trades_opened": 0, "zac_trades_opened": 0}
                    common = self._common(later, [], True, {"tag": "UNKNOWN"})
                    if not self._expired(later, common, name, bk, sym, later.astimezone(ET).date()):
                        self._try_fill(later, common, name, bk, sym, bars[sym], summ)

    def step(self, boundary):
        """One hourly bar starting at `boundary` (UTC)."""
        _CTX["sim"] = self
        et = boundary.astimezone(ET)
        now = boundary
        if et.hour == 9:
            now = et.replace(hour=9, minute=30, second=0, microsecond=0).astimezone(UTC)
        now = now + dt.timedelta(minutes=1)
        day = now.astimezone(ET).date()
        allow = self.allow_entry(now)
        busy = any(bk["pending"] or bk["positions"] for _n, bk in self.books())
        if not allow and not busy:
            return
        self.today_regime = self.market.regime(day)["regime"]
        for name, bk in self.books():
            for sym in sorted(bk["pending"]):
                p = bk["pending"][sym]
                if not allow:
                    self._cancel_pending(now, name, bk, sym, "entry date is outside the tested set")
                    continue
                if self.variant in ("B", "C") and not detector.allowed(self.today_regime, p["setup"], self.rcfg):
                    self._cancel_pending(now, name, bk, sym, "router: %s not allowed in %s on the fill day" % (p["setup"], self.today_regime))
                    continue
                if self.variant == "C":
                    p["rmult"] = min(p.get("rmult", 1.0), self.market.size_mult(sym, day))
        bars = {s: self._window(s, boundary, now) for s in self.cfg["symbols"]}
        self._settle_closed_bars(now, boundary, bars)
        saved_week = {}
        if self.variant == "C":
            marks = self.st["marks"]
            for s, sb in bars.items():
                if sb:
                    marks[s] = sb[-1]["c"]
            monday = (day - dt.timedelta(days=day.weekday())).isoformat()
            for name, bk in self.books():
                br = self.brakes[name]
                br.new_day(day)
                br.mark(now, self.equity(bk))
                why = br.blocked(now)
                if why:
                    if bk["week"]["start"] != monday:
                        bk["week"] = {"start": monday, "start_equity": bk.get("last_equity") or self.equity(bk), "blocked": False}
                    saved_week[name] = bk["week"]["blocked"]
                    bk["week"]["blocked"] = True
                    for sym in sorted(bk["pending"]):
                        self._cancel_pending(now, name, bk, sym, "brake: " + why)
        # entries closed (or a warm-up bar): still run exits, mark the bar as already evaluated so no signal is made
        for s, sb in bars.items():
            closed = [b for b in sb if b["t"] + HOUR <= now]
            if closed and (not allow or (self.min_signal_bar is not None and closed[-1]["t"] < self.min_signal_bar)):
                self.st["evaluated"][s] = eng.iso(closed[-1]["t"])
        self.scan(now, bars, [], None, clock_open=True, daily=None)
        for name, bk in self.books():
            if name in saved_week:
                hit = not saved_week[name] and _risk.weekly_limit_hit(bk["week"]["start_equity"], self.equity(bk), self.cfg)
                bk["week"]["blocked"] = saved_week[name] or hit
                if hit:
                    self._log(now, self._common(now, [], True, {"tag": "UNKNOWN"}), "*", "WEEK_LIMIT", "weekly loss limit hit", ledger=name)
            for sym in sorted(bk["pending"]):
                p = bk["pending"][sym]
                if "rmult" not in p:
                    p["rmult"] = self.market.size_mult(sym, day) if self.variant == "C" else 1.0
        if any(bk["pending"] for _n, bk in self.books()):
            self._fill_pass(now + dt.timedelta(minutes=1), bars, allow)
        if self.variant == "C":
            for name, bk in self.books():
                self.brakes[name].mark(now, self.equity(bk))

    def snapshot(self, day, last_close):
        snap = {}
        for name, bk in self.books():
            snap[name] = [(p["shares"], p["entry_raw"], last_close.get(s, p["entry_raw"])) for s, p in sorted(bk["positions"].items())]
        self.snapshots.append((day, snap, len(self.closed_rows)))

    def run(self, start, end, close_at_end=True):
        """Run every hourly boundary with start <= t < end."""
        bounds = sorted({t for ts in self.times.values() for t in ts if start <= t < end})
        last_close, kills = {}, 0
        for i, t in enumerate(bounds):
            self.step(t)
            for s, ts in self.times.items():
                k = bisect.bisect_left(ts, t)
                if k < len(ts) and ts[k] == t:
                    last_close[s] = self.bars_all[s][k]["c"]
            d = t.astimezone(ET).date()
            if i + 1 == len(bounds) or bounds[i + 1].astimezone(ET).date() != d:
                self.snapshot(d, last_close)
        self.last_close = last_close
        if close_at_end and bounds:
            self._close_end(bounds[-1], last_close)
        return self

    def _close_end(self, t, last_close):
        _CTX["sim"] = self
        for name, bk in self.books():
            for sym in sorted(bk["positions"]):
                p = bk["positions"].pop(sym)
                tr = self.open_rows.pop((name, p["trade_id"]))
                tr.update(exit_raw=last_close.get(sym, p["entry_raw"]), exit_t=iso(t), reason="end_of_replay", gapped=False)
                self.closed_rows.append(tr)
        if self.snapshots:
            d = self.snapshots[-1][0]
            self.snapshots[-1] = (d, {n: [] for n, _b in self.books()}, len(self.closed_rows))

    def kill_days(self):
        return sorted({(e.get("ledger"), e["ts_utc"][:10]) for e in self.out.events if e.get("action") in ("KILL", "WEEK_LIMIT")})
