"""Tests for the WKT crypto paper watcher. Run: python -I -m unittest discover -s tests -v   (from the watcher folder)
Letters match DESIGN.md section 11. No network is used anywhere in this file: the gate gets a fake transport, the engine gets a demo feed."""
import ast
import copy
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from wkt_crypto import data, demo, engine, guards, http_gate, risk, scorecard  # noqa: E402
from wkt_crypto.config import code_sha256, config_hash, load_config, validate  # noqa: E402
from wkt_crypto.data import FeedError, iso  # noqa: E402
from wkt_crypto.stats import net_at  # noqa: E402

UTC = dt.timezone.utc
STOCK = r"D:\WKP\software\wkt-alpaca-watcher\wkt"


def cfg_new(**over):
    c = load_config(os.path.join(ROOT, "config.yaml"))
    for k, v in over.items():
        sect, key = k.split("__") if "__" in k else (None, k)
        if sect:
            c[sect][key] = v
        else:
            c[key] = v
    return c


def T(y, mo, d, h=0, mi=0, s=0):
    return dt.datetime(y, mo, d, h, mi, s, tzinfo=UTC)


def put_quote(w, pair, bid, ask, now, ok=True, why="UNKNOWN: test"):
    q = {"bid": bid, "ask": ask, "price": (bid + ask) / 2, "ts": now}
    w.q[pair] = (ok, None if ok else why, q)
    if ok:
        w.st["marks"][pair] = {"bid": bid, "ask": ask, "ts": iso(now)}


def mksig(pair, close, atr, score=85.0, sid="S000001", created=None, **kw):
    s = {"id": sid, "pair": pair, "setup": "trend_pullback", "score": score, "parts": {"base": 55}, "bar_t": "2026-03-03T12:00:00Z",
         "bar_hash": "h", "close": close, "atr": atr, "created": created or "2026-03-03T15:00:00Z", "weekend": False, "low_liq": False,
         "cost_r": 0.3, "cost_r_f95": 1.4, "decision_id": "D000000"}
    s.update(kw)
    return s


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="wktc_")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def watcher(self, cfg=None, sub="a"):
        return engine.Watcher(cfg or cfg_new(), os.path.join(self.tmp, sub), "test", root=ROOT, commit="t")

    def flush(self, w):
        w.out.save_state(w.st)

    def read_dec(self, w):
        self.flush(w)
        return scorecard.read_decisions(w.out.decisions)

    def read_trades(self, w):
        self.flush(w)
        return scorecard.read_trades(w.out.trades)


# ---------------------------------------------------------------- A, B, E, K: security
class TestSecurity(Base):
    def test_A_source_tree_is_clean(self):
        self.assertEqual(guards.scan_source(ROOT), [])

    def test_A_scan_catches_planted_problems(self):
        t = os.path.join(self.tmp, "copy")
        shutil.copytree(ROOT, t, ignore=shutil.ignore_patterns("demo-out", "__pycache__", "tests"))
        p = os.path.join(t, "wkt_crypto", "engine.py")
        with open(p, "a", encoding="utf-8") as f:
            f.write("\nimport requests\nimport urllib.request\nX = 'https://evil.example.com/x'\nDO = 'place" + "_order'\nM = 'PO" + "ST'\n")
        v = " | ".join(guards.scan_source(t))
        for needle in ("requests", "urllib.request", "evil.example.com", "place_order", "banned HTTP verb"):
            self.assertIn(needle, v)

    def test_A_gate_blocks_before_transport(self):
        calls = []
        g = http_gate.Gate(transport=lambda url, to: (calls.append(url), (200, b"{}"))[1], sleep=lambda s: None)
        bad = [("api.coinbase.com", "/products/BTC-USD/ticker", {}),
               ("api.exchange.coinbase.com", "/orders", {}),
               ("api.exchange.coinbase.com", "/accounts", {}),
               ("api.exchange.coinbase.com", "/products/BTC-USD/orders", {}),
               ("api.exchange.coinbase.com", "/products/XRP-USD/ticker", {}),
               ("api.exchange.coinbase.com", "/products/BTC-USD/ticker/../../accounts", {}),
               ("api.exchange.coinbase.com", "/products/BTC-USD/ticker", {"side": "buy"}),
               ("api.kraken.com", "/0/private/Balance", {}),
               ("api.kraken.com", "/0/public/Ticker", {"nonce": "1"}),
               ("api.robinhood.com", "/api/v1/crypto/trading/orders/", {}),
               ("api.alpaca.markets", "/v2/orders", {})]
        for host, path, params in bad:
            with self.assertRaises(http_gate.GateError, msg=(host, path)):
                g.get(host, path, params)
        for verb in ("POST", "PUT", "DELETE", "PATCH", "HEAD", "get"):
            with self.assertRaises(http_gate.GateError):
                g.get("api.exchange.coinbase.com", "/time", method=verb)
        self.assertEqual(calls, [])
        self.assertEqual(g.get("api.exchange.coinbase.com", "/time"), {})
        self.assertEqual(len(calls), 1)
        self.assertTrue(calls[0].startswith("https://api.exchange.coinbase.com/time"))

    def test_A_gate_status_and_json_handling(self):
        for status in (301, 403, 429, 500, 503):
            g = http_gate.Gate(transport=lambda u, t, s=status: (s, b""), sleep=lambda s: None)
            with self.assertRaises(http_gate.GateError):
                g.get("api.exchange.coinbase.com", "/time")
        g = http_gate.Gate(transport=lambda u, t: (200, b"not json"), sleep=lambda s: None)
        with self.assertRaises(http_gate.GateError):
            g.get("api.exchange.coinbase.com", "/time")

    def test_A_gate_rate_limit_and_no_redirect(self):
        sleeps, now = [], [0.0]
        g = http_gate.Gate(transport=lambda u, t: (200, b"{}"), sleep=lambda s: sleeps.append(round(s, 3)), clock=lambda: now[0])
        g.get("api.exchange.coinbase.com", "/time")
        g.get("api.exchange.coinbase.com", "/time")
        g.get("api.kraken.com", "/0/public/Ticker", {"pair": "XBTUSD"})
        g.get("api.kraken.com", "/0/public/Ticker", {"pair": "XBTUSD"})
        self.assertEqual(sleeps, [0.2, 1.0])
        self.assertIsNone(http_gate._NoRedirect().redirect_request(None, None, 301, "", {}, "https://elsewhere.example"))

    def test_A_only_gate_imports_network_libraries(self):
        for p in guards.source_files(ROOT):
            src = open(p, encoding="utf-8").read()
            tree = ast.parse(src)
            mods = set()
            for n in ast.walk(tree):
                if isinstance(n, ast.Import):
                    mods |= {a.name.split(".")[0] for a in n.names}
                elif isinstance(n, ast.ImportFrom) and n.module:
                    mods.add(n.module.split(".")[0])
            net = mods & {"urllib", "http", "socket", "requests", "httpx", "ssl", "subprocess", "asyncio", "ftplib", "smtplib"}
            if os.path.basename(p) != "http_gate.py":
                self.assertEqual(net, set(), p)
            else:
                self.assertEqual(net, {"urllib"})

    def test_B_no_live_path(self):
        c = cfg_new()
        c["mode"] = "live"
        with self.assertRaises(ValueError):
            validate(c)
        with self.assertRaises(guards.GuardError):
            guards.assert_paper(c)
        guards.assert_allowlist_read_only()
        for host, rules in http_gate.ALLOW.items():
            for rx, names in rules:
                self.assertNotRegex(rx.pattern, r"(?i)ord" + "er|acc" + "ount|hold" + "ing|can" + "cel")

    def test_B_startup_refuses_planted_source(self):
        t = os.path.join(self.tmp, "copy")
        shutil.copytree(ROOT, t, ignore=shutil.ignore_patterns("demo-out", "__pycache__", "tests"))
        with open(os.path.join(t, "wkt_crypto", "ledger_x.py"), "w", encoding="utf-8") as f:
            f.write("import socket\n")
        with self.assertRaises(guards.GuardError):
            guards.startup_asserts(cfg_new(), t)

    def test_B_counted_gate_needs_release_file(self):
        with self.assertRaises(guards.GuardError):
            guards.counted_gate(self.tmp, False)
        with self.assertRaises(guards.GuardError):
            guards.counted_gate(self.tmp, True)
        open(os.path.join(self.tmp, "GO-COUNTED.flag"), "w").close()
        self.assertTrue(guards.counted_gate(self.tmp, True))
        self.assertFalse(os.path.exists(os.path.join(ROOT, "GO-COUNTED.flag")))

    def test_E_no_skill_or_order_file_access(self):
        for p in guards.source_files(ROOT):
            if os.path.basename(p) == "guards.py":
                continue
            src = open(p, encoding="utf-8").read()
            self.assertNotRegex(src, r"(?i)trader[\\/]|\.claude[\\/]skills|trader-(scanner|budget|entry|exit|risk)|orders\.json", p)

    def test_K_config_rejects_secret_looking_value(self):
        c = cfg_new()
        c["pairs"][0]["kraken"] = "A" * 20 + "b" * 20
        with self.assertRaises(ValueError):
            validate(c)

    def test_K_planted_key_never_reaches_files_or_output(self):
        fake1, fake2 = "FAKEKEYabcdef0123456789ABCDEFghijkl", "PRIVATEfakeBASE64+/abcdefghijklmnopqrstuvwxyz0123456789=="
        with mock.patch.dict(os.environ, {"ROBINHOOD_CRYPTO_API_KEY": fake1, "ROBINHOOD_CRYPTO_PRIVATE_KEY": fake2}):
            out = os.path.join(self.tmp, "k")
            w, _ = demo.run_demo(cfg_new(), out, root=ROOT, days=1)
            # force an error path too
            g = http_gate.Gate(transport=lambda u, t: (_ for _ in ()).throw(RuntimeError(fake1)), sleep=lambda s: None)
            try:
                g.get("api.exchange.coinbase.com", "/time")
            except http_gate.GateError as e:
                self.assertNotIn(fake1, str(e))
        for fn in os.listdir(out):
            txt = open(os.path.join(out, fn), encoding="utf-8", errors="replace").read()
            self.assertNotIn(fake1, txt)
            self.assertNotIn(fake2, txt)
            for tok in re.findall(r"[A-Za-z0-9+/=]{40,}", txt):
                self.assertTrue(re.fullmatch(r"[0-9a-f]{64}|[0-9a-f]{40}", tok), "long token in " + fn)


# ---------------------------------------------------------------- data layer: G, H, L
class TestData(Base):
    def test_candle_parse_shapes(self):
        rows = [[1700003600, 1, 3, 2, 2.5, 10], [1700000000, 1, 3, 2, 2.5, 10]]
        b = data.parse_candles(rows)
        self.assertEqual([x["t"] for x in b], sorted(x["t"] for x in b))
        for bad in ([[1, 2, 3, 4, 5]], [[1, 2, 3, 4, 5, 6, 7]], "x", [[1, "a", 3, 4, 5, 6]], [[1, float("nan"), 3, 4, 5, 6]]):
            with self.assertRaises(FeedError):
                data.parse_candles(bad)
        start = dt.datetime.fromtimestamp(1700001000, tz=UTC)
        self.assertEqual(len(data.parse_candles(rows, start)), 1)

    def _bars(self, now, n=100, skip=None):
        cfg = cfg_new()
        last = data.floor_hour(now - data.HOUR - dt.timedelta(minutes=cfg["data"]["bar_settle_minutes"]))
        bars = []
        for i in range(n + 3):
            t = last - dt.timedelta(hours=n - 1 - i)
            if skip is not None and i == skip:
                continue
            bars.append({"t": t, "o": 1, "h": 1, "l": 1, "c": 1, "v": 1})
        return cfg, bars

    def test_H_closed_bar_rule_gap_and_short_history(self):
        now = T(2026, 3, 3, 15, 20)
        cfg, bars = self._bars(now)
        ok, why = data.settled_window(bars, now, cfg)
        self.assertIsNone(why)
        self.assertEqual(ok[-1]["t"], T(2026, 3, 3, 13))      # the 14:00 bar ends 15:00, settles at 16:00. 15:20 minus 2 h = 13:20
        cfg, bars = self._bars(now, skip=60)
        ok, why = data.settled_window(bars, now, cfg)
        self.assertIsNone(ok)
        self.assertIn("missing", why)
        cfg, bars = self._bars(now, n=40)
        ok, why = data.settled_window(bars, now, cfg)
        self.assertIsNone(ok)
        self.assertIn("settled bars", why)
        cfg, bars = self._bars(now)
        bars = [b for b in bars if b["t"] < T(2026, 3, 3, 13)]
        ok, why = data.settled_window(bars, now, cfg)
        self.assertIsNone(ok)
        self.assertIn("missing", why)

    def test_revision_watch(self):
        now = T(2026, 3, 3, 15, 20)
        cfg, bars = self._bars(now)
        ch, h = data.revisions("BTC-USD", bars, {})
        self.assertEqual(ch, [])
        bars[-3] = dict(bars[-3], c=1.5)
        ch2, h2 = data.revisions("BTC-USD", bars, h)
        self.assertEqual(ch2, [iso(bars[-3]["t"])])

    def _q(self, now, **kw):
        q = {"bid": 100.0, "ask": 100.02, "ts": now - dt.timedelta(seconds=2)}
        q.update(kw)
        return q

    def test_G_quote_health(self):
        cfg, now = cfg_new(), T(2026, 3, 3, 15, 0)
        ok, why = data.check_quote(self._q(now), now, 0.1, 100.01, None, cfg)
        self.assertTrue(ok)
        cases = {
            "stale": (self._q(now, ts=now - dt.timedelta(seconds=40)), 0.1, 100.01, None, "old"),
            "crossed": (self._q(now, bid=100.1, ask=100.0), 0.1, 100.05, None, "crossed"),
            "equal": (self._q(now, bid=100.0, ask=100.0), 0.1, 100.0, None, "crossed"),
            "frozen": (self._q(now), 0.1, 100.01, iso(now - dt.timedelta(seconds=2)), "frozen"),
            "skew": (self._q(now), 10.0, 100.01, None, "skew"),
            "skew unknown": (self._q(now), None, 100.01, None, "skew"),
            "disagree": (self._q(now), 0.1, 101.0, None, "disagree"),
            "no cross": (self._q(now), 0.1, None, None, "cross"),
            "insane spread": (self._q(now, bid=90.0, ask=100.0), 0.1, 95.0, None, "sanity"),
            "zero": (self._q(now, bid=0.0), 0.1, 100.0, None, "missing"),
            "nan": (self._q(now, ask=float("nan")), 0.1, 100.0, None, "missing"),
            "future": (self._q(now, ts=now + dt.timedelta(seconds=60)), 0.1, 100.01, None, "future"),
        }
        for name, (q, skew, cross, last, needle) in cases.items():
            ok, why = data.check_quote(q, now, skew, cross, last, cfg)
            self.assertFalse(ok, name)
            self.assertIn(needle, why, name)

    def test_live_feed_parsing_with_fake_gate(self):
        now = T(2026, 3, 3, 15, 0)

        class G:
            def get(self, host, path, params=None):
                if path == "/time":
                    return {"iso": "2026-03-03T15:00:00.123456789Z", "epoch": 1772550000.1}
                if path.endswith("/ticker"):
                    return {"bid": "100.0", "ask": "100.1", "price": "100.05", "time": "2026-03-03T14:59:59.123456789Z"}
                if path.endswith("/candles"):
                    return [[1772550000, 1, 3, 2, 2.5, 10]]
                return {"error": [], "result": {"XXBTZUSD": {"a": ["100.2", "1", "1"], "b": ["100.0", "1", "1"]}}}
        f = data.LiveFeed(G(), {"BTC-USD": "XBTUSD"}, lambda: now)
        q = f.quote("BTC-USD")
        self.assertEqual((q["bid"], q["ask"]), (100.0, 100.1))
        self.assertAlmostEqual(f.cross_mid("BTC-USD"), 100.1)
        self.assertEqual(len(f.bars("BTC-USD", now, 130)), 1)

    def test_live_feed_errors_become_feed_errors(self):
        class G:
            def get(self, *a, **k):
                raise http_gate.GateError("http status 429")
        f = data.LiveFeed(G(), {"BTC-USD": "XBTUSD"}, lambda: T(2026, 3, 3))
        for fn in (f.skew_seconds, lambda: f.quote("BTC-USD"), lambda: f.cross_mid("BTC-USD"), lambda: f.bars("BTC-USD", T(2026, 3, 3), 130)):
            with self.assertRaises(FeedError):
                fn()


# ---------------------------------------------------------------- risk: C, D, F
class TestRisk(Base):
    def test_F_size_caps_and_loss(self):
        cfg = cfg_new()
        q, det = risk.size_crypto(100000, 100000, 60000, 600, 85, cfg, 25, 0.0)      # risk size 0.83, cap 0.4166
        self.assertEqual(det["binding"], "position cap")
        self.assertLessEqual(q * 60000, 100000 * 0.25 + 1e-6)
        q2, det2 = risk.size_crypto(100000, 100000, 60000, 6000, 85, cfg, 25, 0.0)   # huge ATR: risk size binds
        self.assertEqual(det2["binding"], "risk")
        self.assertLessEqual(q2 * 12000 / 100000 * 100, 1.0 + 1e-6)
        q3, det3 = risk.size_crypto(100000, 100000, 150, 3, 85, cfg, 15, 0.0)         # tier 2 cap 15 percent
        self.assertLessEqual(q3 * 150, 15000 + 1e-6)
        q4, det4 = risk.size_crypto(100000, 100000, 60000, 6000, 85, cfg, 25, 3900.0)  # open risk headroom 100 USD
        self.assertEqual(det4["binding"], "open risk cap")
        self.assertLessEqual(q4 * 12000, 100.0 + 1e-6)
        q5, d5 = risk.size_crypto(100000, 5000, 60000, 600, 85, cfg, 25, 0.0)         # cash binds
        self.assertLessEqual(q5 * 60000, 5000 + 1e-6)
        for score, pct in ((69, 0.0), (70, 0.5), (79.9, 0.5), (80, 1.0), (90, 2.0)):
            self.assertEqual(risk.risk_pct_for(score, cfg), pct)
        qz, dz = risk.size_crypto(100000, 100000, 60000, 600, 65, cfg, 25, 0.0)
        self.assertEqual(qz, 0.0)

    def test_F_max_loss_refused_not_shrunk(self):
        cfg = cfg_new()
        cfg["sizing"]["max_loss_per_trade_pct"] = 3
        cfg["rules"]["risk_per_trade_pct"] = {70: 5.0}     # a planned 5 percent risk is capped to 3 by min(), so size is cut, not stop moved
        q, det = risk.size_crypto(100000, 100000, 100, 5, 85, cfg, 100, 0.0)
        self.assertLessEqual(q * 10 / 100000 * 100, 3.0 + 1e-6)

    def test_F_sixty_dollar_view(self):
        cfg = cfg_new()
        q, det = risk.size_crypto(60, 60, 60000, 600, 75, cfg, 25, 0.0)
        self.assertLessEqual(q * 60000, 15.0 + 1e-6)
        cfg["paper_book"]["min_order_usd"] = 20.0
        q, det = risk.size_crypto(60, 60, 60000, 600, 75, cfg, 25, 0.0)
        self.assertEqual(q, 0.0)
        self.assertIn("NOT FILLABLE", det["why"])

    def test_C_kill_switch_stops_new_entries_keeps_positions(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        w._rollover(now)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, now)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600)
        w._fill_pending(now, "main")
        L = w.st["ledgers"]["main"]
        self.assertEqual(len(L["positions"]), 1)
        pos = next(iter(L["positions"].values()))
        self.assertAlmostEqual(pos["qty"] * pos["fill"], 25000.0, delta=60)       # 25 percent cap binds
        self.assertIsNone(w._blocked(now, "main"))
        later = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", 60000 * 0.70, 60000 * 0.70 + 10, later, ok=False)    # unhealthy: stop cannot run, the mark is the last good one
        w.st["marks"]["BTC-USD"] = {"bid": 60000 * 0.70, "ask": 60000 * 0.70 + 10, "ts": iso(later)}
        self.assertEqual(w._blocked(later, "main"), "daily kill switch")
        w._queue(later, "main", mksig("ETH-USD", 3000, 30, sid="S000002"))
        self.assertEqual(len(L["pending"]), 0)
        self.assertEqual(len(L["positions"]), 1)                                     # position is not force-closed
        dec = self.read_dec(w)
        self.assertEqual(sum(1 for d in dec if d["action"] == "KILL"), 1)
        self.assertTrue(any(d["action"] == "SKIP" and "kill" in d["reason"] for d in dec))
        w._blocked(later, "main")                                                    # KILL is logged once per day
        self.assertEqual(sum(1 for d in self.read_dec(w) if d["action"] == "KILL"), 1)

    def test_C_just_under_five_percent_does_not_trip(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        w._rollover(now)
        L = w.st["ledgers"]["main"]
        L["cash"] = 100000 * 0.9501
        self.assertIsNone(w._blocked(now, "main"))
        L["cash"] = 100000 * 0.95
        self.assertEqual(w._blocked(now, "main"), "daily kill switch")

    def test_C_day_rolls_at_et_midnight_including_dst(self):
        w = self.watcher()
        L = w.st["ledgers"]["main"]
        w._rollover(T(2026, 3, 8, 4, 59))                  # 23:59 EST Mar 7
        self.assertEqual(L["day"], "2026-03-07")
        L["cash"] = 90000.0
        w._rollover(T(2026, 3, 8, 5, 1))                   # 00:01 EST Mar 8
        self.assertEqual(L["day"], "2026-03-08")
        self.assertEqual(L["day_start"], 90000.0)
        w._rollover(T(2026, 3, 9, 3, 59))                  # 23:59 EDT Mar 8 (DST began at 02:00 EST)
        self.assertEqual(L["day"], "2026-03-08")
        w._rollover(T(2026, 3, 9, 4, 1))                   # 00:01 EDT Mar 9
        self.assertEqual(L["day"], "2026-03-09")
        self.assertFalse(L["kill_logged"])

    def test_D_weekly_cap_blocks_until_monday_midnight_et(self):
        w = self.watcher()
        L = w.st["ledgers"]["main"]
        mon = T(2026, 3, 2, 15, 0)
        w._rollover(mon)
        self.assertEqual(L["week"], "2026-03-02")
        # lose 3 percent a day on two days: no daily kill, weekly cap at 6 percent
        L["cash"] = 100000 * 0.97
        w._rollover(T(2026, 3, 3, 15, 0))
        L["cash"] = 100000 * 0.94
        d = T(2026, 3, 4, 15, 0)
        w._rollover(d)
        L["cash"] = 100000 * 0.939
        self.assertEqual(w._blocked(d, "main"), "weekly loss cap")
        sun = T(2026, 3, 9, 3, 30)                        # Sunday 23:30 EDT (DST began Mar 8)
        w._rollover(sun)
        self.assertEqual(L["week"], "2026-03-02")
        self.assertEqual(w._blocked(sun, "main"), "weekly loss cap")
        nxt = T(2026, 3, 9, 4, 1)                         # Monday 00:01 EDT Mar 9
        w._rollover(nxt)
        self.assertEqual(L["week"], "2026-03-09")
        self.assertIsNone(w._blocked(nxt, "main"))

    def test_gate_reason_monday_and_scores(self):
        cfg = cfg_new()
        self.assertIsNone(risk.gate_reason(75, "Tue", cfg))
        self.assertIn("watch day", risk.gate_reason(85, "Mon", cfg))
        self.assertIsNone(risk.gate_reason(90, "Mon", cfg))
        self.assertIn("under", risk.gate_reason(69.9, "Tue", cfg))
        self.assertEqual(risk.gate_reason(None, "Tue", cfg), "UNKNOWN score")


# ---------------------------------------------------------------- ledgers: I, O, P and exits
class TestLedger(Base):
    def _fill_main(self, w, now, close=60005, atr=600, score=85, pair="BTC-USD", bid=60000.0, ask=60010.0, name="main"):
        put_quote(w, pair, bid, ask, now)
        w._rollover(now)
        w.st["ledgers"][name]["pending"]["S000001"] = mksig(pair, close, atr, score, created=iso(now))
        w._fill_pending(now, name)
        return w.st["ledgers"][name]

    def test_entry_math_fill_stop_target(self):
        w = self.watcher()
        L = self._fill_main(w, T(2026, 3, 3, 15, 0))
        p = next(iter(L["positions"].values()))
        self.assertAlmostEqual(p["fill"], 60010 * 1.0015)
        self.assertAlmostEqual(p["stop"], p["fill"] - 1200)
        self.assertAlmostEqual(p["target"], p["fill"] + 2.5 * 1200)
        self.assertAlmostEqual(L["cash"], 100000 - p["qty"] * p["fill"])

    def test_I_entry_gap_drops_signal(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        put_quote(w, "BTC-USD", 60000 + 700, 60010 + 700, now)           # mid more than 1 ATR (600) above the signal close
        w._rollover(now)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(now))
        w._fill_pending(now, "main")
        L = w.st["ledgers"]["main"]
        self.assertEqual((len(L["positions"]), len(L["pending"])), (0, 0))
        self.assertTrue(any(d["action"] == "DROPPED" and "GAP" in d["reason"] for d in self.read_dec(w)))

    def test_I_stop_gap_exits_at_worse_of_stop_and_bid(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        later = now + dt.timedelta(minutes=15)
        gap_bid = p["stop"] - 3000
        put_quote(w, "BTC-USD", gap_bid, gap_bid + 10, later)
        w._manage(later, "main")
        self.assertEqual(len(L["positions"]), 0)
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT"][0]
        self.assertEqual(ex["exit_rule"], "STOP")
        self.assertAlmostEqual(float(ex["price_raw"]), gap_bid)                   # the bid, which is worse than the stop
        self.assertAlmostEqual(float(ex["price_filled"]), gap_bid * (1 - 0.0015))
        self.assertLess(float(ex["pnl_net"]), 0)

    def test_stop_just_above_does_not_exit_and_target_exit(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        t1 = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", p["stop"] + 1, p["stop"] + 11, t1)
        w._manage(t1, "main")
        self.assertEqual(len(L["positions"]), 1)
        t2 = t1 + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", p["target"] + 5, p["target"] + 15, t2)
        w._manage(t2, "main")
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT"][0]
        self.assertEqual(ex["exit_rule"], "TARGET")
        self.assertAlmostEqual(float(ex["price_raw"]), p["target"])
        self.assertGreater(float(ex["pnl_net"]), 0)

    def test_time_stop_after_72_hours(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        t1 = now + dt.timedelta(hours=71, minutes=45)
        put_quote(w, "BTC-USD", 60500.0, 60510.0, t1)
        w._manage(t1, "main")
        self.assertEqual(len(L["positions"]), 1)
        t2 = now + dt.timedelta(hours=72)
        put_quote(w, "BTC-USD", 60500.0, 60510.0, t2)
        w._manage(t2, "main")
        self.assertEqual(len(L["positions"]), 0)
        self.assertEqual([t for t in self.read_trades(w) if t["event"] == "EXIT"][0]["exit_rule"], "TIME")

    def test_bar_backstop_stop_first_when_both_in_one_bar(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        bar = {"t": T(2026, 3, 3, 16), "o": 60100.0, "h": p["target"] * 1.01, "l": p["stop"] - 50, "c": 60100.0, "v": 1.0}
        later = now + dt.timedelta(hours=3)
        w.newbars = {"BTC-USD": [bar]}
        put_quote(w, "BTC-USD", 60300.0, 60310.0, later)                         # quote is fine and inside the range
        w._manage(later, "main")
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT"][0]
        self.assertEqual(ex["exit_rule"], "BAR_BACKSTOP")
        self.assertAlmostEqual(float(ex["price_raw"]), p["stop"])                  # stop, not target
        self.assertAlmostEqual(float(ex["price_filled"]), p["stop"] * (1 - 0.0015))

    def test_bar_backstop_gap_open_below_stop_uses_open(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        bar = {"t": T(2026, 3, 3, 16), "o": p["stop"] - 400, "h": p["stop"] - 300, "l": p["stop"] - 900, "c": p["stop"] - 500, "v": 1.0}
        w.newbars = {"BTC-USD": [bar]}
        later = now + dt.timedelta(hours=3)
        put_quote(w, "BTC-USD", 60300.0, 60310.0, later)
        w._manage(later, "main")
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT"][0]
        self.assertAlmostEqual(float(ex["price_raw"]), p["stop"] - 400)

    def test_bar_before_entry_is_not_used(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 30)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        self.assertEqual(p["first_bar_t"], "2026-03-03T16:00:00Z")
        bar = {"t": T(2026, 3, 3, 15), "o": 1.0, "h": 1.0, "l": 1.0, "c": 1.0, "v": 1.0}   # the entry hour itself
        w.newbars = {"BTC-USD": [bar]}
        later = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", 60300.0, 60310.0, later)
        w._manage(later, "main")
        self.assertEqual(len(L["positions"]), 1)

    def test_unhealthy_quote_leaves_position_flagged_stale(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        later = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", 1.0, 2.0, later, ok=False)
        w._manage(later, "main")
        self.assertEqual(len(L["positions"]), 1)
        self.assertTrue(any(d["action"] == "STALE_MARK" for d in self.read_dec(w)))

    def test_O_haircut_ladder_exact(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        L = self._fill_main(w, now)
        p = next(iter(L["positions"].values()))
        qty, e = p["qty"], p["entry_raw"]
        t2 = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", p["target"] + 5, p["target"] + 15, t2)
        w._manage(t2, "main")
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT"][0]
        nets = json.loads(ex["nets"])
        x = p["target"]
        for b in (5, 10, 15, 30, 50, 100):
            self.assertAlmostEqual(nets[str(b)], (x * (1 - b / 1e4) - e * (1 + b / 1e4)) * qty, places=4)
        fe, fx = e * 1.0005, x * 0.9995
        self.assertAlmostEqual(nets["F95"], (fx - fe) * qty - fe * qty * 0.0095 - fx * qty * 0.0095, places=4)
        self.assertGreater(nets["5"], nets["30"])
        self.assertGreater(nets["30"], nets["100"])
        surv = json.loads(ex["survives"])
        self.assertEqual(surv["5"], nets["5"] > 0)
        # the engine's own net at 15 bps (the main ledger haircut) equals the ladder row at 15
        self.assertAlmostEqual(float(ex["pnl_net"]), nets["15"], places=4)
        self.assertAlmostEqual(net_at(100, 110, 1, 30, 0, 0), (110 * 0.997 - 100 * 1.003))

    def test_P_zac_ledger_waits_for_window_and_exits_at_window_bid(self):
        w = self.watcher()
        t14 = T(2026, 3, 3, 19, 0)                     # 14:00 EST Tuesday, outside both windows
        put_quote(w, "BTC-USD", 60000.0, 60010.0, t14)
        w._rollover(t14)
        w.st["ledgers"]["zac"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(t14))
        w._fill_pending(t14, "zac")
        Z = w.st["ledgers"]["zac"]
        self.assertEqual((len(Z["positions"]), len(Z["pending"])), (0, 1))
        t18 = T(2026, 3, 3, 23, 0)                     # 18:00 EST
        put_quote(w, "BTC-USD", 60000.0, 60010.0, t18)
        w._fill_pending(t18, "zac")
        self.assertEqual(len(Z["positions"]), 1)
        p = next(iter(Z["positions"].values()))
        self.assertAlmostEqual(p["fill"], 60010 * 1.003)                     # 30 bps haircut on the Zac ledger
        # stop touched at 20:00 EST... no, at 21:30 EST (outside the window): no exit yet
        t2130 = T(2026, 3, 4, 2, 30)
        low = p["stop"] / (1 - 0.003) - 10
        put_quote(w, "BTC-USD", low, low + 10, t2130)
        w._manage(t2130, "zac")
        self.assertEqual(len(Z["positions"]), 1)
        self.assertEqual(p["touched"], "stop")
        # next window the price has recovered above the stop: exit is at the window bid, not the stop
        t12 = T(2026, 3, 4, 17, 0)                     # 12:00 EST Wednesday
        put_quote(w, "BTC-USD", 60500.0, 60510.0, t12)
        w._manage(t12, "zac")
        self.assertEqual(len(Z["positions"]), 0)
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT" and t["ledger"] == "zac"][0]
        self.assertEqual(ex["exit_rule"], "STOP_WINDOW")
        self.assertAlmostEqual(float(ex["price_raw"]), 60500.0)
        self.assertNotAlmostEqual(float(ex["price_raw"]), p["stop"])

    def test_P_zac_variant_a_target_exits_at_window_bid_not_target(self):
        w = self.watcher()
        t18 = T(2026, 3, 3, 23, 0)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, t18)
        w._rollover(t18)
        w.st["ledgers"]["zac"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(t18))
        w._fill_pending(t18, "zac")
        Z = w.st["ledgers"]["zac"]
        p = next(iter(Z["positions"].values()))
        tt = T(2026, 3, 4, 1, 0)                       # 20:00 EST still a window, but no touch yet
        hi = p["target"] / (1 - 0.003) + 100
        put_quote(w, "BTC-USD", hi, hi + 10, T(2026, 3, 4, 3, 0))     # 22:00 EST, outside: target touched
        w._manage(T(2026, 3, 4, 3, 0), "zac")
        self.assertEqual(p["touched"], "target")
        put_quote(w, "BTC-USD", 61000.0, 61010.0, T(2026, 3, 4, 23, 0))
        w._manage(T(2026, 3, 4, 23, 0), "zac")
        ex = [t for t in self.read_trades(w) if t["event"] == "EXIT" and t["ledger"] == "zac"][0]
        self.assertEqual(ex["exit_rule"], "TARGET_WINDOW")
        self.assertAlmostEqual(float(ex["price_raw"]), 61000.0)

    def test_P_zac_ticket_expires(self):
        w = self.watcher()
        t = T(2026, 3, 3, 19, 0)
        w._rollover(t)
        w.st["ledgers"]["zac"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(t))
        late = t + dt.timedelta(hours=21)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, late)
        w._fill_pending(late, "zac")
        self.assertEqual(len(w.st["ledgers"]["zac"]["pending"]), 0)
        self.assertTrue(any("EXPIRED" in d["reason"] for d in self.read_dec(w)))

    def test_zac_ledger_trigger_uses_haircut_adjusted_bid(self):
        w = self.watcher()
        t18 = T(2026, 3, 3, 23, 0)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, t18)
        w._rollover(t18)
        w.st["ledgers"]["zac"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(t18))
        w._fill_pending(t18, "zac")
        p = next(iter(w.st["ledgers"]["zac"]["positions"].values()))
        bid = p["stop"] * 1.002          # raw bid above the stop but bid minus 30 bps is below it
        put_quote(w, "BTC-USD", bid, bid + 10, T(2026, 3, 3, 23, 15))
        w._manage(T(2026, 3, 3, 23, 15), "zac")
        self.assertEqual(len(w.st["ledgers"]["zac"]["positions"]), 0)

    def test_weekend_entry_gets_extra_haircut_and_needs_hot_score(self):
        cfg = cfg_new()
        w = self.watcher(cfg)
        sat = T(2026, 3, 7, 17, 0)                      # Saturday 12:00 EST
        put_quote(w, "BTC-USD", 60000.0, 60004.0, sat)
        w._rollover(sat)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", 60002, 600, score=92, created=iso(sat))
        w._fill_pending(sat, "main")
        p = next(iter(w.st["ledgers"]["main"]["positions"].values()))
        self.assertAlmostEqual(p["fill"], 60004 * (1 + 35 / 1e4))        # 15 plus 20 extra
        self.assertTrue(p["weekend"])

    def test_wide_spread_waits_and_never_fills(self):
        w = self.watcher()
        now = T(2026, 3, 3, 15, 0)
        put_quote(w, "BTC-USD", 60000.0, 60000.0 * 1.0030, now)         # 30 bps spread, limit 20
        w._rollover(now)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(now))
        w._fill_pending(now, "main")
        L = w.st["ledgers"]["main"]
        self.assertEqual((len(L["positions"]), len(L["pending"])), (0, 1))

    def test_max_four_open_and_one_per_pair(self):
        c = cfg_new()
        c["rules"]["max_open_positions"] = 2
        w = self.watcher(c)
        now = T(2026, 3, 3, 15, 0)
        w._rollover(now)
        w._queue(now, "main", mksig("BTC-USD", 60000, 600, sid="S000001"))
        w._queue(now, "main", mksig("BTC-USD", 60000, 600, sid="S000002"))      # same pair
        w._queue(now, "main", mksig("ETH-USD", 3000, 30, sid="S000003"))
        w._queue(now, "main", mksig("SOL-USD", 150, 3, sid="S000004"))           # over the limit of 2
        self.assertEqual(sorted(w.st["ledgers"]["main"]["pending"]), ["S000001", "S000003"])

    def test_sixty_dollar_ledger_position_under_15_dollars(self):
        w = self.watcher()
        now = T(2026, 3, 3, 23, 0)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, now)
        w._rollover(now)
        w.st["ledgers"]["zac_60"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(now))
        w._fill_pending(now, "zac_60")
        p = next(iter(w.st["ledgers"]["zac_60"]["positions"].values()))
        self.assertLessEqual(p["qty"] * p["fill"], 15.0 + 1e-6)

    def test_end_rule_closes_open_positions(self):
        c = cfg_new()
        c["end_rule"]["last_day"] = "2026-03-03"
        w = self.watcher(c)
        now = T(2026, 3, 3, 15, 0)
        self._fill_main(w, now)
        feed = demo.DemoFeed(demo.make_knots([p["id"] for p in c["pairs"]], 400), T(2026, 2, 15))
        feed.now = T(2026, 3, 4, 15, 0)
        w.scan(feed.now, feed)
        self.assertTrue(w.st["ended"])
        self.assertEqual(len(w.st["ledgers"]["main"]["positions"]), 0)
        self.assertEqual([t["exit_rule"] for t in self.read_trades(w) if t["event"] == "EXIT"], ["END_RULE"])
        self.assertEqual(w.scan(feed.now, feed), {"ended": True})


# ---------------------------------------------------------------- Q counting, J breaker, G/H/L in scans
class TestScans(Base):
    def flat_feed(self, start, hours=400):
        pairs = ["BTC-USD", "ETH-USD", "SOL-USD"]
        t0 = start - dt.timedelta(hours=hours - 60)
        knots = {p: [demo.BASES[p] * (1 + 0.0003 * ((i * 7) % 5)) for i in range(hours + 1)] for p in pairs}
        return demo.DemoFeed(knots, t0)

    def test_Q_counting_rules(self):
        w = self.watcher()
        now = T(2026, 3, 4, 15, 20)                    # Wednesday
        cfg, bars = TestData._bars(self, now)
        seq = [("trend_pullback", 69.0), ("trend_pullback", 72.0), ("trend_pullback", 74.0), (None, 0), ("trend_pullback", 73.0), ("breakout", 80.0)]
        counted = []
        for setup, score in seq:
            if setup is None:
                res = (None, "no setup on the latest closed bar")
            else:
                res = ({"setup": setup, "score": score, "parts": {}, "entry": 100.0, "atr": 1.0, "bar_t": bars[-1]["t"]}, "setup found")
            with mock.patch.object(engine.scoring, "hard_filters", return_value=None), \
                    mock.patch.object(engine.scoring, "market_mood", return_value=0.5), \
                    mock.patch.object(engine.scoring, "evaluate", return_value=res):
                put_quote(w, "BTC-USD", 99.99, 100.01, now)
                w._rollover(now)
                n0 = len(w.out.buf_dec)
                w._evaluate(now, "BTC-USD", bars, bars)
                rec = w.out.buf_dec[n0]
                counted.append(rec.get("counted"))
        self.assertEqual(counted, [False, True, False, False, True, True])

    def test_gates_applied_in_evaluate(self):
        w = self.watcher()
        sat = T(2026, 3, 7, 17, 20)
        cfg, bars = TestData._bars(self, sat)
        for b in bars:
            b["c"], b["v"] = 100.0, 1e6
        res = ({"setup": "breakout", "score": 85.0, "parts": {}, "entry": 100.0, "atr": 1.5, "bar_t": bars[-1]["t"]}, "setup found")
        with mock.patch.object(engine.scoring, "hard_filters", return_value=None), mock.patch.object(engine.scoring, "market_mood", return_value=0.5), \
                mock.patch.object(engine.scoring, "evaluate", return_value=res):
            put_quote(w, "BTC-USD", 99.99, 100.01, sat)
            w._rollover(sat)
            w._evaluate(sat, "BTC-USD", bars, bars)           # Saturday at 85: weekend needs 90
            self.assertIn("weekend", w.out.buf_dec[-1]["reason"])
            mon = T(2026, 3, 2, 15, 20)
            put_quote(w, "BTC-USD", 99.99, 100.01, mon)
            w._evaluate(mon, "BTC-USD", bars, bars)           # Monday at 85: watch day needs 90
            self.assertIn("watch day", w.out.buf_dec[-1]["reason"])
            tue = T(2026, 3, 3, 15, 20)
            put_quote(w, "BTC-USD", 99.99, 100.01, tue)
            w._evaluate(tue, "BTC-USD", bars, bars)           # Tuesday, atr 1.5 on 100 = 3 percent stop, cost 0.2: signal
            self.assertEqual([d["action"] for d in w.out.buf_dec[-4:]], ["SIGNAL", "SIGNAL_QUEUED", "SIGNAL_QUEUED", "SIGNAL_QUEUED"])
            self.assertEqual(sum(len(L["pending"]) for L in w.st["ledgers"].values()), 3)

    def test_cost_to_risk_filter_skips_tight_stops(self):
        w = self.watcher()
        tue = T(2026, 3, 3, 15, 20)
        cfg, bars = TestData._bars(self, tue)
        for b in bars:
            b["c"], b["v"] = 100.0, 1e6
        res = ({"setup": "breakout", "score": 85.0, "parts": {}, "entry": 100.0, "atr": 0.2, "bar_t": bars[-1]["t"]}, "setup found")
        with mock.patch.object(engine.scoring, "hard_filters", return_value=None), mock.patch.object(engine.scoring, "market_mood", return_value=0.5), \
                mock.patch.object(engine.scoring, "evaluate", return_value=res):
            put_quote(w, "BTC-USD", 99.99, 100.01, tue)
            w._rollover(tue)
            w._evaluate(tue, "BTC-USD", bars, bars)           # stop 0.4 percent: 0.6 / 0.4 = 1.5 over 0.5
        self.assertEqual(w.out.buf_dec[-1]["action"], "SKIP")
        self.assertIn("cost to risk", w.out.buf_dec[-1]["reason"])
        self.assertIn("cost_r_f95", w.out.buf_dec[-1])

    def test_J_outage_breaker_opens_and_closes_and_marks_stale(self):
        start = T(2026, 3, 3, 15, 0)
        feed = self.flat_feed(start)
        w = self.watcher()
        feed.now = start
        w.scan(start, feed)
        put = w.st["marks"]["BTC-USD"]["bid"]
        w._rollover(start)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", put, put * 0.01, created=iso(start))
        w._fill_pending(start, "main")
        self.assertEqual(len(w.st["ledgers"]["main"]["positions"]), 1)
        feed.down = [(start + dt.timedelta(minutes=15), start + dt.timedelta(minutes=15 * 5))]
        step = dt.timedelta(minutes=15)
        for i in range(1, 8):
            now = start + step * i
            feed.now = now
            w.scan(now, feed)
        dec = scorecard.read_decisions(w.out.decisions)
        acts = [d["action"] for d in dec]
        self.assertEqual(acts.count("BREAKER_OPEN"), 1)
        self.assertEqual(acts.count("BREAKER_CLOSED"), 1)
        self.assertGreaterEqual(acts.count("STALE_MARK"), 4)
        opn = next(i for i, a in enumerate(acts) if a == "BREAKER_OPEN")
        cls = next(i for i, a in enumerate(acts) if a == "BREAKER_CLOSED")
        self.assertLess(opn, cls)
        self.assertEqual(len(w.st["ledgers"]["main"]["positions"]), 1)     # not force closed
        # during the open breaker nothing new is queued
        w.st["breaker"]["open"] = True
        self.assertEqual(w._blocked(start, "main"), "circuit breaker open (source down)")

    def test_G_L_frozen_quote_and_clock_skew_block_entries(self):
        start = T(2026, 3, 3, 15, 0)
        feed = self.flat_feed(start)
        feed.frozen = [("ETH-USD", start + dt.timedelta(minutes=15), start + dt.timedelta(hours=2))]
        feed.skew_bad = [(start + dt.timedelta(hours=1), start + dt.timedelta(hours=1, minutes=30))]
        w = self.watcher()
        for i in range(0, 8):
            now = start + dt.timedelta(minutes=15) * i
            feed.now = now
            w.scan(now, feed)
        dec = scorecard.read_decisions(w.out.decisions)
        scans = [d for d in dec if d["action"] == "SCAN"]
        eth = [s["quotes"]["ETH-USD"] for s in scans]
        self.assertTrue(eth[0]["ok"])
        self.assertTrue(any((not q["ok"]) and ("frozen" in (q["why"] or "") or "old" in (q["why"] or "")) for q in eth))
        skewed = [s for s in scans if s["ts_utc"] in (iso(start + dt.timedelta(hours=1)), iso(start + dt.timedelta(hours=1, minutes=15)))]
        self.assertTrue(skewed)
        for s in skewed:
            for q in s["quotes"].values():
                self.assertFalse(q["ok"])
                self.assertIn("skew", q["why"])
        self.assertEqual([t for t in scorecard.read_trades(w.out.trades) if t["event"] == "ENTRY"], [])

    def test_H_cross_source_disagreement_is_unknown(self):
        start = T(2026, 3, 3, 15, 0)
        feed = self.flat_feed(start)
        feed.cross_off = [("SOL-USD", start, start + dt.timedelta(hours=1), 1.02)]
        w = self.watcher()
        feed.now = start
        w.scan(start, feed)
        s = [d for d in scorecard.read_decisions(w.out.decisions) if d["action"] == "SCAN"][0]
        self.assertFalse(s["quotes"]["SOL-USD"]["ok"])
        self.assertIn("disagree", s["quotes"]["SOL-USD"]["why"])
        self.assertTrue(s["quotes"]["BTC-USD"]["ok"])

    def test_H_missing_bar_is_unknown_not_evaluated(self):
        start = T(2026, 3, 3, 15, 0)
        feed = self.flat_feed(start)
        hours_after_t0 = int((start - feed.t0).total_seconds() / 3600) - 30
        feed.missing_bar = [("BTC-USD", hours_after_t0)]
        w = self.watcher()
        feed.now = start
        w.scan(start, feed)
        dec = scorecard.read_decisions(w.out.decisions)
        btc = [d for d in dec if d["pair"] == "BTC-USD" and d["action"] in ("UNKNOWN", "NO_SETUP", "SKIP", "SIGNAL")]
        self.assertEqual([d["action"] for d in btc], ["UNKNOWN"])
        self.assertIn("missing", btc[0]["reason"])

    def test_every_line_carries_hashes(self):
        start = T(2026, 3, 3, 15, 0)
        feed = self.flat_feed(start)
        w = self.watcher()
        feed.now = start
        w.scan(start, feed)
        for d in scorecard.read_decisions(w.out.decisions):
            self.assertEqual(d["config_hash"], config_hash(w.cfg))
            self.assertEqual(d["code_sha256"], code_sha256(ROOT))
            self.assertEqual(d["mode"], "test")

    def test_S_config_change_changes_hash(self):
        a, b = cfg_new(), cfg_new()
        self.assertEqual(config_hash(a), config_hash(b))
        b["rules"]["hot_score"] = 91
        self.assertNotEqual(config_hash(a), config_hash(b))
        w = self.watcher(a, "x")
        w.st["config_hash"] = "oldhash"
        w2 = engine.Watcher(b, w.out.dir, "test", root=ROOT, commit="t")
        self.assertTrue(os.path.exists(w2.out.history))


# ---------------------------------------------------------------- crash safety and replay: N
class TestReplay(Base):
    def _run(self, sub, steps, resume_at=None, feed_seed=3, crash_at=None):
        cfg = cfg_new()
        pairs = [p["id"] for p in cfg["pairs"]]
        start = T(2026, 3, 3, 15, 0)
        pre = 220
        t0 = start - dt.timedelta(hours=pre)
        feed = demo.DemoFeed(demo.make_knots(pairs, pre + steps // 4 + 10, seed=feed_seed), t0)
        d = os.path.join(self.tmp, sub)
        w = engine.Watcher(cfg, d, "demo", root=ROOT, commit="t")
        for i in range(steps):
            if resume_at is not None and i == resume_at:
                w = engine.Watcher(cfg, d, "demo", root=ROOT, commit="t")
            now = start + dt.timedelta(minutes=15) * i
            feed.now = now
            if crash_at is not None and i == crash_at:
                real = w.out._flush

                def boom(decs, trs, real=real):
                    raise RuntimeError("simulated crash after the journal was written")
                w.out._flush = boom
                with self.assertRaises(RuntimeError):
                    w.scan(now, feed)
                w = engine.Watcher(cfg, d, "demo", root=ROOT, commit="t")      # restart: journal replay. The journal held the whole scan, so it is NOT redone
                self.assertGreater(w.recovered, 0)
                continue
            w.scan(now, feed)
        return d

    def _text(self, d):
        return open(os.path.join(d, "decisions.jsonl"), "rb").read(), open(os.path.join(d, "paper-trades.csv"), "rb").read() if os.path.exists(os.path.join(d, "paper-trades.csv")) else b""

    def test_N_deterministic_replay(self):
        a, b = self._run("r1", 60), self._run("r2", 60)
        self.assertEqual(self._text(a), self._text(b))

    def test_crash_resume_matches_uninterrupted(self):
        a = self._run("c1", 80)
        b = self._run("c2", 80, resume_at=37)
        self.assertEqual(self._text(a), self._text(b))

    def test_journal_replay_adds_no_duplicates_and_no_gaps(self):
        a = self._run("j1", 50)
        b = self._run("j2", 50, crash_at=20)
        ids = [json.loads(l)["decision_id"] for l in open(os.path.join(b, "decisions.jsonl"), encoding="utf-8")]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(ids, ["D%06d" % (i + 1) for i in range(len(ids))])
        self.assertEqual(self._text(a), self._text(b))

    def test_state_file_damage_refuses_to_start(self):
        d = os.path.join(self.tmp, "bad")
        os.makedirs(d)
        open(os.path.join(d, "state.json"), "w").write("{broken")
        with self.assertRaises(Exception):
            engine.Watcher(cfg_new(), d, "test", root=ROOT)
        open(os.path.join(d, "state.json"), "w").write('{"x": 1}')
        with self.assertRaises(Exception):
            engine.Watcher(cfg_new(), d, "test", root=ROOT)


# ---------------------------------------------------------------- M demo with synthetic candles
class TestDemo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="wktc_demo_")
        cls.w, cls.totals = demo.run_demo(cfg_new(), cls.tmp, root=ROOT, days=7)
        cls.dec = scorecard.read_decisions(os.path.join(cls.tmp, "decisions.jsonl"))
        cls.trades = scorecard.read_trades(os.path.join(cls.tmp, "paper-trades.csv"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, True)

    def test_M_unknown_lines_for_outage_frozen_quote(self):
        acts = [d["action"] for d in self.dec]
        self.assertIn("BREAKER_OPEN", acts)
        self.assertIn("BREAKER_CLOSED", acts)
        eth = [d["quotes"]["ETH-USD"] for d in self.dec if d["action"] == "SCAN"]
        self.assertTrue(any((not q["ok"]) and ("frozen" in (q["why"] or "") or "old" in (q["why"] or "")) for q in eth))
        self.assertIn("SIGNAL", acts)

    def test_M_every_entry_has_stop_and_respects_caps(self):
        entries = [t for t in self.trades if t["event"] == "ENTRY"]
        self.assertTrue(entries)
        cfg = cfg_new()
        eq = {L["name"]: L["equity"] for L in cfg["ledgers"]}
        for t in entries:
            notional = float(t["qty"]) * float(t["price_filled"])
            self.assertLess(float(t["stop"]), float(t["price_filled"]))
            self.assertLess(float(t["price_filled"]), float(t["target"]))
            self.assertLessEqual(notional, eq[t["ledger"]] * 0.25 * 1.15, t["trade_id"])
            if t["weekend"] == "True":
                self.assertGreaterEqual(float(t["score"]), 90.0)

    def test_M_only_zac_entries_inside_windows(self):
        for t in self.trades:
            if t["event"] == "ENTRY" and t["ledger"].startswith("zac"):
                h = data.parse_time(t["ts_utc"]).astimezone(engine.ET).hour
                self.assertTrue(12 <= h < 13 or 18 <= h < 21, t["ts_utc"])

    def test_M_exits_are_logged_with_a_rule_and_ladder(self):
        exits = [t for t in self.trades if t["event"] == "EXIT"]
        self.assertTrue(exits)
        for t in exits:
            self.assertTrue(t["exit_rule"])
            self.assertIn("F95", json.loads(t["nets"]))

    def test_scorecard_totals_equal_sum_of_trade_rows(self):
        cfg = cfg_new()
        out = scorecard.build_scorecard(self.tmp, cfg)
        for name, n in out["trades_closed"].items():
            self.assertEqual(n, sum(1 for t in self.trades if t["event"] == "EXIT" and t["ledger"] == name))
        ex = [t for t in self.trades if t["event"] == "EXIT" and t["ledger"] == "main"]
        rows = scorecard.level_table(ex, cfg["scorecard"]["haircut_views_bps"])
        by = {r[0]: r for r in rows}
        self.assertAlmostEqual(by["30"][2], round(sum(json.loads(t["nets"])["30"] for t in ex), 4), places=3)
        text = open(os.path.join(self.tmp, "scorecard.md"), encoding="utf-8").read()
        self.assertIn("No edge after costs is an acceptable result", text)
        self.assertLess(text.index("Ledger zac_60"), text.index("Ledger main"))
        self.assertLess(text.index("Buy and hold BTC"), text.index("Counting"))
        self.assertIn("NOT TRADEABLE BY ZAC", text)
        self.assertIn("0 of 13", text)
        self.assertLess(text.index("| F95"), text.index("| 30 "))

    def test_kill_switch_appears_when_triggered_in_a_crash_demo(self):
        # a 60 percent flash crash on a held BTC position cannot be exited above the stop: equity drops and the kill switch trips
        cfg = cfg_new()
        w = engine.Watcher(cfg, os.path.join(self.tmp, "kill"), "test", root=ROOT, commit="t")
        now = T(2026, 3, 3, 15, 0)
        put_quote(w, "BTC-USD", 60000.0, 60010.0, now)
        w._rollover(now)
        w.st["ledgers"]["main"]["pending"]["S000001"] = mksig("BTC-USD", 60005, 600, created=iso(now))
        w._fill_pending(now, "main")
        later = now + dt.timedelta(minutes=15)
        put_quote(w, "BTC-USD", 30000.0, 30010.0, later)
        w._manage(later, "main")                       # exits at the crash bid
        self.assertEqual(len(w.st["ledgers"]["main"]["positions"]), 0)
        self.assertEqual(w._blocked(later, "main"), "daily kill switch")


# ---------------------------------------------------------------- R parity with the stock watcher
class TestParity(unittest.TestCase):
    def test_R_whole_file_copies_match(self):
        for n in ("indicators.py", "scoring.py", "stats.py"):
            a = open(os.path.join(ROOT, "wkt_crypto", n), "rb").read()
            b = open(os.path.join(STOCK, n), "rb").read()
            self.assertEqual(hashlib.sha256(a).hexdigest(), hashlib.sha256(b).hexdigest(), n + " differs from the stock original")

    def test_R_copied_risk_functions_match(self):
        def funcs(path, names):
            src = open(path, encoding="utf-8").read()
            tree, out = ast.parse(src), {}
            for n in tree.body:
                if isinstance(n, ast.FunctionDef) and n.name in names:
                    out[n.name] = ast.get_source_segment(src, n)
            return out
        names = {"risk_pct_for", "loss_limit_hit", "kill_switch_tripped", "weekly_limit_hit", "gate_reason"}
        a, b = funcs(os.path.join(ROOT, "wkt_crypto", "risk.py"), names), funcs(os.path.join(STOCK, "risk.py"), names)
        self.assertEqual(set(a), names)
        self.assertEqual(a, b)

    def test_R_sync_file_lists_hashes(self):
        sync = open(os.path.join(ROOT, "SYNC.md"), encoding="utf-8").read()
        for n in ("indicators.py", "scoring.py", "stats.py"):
            h = hashlib.sha256(open(os.path.join(STOCK, n), "rb").read()).hexdigest()
            if h not in sync:
                print("NOTICE: stock %s changed since the copy (hash %s is not in SYNC.md)" % (n, h[:12]))
            self.assertIn(n, sync)


class TestHardening(Base):
    def test_F1_out_of_range_numbers_are_feed_errors(self):
        for bad in (1e12, 1e20, -1e20, 10 ** 30):
            with self.assertRaises(FeedError):
                data.parse_candles([[bad, 1, 3, 2, 2.5, 10]])

        class G:
            def get(self, *a, **k):
                return {"epoch": 1e20}
        with self.assertRaises(FeedError):
            data.LiveFeed(G(), {}, lambda: T(2026, 3, 3)).skew_seconds()

    def test_F2_second_instance_refused(self):
        a = guards.acquire_lock(self.tmp)
        with self.assertRaises(guards.GuardError):
            guards.acquire_lock(self.tmp)
        a.close()
        guards.acquire_lock(self.tmp).close()


class TestDemoFeedItself(unittest.TestCase):
    def test_demo_feed_makes_forming_bar_invisible(self):
        cfg = cfg_new()
        pairs = [p["id"] for p in cfg["pairs"]]
        t0 = T(2026, 3, 1)
        f = demo.DemoFeed(demo.make_knots(pairs, 300), t0)
        now = T(2026, 3, 5, 10, 30)
        rows = f.bars("BTC-USD", now, 130)
        self.assertEqual(rows[-1]["t"], T(2026, 3, 5, 9))
        f.now = now
        q = f.quote("BTC-USD")
        self.assertLess(q["bid"], q["ask"])


if __name__ == "__main__":
    unittest.main()
