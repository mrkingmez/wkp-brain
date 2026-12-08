"""python -I -B tests\\test_shadow.py    Offline, fictional data."""
import copy
import datetime as dt
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True

from rs import common, demo, detector, shadow, stock_sim  # noqa: E402
from rs.brakes import Brakes  # noqa: E402
from rs.common import ET, HOUR, UTC, iso  # noqa: E402
from rs.crypto_sim import CryptoSim  # noqa: E402
from rs.feed import Feed, FeedError  # noqa: E402
from rs.stock_sim import StockSim  # noqa: E402
from vendor.stock import config as vconfig  # noqa: E402

SCRATCH = r"D:\WKP\scratch\regime-shadow"
os.makedirs(SCRATCH, exist_ok=True)
CFG, SCFG, CCFG, CHASH = common.load_all()
CODE = common.code_sha256()
END = dt.datetime(2026, 6, 30, 22, 30, tzinfo=UTC)
FAKE = demo.FakeFeed(END)


def stock_data(end=END):
    h = FAKE.alpaca_bars(SCFG["symbols"], "1Hour", END - dt.timedelta(days=520), end)
    d = FAKE.alpaca_bars(SCFG["symbols"], "1Day", END - dt.timedelta(days=520), end)
    return {s: common.stock_bars(v) for s, v in h.items()}, {s: detector.stock_daily(common.stock_bars(v)) for s, v in d.items()}


def crypto_data(end=END):
    h = {p["id"]: common.crypto_bars(FAKE.coinbase_candles(p["id"], END - dt.timedelta(days=520), end)) for p in CCFG["pairs"]}
    return h, {p: detector.utc_daily(v) for p, v in h.items()}


START = END - dt.timedelta(days=150)


def key(t):
    return (t["ledger"], t["symbol"], t["entry_t"], t["exit_t"], t["reason"], round(t["qty"], 6), round(t["exit_raw"], 6))


class TestVendor(unittest.TestCase):
    def test_copies_match_recorded_hashes(self):
        n = 0
        with open(os.path.join(HERE, "vendor", "SOURCES-SHA256.txt"), encoding="utf-8") as f:
            for line in f:
                if line.startswith("#"):
                    continue
                src, copy_, _s, _arrow, dest = line.split()
                self.assertEqual(src, copy_)
                self.assertEqual(common.file_sha256(os.path.join(HERE, dest)), copy_, dest)
                n += 1
        self.assertEqual(n, 12)

    def test_stock_config_is_the_frozen_one(self):
        self.assertEqual(vconfig.config_hash(SCFG), "b559c847b5717f4a")


def checks(**counts):
    return {k: [i < counts.get(k, 0) for i in range(5)] for k in detector.NAMES}


class TestDetector(unittest.TestCase):
    def test_gate_tie_and_squeeze(self):
        c = detector.classify
        self.assertEqual(c(checks(TREND_UP=4, CHOP=2), 50, CFG)[0], "TREND_UP")
        self.assertEqual(c(checks(TREND_UP=3), 50, CFG)[0], "UNCLEAR")
        self.assertEqual(c(checks(TREND_UP=4, CHOP=4), 50, CFG)[0], "UNCLEAR")
        self.assertEqual(c(checks(SQUEEZE=4), 50, CFG)[0], "UNCLEAR")
        self.assertEqual(c(checks(SQUEEZE=4), 10, CFG)[0], "SQUEEZE")
        self.assertEqual(c(checks(SQUEEZE=5, CHOP=4), 50, CFG)[0], "UNCLEAR")

    def test_uses_only_days_before_and_missing_is_unclear(self):
        _h, d = stock_data()
        m = detector.Market("stocks", d, CFG)
        day = d["SPY"][-30]["d"]
        a = m.regime(day)
        cut = {s: [b for b in v if b["d"] < day] for s, v in d.items()}
        self.assertEqual(a, detector.Market("stocks", cut, CFG).regime(day))
        poisoned = copy.deepcopy(d)
        for v in poisoned.values():
            for b in v:
                if b["d"] >= day:
                    b["o"] = b["h"] = b["l"] = b["c"] = 99999.0
        self.assertEqual(a, detector.Market("stocks", poisoned, CFG).regime(day))
        short = {s: v[-100:] for s, v in d.items()}
        self.assertEqual(detector.Market("stocks", short, CFG).regime(END.date())["regime"], "UNCLEAR")

    def test_crypto_short_latest_day_is_unclear(self):
        h, _d = crypto_data()
        last = h["BTC-USD"][-1]["t"].date()
        d = detector.utc_daily([b for b in h["BTC-USD"] if not (b["t"].date() == last - dt.timedelta(days=1) and b["t"].hour > 5)])
        m = detector.Market("crypto", {"BTC-USD": d}, CFG)
        self.assertEqual(m.regime(last)["regime"], "UNCLEAR")
        self.assertIn("hours", m.regime(last)["why"])

    def test_vol_mult_only_reduces(self):
        _h, d = stock_data()
        m = detector.Market("stocks", d, CFG)
        for b in d["SPY"][-60:]:
            x = m.vmult("AAPL", b["d"])
            self.assertTrue(0.5 <= x <= 1.0)
        self.assertEqual(detector.vol_mult(None, END.date(), CFG), 0.5)


class TestBrakes(unittest.TestCase):
    def _t(self, i):
        return dt.datetime(2026, 3, 2, 15, tzinfo=UTC) + dt.timedelta(days=i)

    def test_drawdown_fires_once_and_stays(self):
        b = Brakes(CFG, 100000)
        b.new_day(self._t(0).date())
        b.mark(self._t(0), 110000)
        self.assertEqual(CFG["brakes"]["drawdown_halt_pct"], 10)     # design v3
        b.mark(self._t(0), 99001)
        self.assertIsNone(b.blocked(self._t(0)))
        b.mark(self._t(0), 99000)
        self.assertIn("drawdown", b.blocked(self._t(0)))
        b.new_day(self._t(30).date())
        b.mark(self._t(30), 200000)
        b.mark(self._t(31), 100000)
        self.assertEqual(len(b.halts), 1)
        self.assertIn("drawdown", b.blocked(self._t(31)))

    def test_person_clearing_resumes(self):
        b = Brakes(CFG, 100000, cleared_at=[self._t(5)])
        b.new_day(self._t(0).date())
        b.mark(self._t(0), 70000)
        self.assertTrue(b.blocked(self._t(1)))
        b.mark(self._t(6), 70000)
        self.assertIsNone(b.blocked(self._t(6)))

    def test_three_losing_days_pause_two(self):
        b = Brakes(dict(CFG, brakes=dict(CFG["brakes"], losing_days=3, pause_trading_days=2)), 100000)   # mechanism test only, config has it off
        seen = []
        for i in range(8):
            b.new_day(self._t(i).date())
            seen.append(b.blocked(self._t(i)) is not None)
            if i in (0, 2, 3):      # day 1 has no close: it does not reset the run
                b.realized(-10)
        self.assertEqual(seen, [False, False, False, False, True, True, False, False])

    def test_winning_day_resets(self):
        b = Brakes(dict(CFG, brakes=dict(CFG["brakes"], losing_days=3, pause_trading_days=2)), 100000)   # mechanism test only, config has it off
        for i, net in enumerate([-1, -1, 5, -1, -1]):
            b.new_day(self._t(i).date())
            b.realized(net)
        b.new_day(self._t(5).date())
        self.assertIsNone(b.blocked(self._t(5)))

    def test_stop_interval(self):
        b = Brakes(CFG, 100000, stop_intervals=[(self._t(1), self._t(3))])
        self.assertIsNone(b.blocked(self._t(0)))
        self.assertEqual(b.blocked(self._t(2)), "STOP file")
        self.assertIsNone(b.blocked(self._t(3)))


def mini_crypto(bars_after, variant="A", ledger="main", now_hour=17):
    """One open position (stop 90, target 125) and the given bars from `now`."""
    now = dt.datetime(2026, 3, 3, now_hour, tzinfo=UTC)
    bars = [{"t": now + i * HOUR, "o": o, "h": h, "l": l, "c": c, "v": 1.0} for i, (o, h, l, c) in enumerate(bars_after)]
    sim = CryptoSim(CFG, CCFG, detector.Market("crypto", {}, CFG), variant, {"BTC-USD": bars}, lambda t: False)
    sim.books[ledger]["positions"]["T1"] = {"market": "crypto", "ledger": ledger, "trade_id": "T1", "pair": "BTC-USD", "symbol": "BTC-USD", "setup": "breakout",
                                            "score": 80, "qty": 1.0, "entry_raw": 100.0, "entry_fill": 100.0, "fill": 100.0, "stop": 90.0, "target": 125.0,
                                            "risk_usd": 10.0, "entry_t": iso(now - HOUR), "entry_dt": now - HOUR, "regime": "x", "mult": 1.0,
                                            "touched": None, "fee_in": 0.0, "h": 0}
    sim.run(now, now + dt.timedelta(days=1), close_at_end=False)
    return sim


class TestStopsAndGaps(unittest.TestCase):
    def test_stop_first_when_bar_holds_both(self):
        t = mini_crypto([(100, 130, 85, 100)]).closed_rows[0]
        self.assertEqual((t["reason"], t["exit_raw"], t["gapped"]), ("stop", 90.0, False))

    def test_gap_through_fills_at_open(self):
        t = mini_crypto([(80, 82, 78, 81)]).closed_rows[0]
        self.assertEqual((t["reason"], t["exit_raw"], t["gapped"]), ("stop", 80, True))

    def test_zac_has_no_resting_stop(self):
        # 14:00Z is 09:00 ET: stop touched, price falls further, exit only at the 12:00 ET bar open (17:00Z)
        sim = mini_crypto([(95, 96, 85, 86), (86, 87, 80, 81), (81, 82, 70, 72), (72, 75, 71, 74)], ledger="zac", now_hour=14)
        t = sim.closed_rows[0]
        self.assertEqual((t["reason"], t["exit_raw"], t["exit_t"]), ("stop", 72, "2026-03-03T17:00:00Z"))

    def test_stock_stop_and_gap_through_frozen_engine(self):
        m = detector.Market("stocks", {}, CFG)
        base = dt.datetime(2026, 3, 3, 10, tzinfo=ET).astimezone(UTC)

        def go(second):
            bars = [{"t": base, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1000}, dict(second, t=base + HOUR, v=1000),
                    {"t": base + 2 * HOUR, "o": second["c"], "h": second["c"], "l": second["c"], "c": second["c"], "v": 1000}]
            sim = StockSim(CFG, SCFG, m, "A", {"AAPL": bars}, lambda t: False)
            sim.st["positions"]["AAPL"] = {"trade_id": "T0001", "shares": 10, "entry_raw": 100.0, "entry_fill": 100.0, "entry_fee": 0.0, "stop": 90.0,
                                           "target": 125.0, "atr": 5.0, "risk_usd": 100.0, "score": 80, "setup": "breakout", "entry_bar_t": iso(base), "decision_id": "D0"}
            sim.open_rows[("main", "T0001")] = {"ledger": "main", "trade_id": "T0001", "symbol": "AAPL", "stop": 90.0, "qty": 10, "entry_raw": 100.0}
            sim.run(base, base + dt.timedelta(days=1), close_at_end=False)
            return sim.closed_rows[0]

        both = go({"o": 100, "h": 130, "l": 85, "c": 100})
        self.assertEqual((both["reason"], both["exit_raw"], both["gapped"]), ("stop", 90.0, False))
        gap = go({"o": 80, "h": 82, "l": 78, "c": 81})
        self.assertEqual((gap["reason"], gap["exit_raw"], gap["gapped"]), ("stop", 80, True))


class TestSizingRouterKill(unittest.TestCase):
    def test_multiplier_bites_when_cap_binds(self):
        sim = StockSim(CFG, SCFG, detector.Market("stocks", {}, CFG), "C", {}, lambda t: True)
        proxy = stock_sim._RiskProxy()
        sim.cur_mult = 1.0
        full, det = proxy.size_shares(100000, 100000, 100.0, 0.1, 95, SCFG)
        self.assertEqual((full, det["binding"]), (250, "position cap"))
        sim.cur_mult = 0.5
        self.assertEqual(proxy.size_shares(100000, 100000, 100.0, 0.1, 95, SCFG)[0], 125)
        sim.cur_mult = 5.0
        self.assertEqual(proxy.size_shares(100000, 100000, 100.0, 0.1, 95, SCFG)[0], 250)

    def test_router_only_allows_listed_setups(self):
        h, d = stock_data()
        m = detector.Market("stocks", d, CFG)
        allow = lambda t: t >= START
        for v in ("B", "C"):
            sim = StockSim(CFG, SCFG, m, v, h, allow, data_id="t")
            sim.run(START, END)
            self.assertTrue(sim.closed_rows)
            for t in sim.closed_rows:
                self.assertTrue(detector.allowed(t["regime"], t["setup"], CFG), (v, t["regime"], t["setup"]))

    def test_daily_kill_switch_blocks_signals_and_cancels_pending(self):
        h, d = stock_data()
        sim = StockSim(CFG, SCFG, detector.Market("stocks", d, CFG), "A", h, lambda t: True, data_id="t")
        t = h["SPY"][-3]["t"]
        for _n, bk in sim.books():
            bk["last_equity"] = 200000.0        # day start far above today's equity
            bk["pending"]["AAPL"] = {"decision_id": "D1", "signal_bar_t": iso(h["SPY"][-4]["t"]), "entry_ref": 1.0, "atr": 1.0, "score": 80, "setup": "breakout"}
        sim.step(t)
        self.assertTrue(sim.st["day"]["killed"])
        self.assertFalse(sim.st["pending"])
        self.assertFalse(sim.st["positions"])

    def test_stop_file_blocks_all_new_trades_in_c(self):
        h, d = stock_data()
        sim = StockSim(CFG, SCFG, detector.Market("stocks", d, CFG), "C", h, lambda t: t >= START, stop_intervals=[(START, None)], data_id="t")
        sim.run(START, END)
        self.assertEqual(sim.closed_rows, [])
        ch, cd = crypto_data()
        c = CryptoSim(CFG, CCFG, detector.Market("crypto", cd, CFG), "C", ch, lambda t: t >= START, stop_intervals=[(START, None)], data_id="t")
        c.run(START, END)
        self.assertEqual(c.closed_rows, [])


class TestSecondFillPass(unittest.TestCase):
    """Tester finding 1: a loss taken in the first pass must stop the fill in the second."""

    def _try(self, variant, day_start, week_start, peak=None):
        h, d = stock_data()
        sim = StockSim(CFG, SCFG, detector.Market("stocks", d, CFG), variant, h, lambda t: True, data_id="t")
        t = next(b["t"] for b in reversed(h["AAPL"]) if b["t"].astimezone(ET).hour == 11)
        now = t + dt.timedelta(minutes=2)
        bars = {"AAPL": sim._window("AAPL", t, now)}
        for name, bk in sim.books():
            bk["day"] = {"date": now.astimezone(ET).date().isoformat(), "start_equity": day_start, "killed": False}
            bk["week"] = {"start": "x", "start_equity": week_start, "blocked": False}
            if peak:
                sim.brakes[name].peak = peak
        sim.st["pending"]["AAPL"] = {"decision_id": "D1", "signal_bar_t": iso(t - HOUR), "entry_ref": bars["AAPL"][-1]["o"], "atr": 1.0,
                                     "score": 80, "setup": "breakout", "rmult": 1.0}
        sim._fill_pass(now, bars, True)
        self.assertFalse(sim.st["pending"])
        return sim

    def test_fills_when_nothing_is_tripped(self):
        for v in ("A", "C"):
            self.assertIn("AAPL", self._try(v, 100000.0, 100000.0).st["positions"])

    def test_day_kill_week_limit_and_drawdown_block_it(self):
        for v in ("A", "C"):
            sim = self._try(v, 105300.0, 100000.0)
            self.assertEqual((sim.st["positions"], sim.st["day"]["killed"]), ({}, True))
            sim = self._try(v, 100000.0, 106400.0)
            self.assertEqual((sim.st["positions"], sim.st["week"]["blocked"]), ({}, True))
            self.assertIn(("main"), [lg for lg, _d in sim.kill_days()])
        sim = self._try("C", 100000.0, 100000.0, peak=111200.0)
        self.assertEqual(sim.st["positions"], {})
        self.assertTrue(sim.brakes["main"].halted)


class TestExitsBeforeFills(unittest.TestCase):
    """Pass 2 finding 1: a stop in a completed bar must be booked, and the kill checked, before a waiting signal fills."""

    def test_stop_in_the_nine_oclock_bar_blocks_the_ten_oclock_fill(self):
        nine = dt.datetime(2026, 3, 4, 9, tzinfo=ET).astimezone(UTC)

        def bars(rows):
            return [{"t": nine + i * HOUR, "o": o, "h": h, "l": l, "c": c, "v": 1000} for i, (o, h, l, c) in rows]

        aapl = bars([(-18, (100, 100, 100, 100)), (0, (100, 101, 80, 100)), (1, (100, 100, 100, 100))])
        msft = bars([(-18, (50, 50, 50, 50)), (0, (50, 50, 50, 50)), (1, (50, 50, 50, 50))])
        for variant in ("A", "C"):
            sim = StockSim(CFG, SCFG, detector.Market("stocks", {}, CFG), variant, {"AAPL": aapl, "MSFT": msft}, lambda t: True, data_id="x9")
            sim.today_regime = "TREND_UP"
            sim.market.regime = lambda d: {"regime": "TREND_UP"}
            sim.market.size_mult = lambda s, d: 1.0
            for name, bk in sim.books():
                bk["day"] = {"date": "2026-03-04", "start_equity": 100000.0, "killed": False}
                bk["week"] = {"start": "2026-03-02", "start_equity": 100000.0, "blocked": False}
                bk["cash"], bk["last_equity"] = 71500.0, 96500.0
                bk["positions"]["AAPL"] = {"trade_id": "T0001", "shares": 250, "entry_raw": 100.0, "entry_fill": 100.0, "entry_fee": 0.0,
                                           "stop": 90.0, "target": 125.0, "atr": 5.0, "risk_usd": 2500.0, "score": 80, "setup": "breakout",
                                           "entry_bar_t": iso(nine - 18 * HOUR), "decision_id": "D0"}
                sim.open_rows[(name, "T0001")] = {"ledger": name, "trade_id": "T0001", "symbol": "AAPL", "stop": 90.0, "qty": 250, "entry_raw": 100.0}
                bk["pending"]["MSFT"] = {"decision_id": "D1", "signal_bar_t": iso(nine - 18 * HOUR), "entry_ref": 50.0, "atr": 1.0, "score": 80,
                                         "setup": "breakout", "rmult": 1.0}
            sim.step(nine + HOUR)
            for name, bk in sim.books():
                self.assertEqual((sorted(bk["positions"]), sorted(bk["pending"]), bk["day"]["killed"]), ([], [], True), (variant, name))


class TestFetchGuards(unittest.TestCase):
    def test_holes_and_lag_are_refused(self):
        row = lambda t: [int(t.timestamp()), 1, 2, 1.5, 1.5, 1]
        hours = [row(END - dt.timedelta(hours=i)) for i in range(40, 0, -1)]
        shadow.check_crypto_hours("X", hours, [], END, 6)
        with self.assertRaises(shadow.ShadowError):
            shadow.check_crypto_hours("X", hours[:-10], [], END, 6)
        with self.assertRaises(shadow.ShadowError):
            shadow.check_crypto_hours("X", hours[:10] + hours[20:], [], END, 6)
        day = lambda n: {"t": iso(dt.datetime(2026, 3, n, 15, tzinfo=UTC))}
        with self.assertRaises(shadow.ShadowError):
            shadow.check_stock_days("1Day", {"A": [day(2), day(3), day(4)], "B": [day(2), day(4)]}, {})
        shadow.check_stock_days("1Day", {"A": [day(2), day(3)], "B": [day(2), day(3)]}, {})

    def test_other_markets_rows_are_carried_over(self):
        d = tempfile.mkdtemp(prefix="rs-pub-", dir=SCRATCH)
        self.addCleanup(shutil.rmtree, d, True)
        s, c = {"market": "stocks", "ledger": "zac", "trade_id": "1"}, {"market": "crypto", "ledger": "zac", "trade_id": "2"}
        shadow.publish(d, {"stocks", "crypto"}, [s, c], [s, c], [s, c])
        shadow.publish(d, {"stocks"}, [dict(s, trade_id="3")], [dict(s, trade_id="3")], [s])
        for n in ("trades.csv", "decisions.jsonl", "regimes.jsonl"):
            with open(os.path.join(d, n), encoding="utf-8") as f:
                txt = f.read()
            self.assertIn("crypto", txt, n)
        self.assertEqual(len(open(os.path.join(d, "trades.csv"), encoding="utf-8").read().splitlines()), 3)


class TestGates(unittest.TestCase):
    def test_heldout_needs_code_config_and_design_in_the_last_registration(self):
        import replay
        want = {"code": "c1", "config": "g1", "design": "d1"}
        self.assertEqual(replay.registration_missing("nothing", want), ["code", "config", "design"])
        self.assertEqual(replay.registration_missing("## Registration x\nc1 g1 d1", want), [])
        self.assertEqual(replay.registration_missing("## Registration x\nc1 g1 d1\n## Registration y\nc1 g2 d1", want), ["config"])

    def test_bad_rows_are_refused(self):
        for bad in ((1, 2, 0.5, None, 1), (1, 2, 0.5, 0, 1), (1, 2, 0.5, float("nan"), 1), (1, 1, 2, 1, 1)):
            with self.assertRaises(shadow.ShadowError):
                shadow.check_values("X", *bad)

    def test_stop_txt_counts_and_old_file_time_cannot_rewrite_history(self):
        d = tempfile.mkdtemp(prefix="rs-stop-", dir=SCRATCH)
        self.addCleanup(shutil.rmtree, d, True)
        p = os.path.join(d, "stop.txt")
        open(p, "w").close()
        os.utime(p, (0, 0))
        last = END - dt.timedelta(days=1)
        iv = shadow.stop_intervals(d, {"last_run_utc": iso(last)}, START, END, "STOP")
        self.assertEqual(iv, [(last, None)])


class TestNoLookahead(unittest.TestCase):
    def _compare(self, market, variant):
        data = stock_data if market == "stocks" else crypto_data
        cls, base = (StockSim, SCFG) if market == "stocks" else (CryptoSim, CCFG)
        cut = END - dt.timedelta(days=45)
        full_h, full_d = data()
        part_h = {s: [b for b in v if b["t"] < cut] for s, v in full_h.items()}
        part_d = detector and {s: [b for b in v if b["d"] < cut.date()] for s, v in full_d.items()}
        out = []
        for name, h, d in (("full", full_h, full_d), ("cut", part_h, part_d)):
            sim = cls(CFG, base, detector.Market(market, d, CFG), variant, h, lambda t: t >= START, data_id=name + market + variant)
            sim.run(START, cut, close_at_end=False)
            out.append(sorted(key(t) for t in sim.closed_rows))
        self.assertTrue(out[0])
        self.assertEqual(out[0], out[1])
        later = cls(CFG, base, detector.Market(market, full_d, CFG), variant, full_h, lambda t: t >= START, data_id="later" + market + variant)
        later.run(START, END, close_at_end=False)
        self.assertTrue(set(out[0]) <= {key(t) for t in later.closed_rows})

    def test_stocks_a_and_c(self):
        self._compare("stocks", "A")
        self._compare("stocks", "C")

    def test_crypto_a_and_c(self):
        self._compare("crypto", "A")
        self._compare("crypto", "C")

    def test_stock_engine_never_sees_the_forming_bar(self):
        h, d = stock_data()
        sim = StockSim(CFG, SCFG, detector.Market("stocks", d, CFG), "A", h, lambda t: True)
        t = h["SPY"][-3]["t"]
        w = sim._window("SPY", t, t + dt.timedelta(minutes=1))
        self.assertEqual(w[-1]["t"], t)
        self.assertEqual({w[-1][k] for k in ("o", "h", "l", "c")}, {h["SPY"][-3]["o"]})
        self.assertTrue(all(b["t"] + HOUR <= t for b in w[:-1]))


class TestShadow(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="rs-test-", dir=SCRATCH)
        self.addCleanup(shutil.rmtree, self.dir, True)

    def _run(self, now, feed=None):
        return shadow.run(self.dir, feed or demo.FakeFeed(END), now, CFG, SCFG, CCFG, CHASH, CODE)

    def _read(self, n):
        with open(os.path.join(self.dir, n), encoding="utf-8") as f:
            return f.read()

    def test_idempotent_catchup_and_banner(self):
        shadow.start_period(self.dir, END - dt.timedelta(days=60), CHASH, CODE)
        first = END - dt.timedelta(days=20)
        self.assertEqual(self._run(first), {"stocks": "ok", "crypto": "ok"})
        a = self._read("trades.csv")
        self._run(first)
        self.assertEqual(a, self._read("trades.csv"))
        self._run(END)
        b = self._read("trades.csv")
        closed = lambda s: {x for x in s.splitlines()[1:] if ",closed," in x}
        self.assertTrue(closed(a))
        self.assertTrue(closed(a) <= closed(b))
        lines = b.splitlines()[1:]
        self.assertEqual(len(lines), len(set(lines)))
        self.assertTrue(all(x.endswith(CHASH) for x in lines))
        self.assertTrue(all(CHASH in x for x in self._read("decisions.jsonl").splitlines()))
        self.assertEqual(self._read("scorecard.md").splitlines()[0], shadow.BANNER)
        start = iso(END - dt.timedelta(days=60))
        self.assertTrue(all(x.split(",")[9] >= start for x in lines))

    def test_start_not_overwritten_and_hash_change_refused(self):
        shadow.start_period(self.dir, END, CHASH, CODE)
        with self.assertRaises(shadow.ShadowError):
            shadow.start_period(self.dir, END, CHASH, CODE)
        with self.assertRaises(shadow.ShadowError):
            shadow.run(self.dir, demo.FakeFeed(END), END, CFG, SCFG, CCFG, "other", CODE)
        with self.assertRaises(shadow.ShadowError):
            shadow.run(self.dir, demo.FakeFeed(END), END, CFG, SCFG, CCFG, CHASH, "other")

    def test_lock_and_frozen_folders_refused(self):
        h = shadow.acquire_lock(self.dir)
        try:
            with self.assertRaises(shadow.ShadowError):
                shadow.acquire_lock(self.dir)
        finally:
            h.close()
        for bad in (r"D:\WKP\Investing\watch-week", r"D:\WKP\Investing\watch-week\crypto", r"D:\WKP\software\wkt-alpaca-watcher\x"):
            with self.assertRaises(shadow.ShadowError):
                shadow.check_outdir(bad)

    def test_first_seen_wins_and_split_stops(self):
        k, c = (lambda r: r[0]), (lambda r: r[4])
        old = [[1, 0, 0, 0, 100.0, 0], [2, 0, 0, 0, 101.0, 0]]
        out = shadow.merge_rows(old, [[1, 0, 0, 0, 555.0, 0], [2, 0, 0, 0, 102.0, 0], [3, 0, 0, 0, 103.0, 0]], k, c)
        self.assertEqual([r[4] for r in out], [100.0, 101.0, 103.0])
        with self.assertRaises(shadow.ShadowError):
            shadow.merge_rows(old, [[2, 0, 0, 0, 50.0, 0]], k, c)

    def test_stop_file_and_marker_clear(self):
        state = {}
        start = END - dt.timedelta(days=5)
        open(os.path.join(self.dir, "STOP"), "w").close()
        iv = shadow.stop_intervals(self.dir, state, start, END, "STOP")
        self.assertIsNone(iv[0][1])
        os.remove(os.path.join(self.dir, "STOP"))
        iv = shadow.stop_intervals(self.dir, state, start, END, "STOP")
        self.assertEqual(iv[0][1], END)

        class S:
            brakes = {"zac": type("B", (), {"halts": ["2026-01-02"]})()}
        shadow.cleared_halts(self.dir, state, END)
        shadow.record_halts(self.dir, state, "stocks", S())
        p = shadow.marker_path(self.dir, "stocks-zac")
        self.assertTrue(os.path.exists(p))
        self.assertEqual(shadow.cleared_halts(self.dir, state, END), {})
        os.remove(p)
        self.assertEqual(shadow.cleared_halts(self.dir, state, END)["stocks-zac"], [END])
        shadow.record_halts(self.dir, state, "stocks", S())
        self.assertFalse(os.path.exists(p), "a cleared halt is not written again")

    def test_failed_market_keeps_cache_and_hides_secrets(self):
        os.environ["APCA_API_KEY_ID"], os.environ["APCA_API_SECRET_KEY"] = "SENTINELKEY123", "SENTINELSECRET456"
        self.addCleanup(os.environ.pop, "APCA_API_KEY_ID", None)
        self.addCleanup(os.environ.pop, "APCA_API_SECRET_KEY", None)

        def boom(url, headers):
            raise RuntimeError("leak %s %s" % (url, headers))

        shadow.start_period(self.dir, END - dt.timedelta(days=5), CHASH, CODE)
        status = self._run(END, Feed(transport=boom, sleep=lambda s: None))
        self.assertTrue(all(v != "ok" for v in status.values()))
        for root, _d, files in os.walk(self.dir):
            for n in files:
                if n != "shadow.lock":
                    with open(os.path.join(root, n), "rb") as f:
                        self.assertNotIn(b"SENTINEL", f.read(), n)
        self.assertNotIn("SENTINEL", json.dumps(status))


class TestSecurity(unittest.TestCase):
    def test_allowlist(self):
        f = Feed(transport=lambda u, h: (200, b"[]"), sleep=lambda s: None)
        for host, path in (("paper-api.alpaca.markets", "/v2/orders"), ("data.alpaca.markets", "/v2/orders"), ("evil.example", "/v2/stocks/bars"),
                           ("api.exchange.coinbase.com", "/orders"), ("api.exchange.coinbase.com", "/products/DOGE-USD/candles")):
            with self.assertRaises(FeedError):
                f.get(host, path, {})

    def test_no_order_code_and_network_only_in_feed(self):
        rx = re.compile(r"/v2/orders|/orders|place_order|submit_order|paper-api|api\.robinhood|method=[\"'](POST|PUT|DELETE|PATCH)", re.I)
        for p in common.code_files():
            with open(p, encoding="utf-8") as fh:
                txt = fh.read()
            name = os.path.relpath(p, HERE)
            if name.startswith("vendor"):
                continue
            self.assertIsNone(rx.search(txt), name)
            if name != os.path.join("rs", "feed.py"):
                self.assertIsNone(re.search(r"^\s*(import|from)\s+(urllib|socket|http|requests|ssl|subprocess)", txt, re.M), name)

    def test_nothing_imports_the_frozen_folders(self):
        for p in common.code_files():
            with open(p, encoding="utf-8") as fh:
                txt = fh.read()
            self.assertIsNone(re.search(r"wkt-alpaca-watcher|wkt-crypto-watcher|^\s*(from|import)\s+wkt", txt, re.M) if "FROZEN_DIRS" not in txt else None, p)


if __name__ == "__main__":
    unittest.main(verbosity=1)
