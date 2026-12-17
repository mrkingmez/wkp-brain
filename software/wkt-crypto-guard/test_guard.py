import unittest, guard as G
CFG = {"stale_minutes": 25, "auto_restart": True}
NOW = G.parse_z("2026-12-14T17:00:00Z")
def st(scan, pos=0):
    return {"last_scan": scan, "ledgers": {"zac": {"positions": pos}, "main": {"positions": 0}}}
class T(unittest.TestCase):
    def test_fresh_is_ok(self):
        a = G.assess(st("2026-12-14T16:50:00Z"), NOW, CFG)
        self.assertEqual(G.decide(a, "Running", CFG), ("OK", False)); self.assertFalse(a["unprotected"])
    def test_stale_with_position_is_flagged_unprotected(self):
        a = G.assess(st("2026-12-14T15:00:00Z", pos=1), NOW, CFG)
        self.assertTrue(a["stale"] and a["unprotected"]); self.assertEqual(a["open_positions"], {"zac": 1})
    def test_stale_no_position_not_unprotected(self):
        a = G.assess(st("2026-12-14T15:00:00Z"), NOW, CFG)
        self.assertTrue(a["stale"]); self.assertFalse(a["unprotected"])
    def test_restart_only_when_task_not_running_and_enabled(self):
        a = G.assess(st("2026-12-14T15:00:00Z"), NOW, CFG)
        self.assertEqual(G.decide(a, "Ready", CFG)[1], True)
        self.assertEqual(G.decide(a, "Running", CFG)[1], False)
        self.assertEqual(G.decide(a, "Ready", {**CFG, "auto_restart": False})[1], False)
    def test_missing_scan_counts_as_stale(self):
        self.assertTrue(G.assess({"ledgers": {}}, NOW, CFG)["stale"])
if __name__ == "__main__": unittest.main()
