"""The crypto paper watcher engine. SIMULATED LEDGER on live public quotes: it writes rows to its own files and sends nothing anywhere.
Three ledger instances share one code path (config.yaml 'ledgers'):
  main    fills 24/7 at a fresh ask plus haircut, raw-price triggers. Plumbing check, labeled "not tradeable by Zac".
  zac     Zac-can-act: tickets fill only inside acting windows, no resting stops (variant A), triggers use the haircut-adjusted bid.
  zac_60  same as zac with a 60 dollar book.
UNKNOWN counts as FAIL: stale or crossed quote, frozen quote, source disagreement, missing bar, gap, clock skew, source down."""
import datetime as dt
import json
from zoneinfo import ZoneInfo

from . import data, risk, scoring
from .config import code_sha256, config_hash
from .data import HOUR, UTC, FeedError, floor_hour, iso, parse_time
from .logio import Out
from .stats import net_at

ET = ZoneInfo("America/New_York")
WD = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


class Watcher:
    def __init__(self, cfg, outdir, mode, root=None, commit=None):
        self.cfg, self.mode = cfg, mode
        self.out = Out(outdir, mode)
        self.chash = config_hash(cfg)
        self.code = code_sha256(root) if root else "not computed"
        import os
        self.commit = commit if commit is not None else os.environ.get("WKT_COMMIT", "")
        self.pairs = [p["id"] for p in cfg["pairs"]]
        self.cap = {p["id"]: p["cap_pct"] for p in cfg["pairs"]}
        self.gauge = cfg["market_gauge"]
        self.lcfg = {L["name"]: L for L in cfg["ledgers"]}
        self.st = self.out.load_state(self._fresh_state())
        self.recovered = self.out.recover(self.st)
        for name, L in self.lcfg.items():           # a ledger added in config after the first run starts fresh
            self.st["ledgers"].setdefault(name, self._fresh_ledger(L))
        if self.st.get("config_hash") != self.chash:
            self.out.append_history({"config_hash": self.chash, "code_sha256": self.code, "ts_utc": iso(dt.datetime.now(UTC)),
                                     "previous": self.st.get("config_hash")})
            self.st["config_hash"] = self.chash
        self.bar_cache = {}
        self.q = {}
        self.newbars = {}

    # ------------------------------------------------------------ state
    def _fresh_ledger(self, L):
        return {"cash": float(L["equity"]), "positions": {}, "pending": {}, "day": None, "day_start": None,
                "week": None, "week_start": None, "kill_logged": False, "week_logged": False}

    def _fresh_state(self):
        return {"ledgers": {n: self._fresh_ledger(L) for n, L in self.lcfg.items()}, "next_decision": 0, "next_trade": 0,
                "next_signal": 0, "last_eval_t": {}, "runs": {}, "bar_hashes": {}, "marks": {}, "last_quote_ts": {},
                "last_scan": None, "breaker": {"open": False, "bad": 0, "good": 0}, "ended": False, "journal": None,
                "config_hash": None}

    # ------------------------------------------------------------ logging
    def _stamp(self):
        return {"config_hash": self.chash, "code_sha256": self.code, "commit": self.commit}

    def _log(self, now, pair, action, reason, ledger=None, **extra):
        rec = {"ts_utc": iso(now), "pair": pair, "action": action, "reason": reason}
        if ledger:
            rec["ledger"] = ledger
        rec.update(extra)
        rec.update(self._stamp())
        return self.out.decision(self.st, rec)

    # ------------------------------------------------------------ small helpers
    def tags(self, now):
        d = now.astimezone(ET)
        T = self.cfg["tags"]
        low = T["low_liq_start_hour_et"] <= d.hour < T["low_liq_end_hour_et"]
        return {"weekend": WD[d.weekday()] in T["weekend_days"], "low_liq": low, "weekday": WD[d.weekday()]}

    def in_window(self, now):
        h = now.astimezone(ET).hour
        return any(a <= h < b for a, b in self.cfg["zac_ledger"]["windows_et"])

    def equity(self, L):
        eq = L["cash"]
        for p in L["positions"].values():
            m = self.st["marks"].get(p["pair"])
            eq += p["qty"] * (m["bid"] if m else p["fill"])
        return eq

    def _open_risk(self, L):
        return sum(p["risk_usd"] for p in L["positions"].values())

    # ------------------------------------------------------------ day and week boundary (ET midnight, Monday start)
    def _rollover(self, now):
        d = now.astimezone(ET)
        day = d.date().isoformat()
        wk = (d.date() - dt.timedelta(days=d.weekday())).isoformat()
        for name in self.lcfg:
            L = self.st["ledgers"][name]
            eq = self.equity(L)
            if L["day"] != day:
                L["day"], L["day_start"], L["kill_logged"] = day, eq, False
            if L["week"] != wk:
                L["week"], L["week_start"], L["week_logged"] = wk, eq, False

    def _blocked(self, now, name):
        """Reason a NEW entry is blocked for this ledger, or None. Open positions are never force-closed by these."""
        L, st = self.st["ledgers"][name], self.st
        if st.get("ended"):
            return "end rule applied"
        if st["breaker"]["open"]:
            return "circuit breaker open (source down)"
        eq = self.equity(L)
        if risk.kill_switch_tripped(L["day_start"], eq, self.cfg):
            if not L["kill_logged"]:
                L["kill_logged"] = True
                self._log(now, "*", "KILL", "daily kill switch: equity %.2f is down %s percent or more from day start %.2f" %
                          (eq, self.cfg["rules"]["daily_kill_switch_pct"], L["day_start"] or 0), ledger=name)
            return "daily kill switch"
        if risk.weekly_limit_hit(L["week_start"], eq, self.cfg):
            if not L["week_logged"]:
                L["week_logged"] = True
                self._log(now, "*", "WEEKLY_CAP", "weekly loss cap reached", ledger=name)
            return "weekly loss cap"
        return None

    # ------------------------------------------------------------ the scan
    def scan(self, now, feed):
        cfg, st = self.cfg, self.st
        if st.get("ended"):
            return {"ended": True}
        summ = {"ts": iso(now)}
        last = st.get("last_scan")
        if last and (now - parse_time(last)).total_seconds() > 2 * cfg["scan_interval_seconds"] + 30:
            self._log(now, "*", "OFFLINE", "watcher was not running from %s to %s" % (last, iso(now)), gap_start=last, gap_end=iso(now))
        st["last_scan"] = iso(now)
        if now.astimezone(ET).date().isoformat() > cfg["end_rule"]["last_day"]:
            summ["closed_by_end_rule"] = self.close_out(now)
            self.out.save_state(st)
            return summ

        # skew and quotes
        try:
            skew = feed.skew_seconds()
        except FeedError:
            skew = None
        self.skew = skew
        self.q = {}
        nfail = 0
        for pair in self.pairs:
            try:
                q = feed.quote(pair)
            except FeedError as e:
                self.q[pair] = (False, "UNKNOWN: quote fetch failed: " + str(e), None)
                nfail += 1
                continue
            try:
                cross = feed.cross_mid(pair)
            except FeedError:
                cross = None
            ok, why = data.check_quote(q, now, skew, cross, st["last_quote_ts"].get(pair), cfg)
            st["last_quote_ts"][pair] = iso(q["ts"])
            if ok:
                st["marks"][pair] = {"bid": q["bid"], "ask": q["ask"], "ts": iso(now)}
            self.q[pair] = (ok, why, q)
        self._breaker(now, skew is None or nfail == len(self.pairs))
        self._rollover(now)

        # bars: one fetch per pair per new settled hour
        self.newbars = {}
        expect = floor_hour(now - HOUR - dt.timedelta(minutes=cfg["data"]["bar_settle_minutes"]))
        need = [p for p in self.pairs if st["last_eval_t"].get(p) != iso(expect)]
        fetch = list(need)
        if need and self.gauge not in need and self.bar_cache.get(self.gauge, (None,))[0] != iso(expect):
            fetch.append(self.gauge)
        bars_ok = {}
        for pair in fetch:
            try:
                raw = feed.bars(pair, now, cfg["data"]["bars_lookback_hours"])
            except FeedError as e:
                if pair in need:
                    self._log(now, pair, "UNKNOWN", "UNKNOWN: bars fetch failed: " + str(e))
                continue
            bars, why = data.settled_window(raw, now, cfg)
            if bars is None:
                if pair in need:
                    self._log(now, pair, "UNKNOWN", why)
                continue
            bars_ok[pair] = bars
            self.bar_cache[pair] = (iso(expect), bars)
            changed, newh = data.revisions(pair, bars, st["bar_hashes"].get(pair, {}))
            st["bar_hashes"][pair] = newh
            for k in changed:
                self._log(now, pair, "REVISION", "closed bar %s changed after it was read (decisions that used it are TAINTED)" % k, bar_t=k)
        self.newbars = bars_ok

        # exits, then new evaluations, then fills
        for name in self.lcfg:
            self._manage(now, name)
        evals = 0
        for pair in need:
            if pair in bars_ok:
                cb = self.bar_cache.get(self.gauge)
                self._evaluate(now, pair, bars_ok[pair], cb[1] if cb and cb[0] == iso(expect) else None)
                st["last_eval_t"][pair] = iso(expect)
                evals += 1
        for name in self.lcfg:
            self._fill_pending(now, name)
        summ["evaluations"] = evals

        # scan line
        eq = {n: round(self.equity(st["ledgers"][n]), 4) for n in self.lcfg}
        qs = {p: ({"ok": o, "bid": (q or {}).get("bid"), "ask": (q or {}).get("ask"), "why": w} if q else {"ok": False, "why": w}) for p, (o, w, q) in self.q.items()}
        tg = self.tags(now)
        self._log(now, "*", "SCAN", "scan complete", skew_s=skew, quotes=qs, equity=eq, evaluations=evals, breaker=dict(st["breaker"]),
                  open_counts={n: len(st["ledgers"][n]["positions"]) for n in self.lcfg},
                  pending_counts={n: len(st["ledgers"][n]["pending"]) for n in self.lcfg}, weekend=tg["weekend"], low_liq=tg["low_liq"])
        self.out.save_state(st)
        summ["equity"] = eq
        summ["quotes_ok"] = {p: v[0] for p, v in self.q.items()}
        return summ

    def _breaker(self, now, bad):
        br, n = self.st["breaker"], self.cfg["data"]
        if bad:
            br["bad"], br["good"] = br["bad"] + 1, 0
        else:
            br["good"], br["bad"] = br["good"] + 1, 0
        if not br["open"] and br["bad"] >= n["breaker_scans"]:
            br["open"] = True
            self._log(now, "*", "BREAKER_OPEN", "primary source unusable for %d scans: no new entries" % br["bad"])
        elif br["open"] and br["good"] >= n["breaker_clear_scans"]:
            br["open"] = False
            self._log(now, "*", "BREAKER_CLOSED", "primary source clean for %d scans" % br["good"])

    # ------------------------------------------------------------ evaluation of a new settled bar
    def _evaluate(self, now, pair, bars, gb):
        cfg, st = self.cfg, self.st
        R, F = cfg["rules"], cfg["filters"]
        bh, wh = data.bar_hash(pair, bars[-1]), data.window_hash(pair, bars)
        base = {"bar_t": iso(bars[-1]["t"]), "bar_hash": bh, "window_hash": wh}
        hf = scoring.hard_filters(bars, cfg, now)
        if hf:
            st["runs"].pop(pair, None)
            self._log(now, pair, "UNKNOWN" if "UNKNOWN" in hf else "SKIP", hf, counted=False, **base)
            return
        mood = scoring.market_mood(gb, cfg, now) if gb else None
        cand, note = scoring.evaluate(bars, mood, cfg)
        if cand is None:
            st["runs"].pop(pair, None)
            act = "UNKNOWN" if "UNKNOWN" in note else "NO_SETUP"
            self._log(now, pair, act, note, counted=False, **base)
            return
        run = st["runs"].get(pair)
        if not run or run["setup"] != cand["setup"]:
            run = {"setup": cand["setup"], "counted": False}
        counted = False
        if cand["score"] >= cfg["counting"]["min_score"] and not run["counted"]:
            run["counted"], counted = True, True
        st["runs"][pair] = run
        tg = self.tags(now)
        close, atr_v = cand["entry"], cand["atr"]
        stop_dist = R["atr_stop_multiple"] * atr_v
        sc = cfg["scorecard"]
        cost30 = 2 * sc["pass_haircut_bps"] / 1e4 * close / stop_dist
        cost95 = 2 * (sc["f95"]["fee_bps"] + sc["f95"]["haircut_bps"]) / 1e4 * close / stop_dist
        extra = dict(base, setup=cand["setup"], score=cand["score"], parts=cand["parts"], counted=counted,
                     cost_r=round(cost30, 4), cost_r_f95=round(cost95, 4), stop_pct=round(stop_dist / close * 100, 4),
                     weekend=tg["weekend"], low_liq=tg["low_liq"])
        why = risk.gate_reason(cand["score"], tg["weekday"], cfg)
        if why is None and (tg["weekend"] or tg["low_liq"]) and cand["score"] < cfg["tags"]["extra_gate_score"]:
            why = "weekend or low-liquidity hours: needs score %s or higher, got %.1f" % (cfg["tags"]["extra_gate_score"], cand["score"])
        ok, qwhy, q = self.q.get(pair, (False, "UNKNOWN: no quote this scan", None))
        if why is None and not ok:
            why = qwhy
        if why is None:
            usd24 = sum(b["c"] * b["v"] for b in bars[-24:])
            if usd24 < F["min_24h_usd"]:
                why = "24 hour dollar volume %.0f under %s" % (usd24, F["min_24h_usd"])
        spread_bps = None
        if why is None:
            spread_bps = (q["ask"] - q["bid"]) / ((q["ask"] + q["bid"]) / 2) * 1e4
            lim = F["max_spread_bps_weekend"] if (tg["weekend"] or tg["low_liq"]) else F["max_spread_bps"]
            if spread_bps > lim:
                why = "wide spread %.1f bps over %s" % (spread_bps, lim)
        if why is None and cost30 > F["max_cost_to_risk"]:
            why = "cost to risk %.2f at %s bps over %s" % (cost30, sc["pass_haircut_bps"], F["max_cost_to_risk"])
        if why is None and stop_dist < F["min_stop_to_spread"] * (q["ask"] - q["bid"]):
            why = "stop distance under %s times the spread" % F["min_stop_to_spread"]
        if why is None and st["breaker"]["open"]:
            why = "circuit breaker open"
        if spread_bps is not None:
            extra["spread_bps"] = round(spread_bps, 3)
        if why is not None:
            self._log(now, pair, "UNKNOWN" if why.startswith("UNKNOWN") else "SKIP", why, **extra)
            return
        st["next_signal"] += 1
        sig = {"id": "S%06d" % st["next_signal"], "pair": pair, "setup": cand["setup"], "score": cand["score"], "parts": cand["parts"],
               "bar_t": iso(bars[-1]["t"]), "bar_hash": bh, "close": close, "atr": atr_v, "created": iso(now),
               "weekend": tg["weekend"], "low_liq": tg["low_liq"], "cost_r": round(cost30, 4), "cost_r_f95": round(cost95, 4)}
        did = self._log(now, pair, "SIGNAL", "setup passed every filter", **extra)
        sig["decision_id"] = did
        for name in self.lcfg:
            self._queue(now, name, sig)

    def _queue(self, now, name, sig):
        L = self.st["ledgers"][name]
        pair = sig["pair"]
        why = self._blocked(now, name)
        if why is None and len(L["positions"]) + len(L["pending"]) >= self.cfg["rules"]["max_open_positions"]:
            why = "max open positions (open plus waiting) reached"
        if why is None and (any(p["pair"] == pair for p in L["positions"].values()) or any(p["pair"] == pair for p in L["pending"].values())):
            why = "already holding or waiting on this pair"
        if why:
            self._log(now, pair, "SKIP", why, ledger=name, signal_id=sig["id"])
            return
        L["pending"][sig["id"]] = dict(sig)
        self._log(now, pair, "SIGNAL_QUEUED", "waiting for a fill", ledger=name, signal_id=sig["id"])

    # ------------------------------------------------------------ fills
    def _fill_pending(self, now, name):
        cfg, st = self.cfg, self.st
        L, LC = st["ledgers"][name], self.lcfg[name]
        PB, R = cfg["paper_book"], cfg["rules"]
        for sid in sorted(L["pending"]):
            sig = L["pending"][sid]
            pair = sig["pair"]
            age = (now - parse_time(sig["created"])).total_seconds()
            limit = cfg["zac_ledger"]["ticket_max_age_hours"] * 3600 if LC["kind"] == "zac" else PB["signal_max_age_minutes"] * 60
            if age > limit:
                self._drop(now, name, sig, "EXPIRED", "waited longer than the limit")
                continue
            if LC["kind"] == "zac" and not self.in_window(now):
                continue
            ok, why, q = self.q.get(pair, (False, "UNKNOWN: no quote this scan", None))
            if not ok:
                self._log(now, pair, "UNKNOWN", why + " (no fill, signal waits)", ledger=name, signal_id=sid)
                continue
            blk = self._blocked(now, name)
            if blk:
                self._drop(now, name, sig, "BLOCKED", blk)
                continue
            mid = (q["ask"] + q["bid"]) / 2
            if abs(mid - sig["close"]) > PB["max_gap_atr"] * sig["atr"]:
                self._drop(now, name, sig, "GAP", "fill-time mid %.4f is more than %s ATR from the signal close %.4f" % (mid, PB["max_gap_atr"], sig["close"]))
                continue
            if q["bid"] <= sig["close"] - R["atr_stop_multiple"] * sig["atr"]:
                self._drop(now, name, sig, "STOP_PASSED", "price is already at or under the stop")
                continue
            tg = self.tags(now)
            spread_bps = (q["ask"] - q["bid"]) / mid * 1e4
            lim = cfg["filters"]["max_spread_bps_weekend"] if (tg["weekend"] or tg["low_liq"]) else cfg["filters"]["max_spread_bps"]
            if spread_bps > lim:
                self._log(now, pair, "SKIP", "wide spread %.1f bps over %s at fill time, signal waits" % (spread_bps, lim), ledger=name, signal_id=sid)
                continue
            h = LC["haircut_bps"] + (PB["weekend_extra_bps"] if (tg["weekend"] or tg["low_liq"]) else 0)
            fill = q["ask"] * (1 + h / 1e4)
            eq = self.equity(L)
            qty, det = risk.size_crypto(eq, L["cash"], fill, sig["atr"], sig["score"], cfg, self.cap[pair], self._open_risk(L))
            if qty <= 0:
                self._drop(now, name, sig, "NOT_FILLABLE" if "NOT FILLABLE" in det.get("why", "") else "NO_SIZE", det.get("why", "no size"))
                continue
            self._open(now, name, sig, q, qty, fill, h, det, tg)

    def _drop(self, now, name, sig, code, reason):
        self.st["ledgers"][name]["pending"].pop(sig["id"], None)
        self._log(now, sig["pair"], "DROPPED", "%s: %s" % (code, reason), ledger=name, signal_id=sig["id"])

    def _open(self, now, name, sig, q, qty, fill, h, det, tg):
        cfg, st = self.cfg, self.st
        L = st["ledgers"][name]
        R, fee_bps = cfg["rules"], cfg["paper_book"]["fee_bps_each_side"]
        L["pending"].pop(sig["id"], None)
        st["next_trade"] += 1
        tid = "T%06d" % st["next_trade"]
        rpu = R["atr_stop_multiple"] * sig["atr"]
        stop = fill - rpu
        target = fill + R["reward_multiple"] * rpu
        fee_in = qty * fill * fee_bps / 1e4
        L["cash"] -= qty * fill + fee_in
        pos = {"tid": tid, "pair": sig["pair"], "setup": sig["setup"], "score": sig["score"], "parts": sig["parts"], "entry_ts": iso(now),
               "entry_raw": q["ask"], "fill": fill, "qty": qty, "stop": stop, "target": target, "risk_usd": qty * rpu, "fee_in": fee_in,
               "decision_id": sig["decision_id"], "bar_t": sig["bar_t"], "bar_hash": sig["bar_hash"], "haircut_bps": h,
               "first_bar_t": iso(floor_hour(now) + HOUR), "last_bar_checked": None, "touched": None, "bar_exit": None,
               "weekend": tg["weekend"], "low_liq": tg["low_liq"], "cost_r": sig["cost_r"], "cost_r_f95": sig["cost_r_f95"]}
        L["positions"][tid] = pos
        self._log(now, sig["pair"], "FILL", "entry filled", ledger=name, trade_id=tid, qty=qty, fill=fill, raw_ask=q["ask"], sizing=det,
                  signal_id=sig["id"])
        self.out.trade({"trade_id": tid, "event": "ENTRY", "ts_utc": iso(now), "ledger": name, "pair": sig["pair"], "side": "buy", "qty": qty,
                        "entry_raw": q["ask"], "price_raw": q["ask"], "price_filled": fill, "haircut_bps": h, "fee_usd": fee_in,
                        "reason": "signal " + sig["id"], "setup": sig["setup"], "score": sig["score"], "stop": stop, "target": target,
                        "risk_usd": pos["risk_usd"], "cost_r": sig["cost_r"], "cost_r_f95": sig["cost_r_f95"],
                        "decision_id": sig["decision_id"], "bar_t": sig["bar_t"], "bar_hash": sig["bar_hash"],
                        "weekend": tg["weekend"], "low_liq": tg["low_liq"], "parts": json.dumps(sig["parts"], sort_keys=True), **self._stamp()})

    # ------------------------------------------------------------ open position management
    def _bar_scan(self, p, bars, kind, h):
        """Closed-bar backstop. Every settled bar after entry that has not been checked. Stop first when both sit in one bar."""
        first, last = p["first_bar_t"], p["last_bar_checked"]
        for b in bars:
            k = iso(b["t"])
            if k < first or (last and k <= last):
                continue
            p["last_bar_checked"] = k
            if p.get("bar_exit") or p.get("touched") == "stop":
                continue
            if kind == "main":
                if b["l"] <= p["stop"]:
                    p["bar_exit"] = {"kind": "stop", "raw": min(p["stop"], b["o"]), "bar_t": k}
                elif b["h"] >= p["target"] * (1 + h / 1e4):
                    p["bar_exit"] = {"kind": "target", "raw": p["target"], "bar_t": k}
            else:
                if b["l"] * (1 - h / 1e4) <= p["stop"]:
                    p["touched"] = "stop"
                elif b["h"] * (1 - h / 1e4) >= p["target"] and p.get("touched") is None:
                    p["touched"] = "target"

    def _manage(self, now, name):
        cfg = self.cfg
        L, LC = self.st["ledgers"][name], self.lcfg[name]
        kind, h = LC["kind"], LC["haircut_bps"]
        tstop = dt.timedelta(hours=cfg["rules"]["time_stop_hours"])
        for tid in sorted(L["positions"]):
            p = L["positions"][tid]
            ok, why, q = self.q.get(p["pair"], (False, "UNKNOWN: no quote this scan", None))
            if p["pair"] in self.newbars:
                self._bar_scan(p, self.newbars[p["pair"]], kind, h)
            timed = now - parse_time(p["entry_ts"]) >= tstop
            cand = None
            if kind == "main":
                be = p.get("bar_exit")
                if be and be["kind"] == "stop":
                    cand = (be["raw"], "BAR_BACKSTOP")
                elif ok and q["bid"] <= p["stop"]:
                    cand = (min(p["stop"], q["bid"]), "STOP")
                elif be:
                    cand = (be["raw"], "BAR_BACKSTOP")
                elif ok and q["bid"] >= p["target"]:
                    cand = (p["target"], "TARGET")
                elif ok and timed:
                    cand = (q["bid"], "TIME")
            else:
                if ok:
                    adj = q["bid"] * (1 - h / 1e4)
                    if adj <= p["stop"]:
                        p["touched"] = "stop"
                    elif adj >= p["target"] and p.get("touched") is None:
                        p["touched"] = "target"
                    if self.in_window(now):
                        if p["touched"] == "stop":
                            cand = (q["bid"], "STOP_WINDOW")
                        elif p["touched"] == "target":
                            cand = (q["bid"], "TARGET_WINDOW")
                        elif timed:
                            cand = (q["bid"], "TIME")
            if cand:
                self._close(now, name, p, cand[0], cand[1])
            elif not ok:
                age_min = None
                m = self.st["marks"].get(p["pair"])
                if m:
                    age_min = round((now - parse_time(m["ts"])).total_seconds() / 60.0, 1)
                self._log(now, p["pair"], "STALE_MARK", "no healthy quote: stop and target are UNCHECKED this scan. " + why,
                          ledger=name, trade_id=tid, mark_age_minutes=age_min)

    def _close(self, now, name, p, raw, rule):
        cfg, st = self.cfg, self.st
        L, LC = st["ledgers"][name], self.lcfg[name]
        sc, fee_bps = cfg["scorecard"], cfg["paper_book"]["fee_bps_each_side"]
        h = LC["haircut_bps"]
        fill_x = raw * (1 - h / 1e4)
        fee_out = p["qty"] * fill_x * fee_bps / 1e4
        net = (fill_x - p["fill"]) * p["qty"] - p["fee_in"] - fee_out
        gross = (raw - p["entry_raw"]) * p["qty"]
        r = net / p["risk_usd"] if p["risk_usd"] else 0.0
        nets = {str(b): round(net_at(p["entry_raw"], raw, p["qty"], b, fee_bps, 0.0), 6) for b in sc["haircut_views_bps"]}
        nets["F95"] = round(net_at(p["entry_raw"], raw, p["qty"], sc["f95"]["haircut_bps"], sc["f95"]["fee_bps"], 0.0), 6)
        surv = {k: v > 0 for k, v in nets.items()}
        L["cash"] += p["qty"] * fill_x - fee_out
        L["positions"].pop(p["tid"], None)
        self._log(now, p["pair"], "EXIT", "exit by " + rule, ledger=name, trade_id=p["tid"], raw=raw, fill=fill_x, net=net, r=r)
        self.out.trade({"trade_id": p["tid"], "event": "EXIT", "ts_utc": iso(now), "ledger": name, "pair": p["pair"], "side": "sell",
                        "qty": p["qty"], "entry_raw": p["entry_raw"], "price_raw": raw, "price_filled": fill_x, "haircut_bps": h,
                        "fee_usd": fee_out, "reason": rule, "exit_rule": rule, "setup": p["setup"], "score": p["score"],
                        "stop": p["stop"], "target": p["target"], "risk_usd": p["risk_usd"], "pnl_gross": gross, "pnl_net": net,
                        "r_net": r, "cost_r": p["cost_r"], "cost_r_f95": p["cost_r_f95"], "nets": json.dumps(nets, sort_keys=True),
                        "survives": json.dumps(surv, sort_keys=True), "decision_id": p["decision_id"], "bar_t": p["bar_t"],
                        "bar_hash": p["bar_hash"], "weekend": p["weekend"], "low_liq": p["low_liq"], **self._stamp()})

    def close_out(self, now):
        """End rule: close every open paper position at the last good bid, drop waiting signals, stop scanning."""
        n = 0
        for name in self.lcfg:
            L = self.st["ledgers"][name]
            for sid in sorted(L["pending"]):
                self._drop(now, name, L["pending"][sid], "END_RULE", "end rule")
            for tid in sorted(L["positions"]):
                p = L["positions"][tid]
                m = self.st["marks"].get(p["pair"])
                self._close(now, name, p, m["bid"] if m else p["fill"], "END_RULE")
                n += 1
        self.st["ended"] = True
        self._log(now, "*", "ENDED", "end rule applied, %d open positions closed at the last good bid" % n)
        return n
