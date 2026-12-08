"""Offline tests, fictional data."""
import json, os, tempfile, unittest
import ledger as L

C = json.load(open(os.path.join(L.HERE, "config.json")))
NOW = 1_800_000_000

def world(price=1.15, high=1.16, vol=5e6, bid=1.149, ask=1.151, coin="FAKE"):
    def get(url):
        if url == L.RH:
            return {"results": [{"asset_currency": {"code": x}, "tradability": "tradable", "symbol": x + "USD"}
                                for x in ["FAKE"] + [f"C{i}" for i in range(12)]]}
        if url.endswith("/stats"):
            return {coin + "-USD": {"stats_24hour": {"open": "0.95", "last": str(price), "high": str(high), "volume": str(vol)},
                                    "stats_30day": {"volume": str(vol * 5)}}}
        if url.endswith("/ticker"):
            return {"bid": str(bid), "ask": str(ask)}
        end = NOW - NOW % 3600
        return [[end - 3600 * i, 1.09, 1.13, 1.10, 1.12, 10] for i in range(1, 30)]
    return get

def go(st, now=NOW, **kw):
    L.run(st, world(**kw), now, C, pause=lambda s: None)
    return st

class T(unittest.TestCase):
    def test_enter_then_stop_and_costs(self):
        st = go(L.new_state())
        self.assertEqual(st["trades"][0]["status"], "OPEN")
        go(st, NOW + 900, price=0.9, bid=0.90, ask=0.901)
        t = st["trades"][0]
        self.assertEqual((t["status"], t["why_out"]), ("CLOSED", "stop"))
        self.assertLess(t["net_usd"], 0)
        self.assertEqual(st["flags"][0]["outcome"], "FAILED")

    def test_flat_round_trip_loses_costs(self):
        self.assertLess(L.net_result(1.003, 0.997, C)[1], -2)

    def test_trailing_exit_keeps_a_run(self):
        st = go(L.new_state())
        go(st, NOW + 900, price=3.0, high=3.0, bid=3.0, ask=3.001)
        go(st, NOW + 1800, price=2.3, high=3.0, bid=2.3, ask=2.301)
        t = st["trades"][0]
        self.assertTrue(t["why_out"].startswith("trailing"))
        self.assertGreater(t["net_pct"], 80)
        self.assertEqual(st["flags"][0]["outcome"], "RAN")

    def test_time_stop_and_gap_label(self):
        st = go(L.new_state())
        go(st, NOW + 4 * 86400)
        self.assertIn("time stop", st["trades"][0]["why_out"])
        self.assertIn("gap", st["trades"][0]["why_out"])

    def test_refusals_are_recorded(self):
        for kw, word in ((dict(vol=2e5), "thin"), (dict(price=1.6, high=1.6), "chase"),
                         (dict(bid=1.10, ask=1.15), "spread"), (dict(high=1.4), "fading"),
                         (dict(coin="NOPE"), "Robinhood")):
            st = go(L.new_state(), **kw)
            self.assertEqual(st["trades"], [], word)
            self.assertIn(word, st["flags"][0]["why_not"])

    def test_no_coin_list_no_entry(self):
        def get(url):
            if url == L.RH:
                raise OSError("down")
            return world()(url)
        st = L.new_state()
        L.run(st, get, NOW, C, pause=lambda s: None)
        self.assertEqual(st["trades"], [])

    def test_report_writes(self):
        st = go(L.new_state())
        with tempfile.TemporaryDirectory() as d:
            L.report(st, d, C)
            self.assertTrue(os.path.getsize(os.path.join(d, "trades.csv")))

if __name__ == "__main__":
    unittest.main()
