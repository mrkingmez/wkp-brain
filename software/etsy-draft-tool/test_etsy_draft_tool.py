import datetime as dt
import json
import os
import tempfile
import unittest

import etsy_draft_tool as m

GOOD = {"title": "Veteran Christmas Printable", "description": "Nice print. " + m.AI_LINE,
        "price": 4.5, "quantity": 999, "taxonomy_id": 1, "tags": ["veteran", "christmas"]}


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.cap = os.path.join(self.d, "cap.json")
        self.day = dt.date(2026, 12, 14)

    def tool(self, day=None):
        self.tr = m.DryRunTransport()
        return m.EtsyDraftTool(self.tr, "1", m.CapCounter(self.cap, day or self.day))

    def test_scopes_exact(self):
        self.assertEqual(m.SCOPES, ("listings_r", "listings_w", "transactions_r", "shops_r"))

    def test_env_only_and_missing(self):
        with self.assertRaises(m.ToolError):
            m.env_config({})
        ok = {k: "x" for k in ("ETSY_KEYSTRING", "ETSY_SHARED_SECRET", "ETSY_ACCESS_TOKEN", "ETSY_SHOP_ID")}
        self.assertEqual(m.env_config(ok)["ETSY_SHOP_ID"], "x")

    def test_no_secrets_in_source(self):
        src = open(m.__file__, encoding="utf8").read()
        self.assertNotRegex(src, r"[a-z0-9]{24}:[a-z0-9]{10}")

    def test_draft_created_and_is_draft(self):
        r = self.tool().create_draft(dict(GOOD))
        self.assertEqual(r["state"], "draft")
        self.assertEqual(self.tr.calls[0][0], "POST")

    def test_state_active_blocked(self):
        for k in ("state", "status", "active", "publish"):
            with self.assertRaises(m.BlockedError):
                self.tool().create_draft(dict(GOOD, **{k: "active"}))

    def test_no_state_in_payload_sent(self):
        self.tool().create_draft(dict(GOOD))
        self.assertNotIn("state", self.tr.calls[0][2])

    def test_daily_cap(self):
        t = self.tool()
        for _ in range(3):
            t.create_draft(dict(GOOD))
        with self.assertRaises(m.CapError):
            t.create_draft(dict(GOOD))
        self.assertEqual(len(self.tr.calls), 3)

    def test_weekly_cap(self):
        for i in range(8):
            day = dt.date(2026, 12, 8) + dt.timedelta(days=i % 7 if i < 7 else 6)
            t = self.tool(day)
            t.create_draft(dict(GOOD))
        with self.assertRaises(m.CapError):
            self.tool(dt.date(2026, 12, 14)).create_draft(dict(GOOD))

    def test_week_rolls_off(self):
        for _ in range(3):
            self.tool(dt.date(2026, 12, 1)).create_draft(dict(GOOD))
        self.tool(dt.date(2026, 12, 14)).create_draft(dict(GOOD))

    def test_cap_not_counted_on_failure(self):
        with self.assertRaises(m.ToolError):
            self.tool().create_draft(dict(GOOD, title=""))
        self.assertEqual(m.CapCounter(self.cap, self.day).counts(), (0, 0))

    def test_corrupt_cap_file_refuses(self):
        open(self.cap, "w").write("{bad")
        with self.assertRaises(m.CapError):
            self.tool().create_draft(dict(GOOD))
        self.assertEqual(self.tr.calls, [])

    def test_validation(self):
        bad = [dict(GOOD, title="x" * 141), dict(GOOD, tags=["a"] * 14),
               dict(GOOD, tags=["x" * 21]), dict(GOOD, description="no ai line"),
               dict(GOOD, title="a — b"), dict(GOOD, who_made="robot")]
        for b in bad:
            with self.assertRaises(m.ToolError):
                self.tool().create_draft(b)

    def test_orders_scrubbed(self):
        r = self.tool().get_orders()
        s = json.dumps(r)
        for w in ("Fake Buyer", "x@example.com", "1 Fake St"):
            self.assertNotIn(w, s)
        self.assertIn("receipt_id", s)

    def test_live_locked(self):
        with self.assertRaises(m.BlockedError):
            m.LiveTransport({}, environ={})

    def test_dryrun_unknown_call_blocked(self):
        with self.assertRaises(m.BlockedError):
            m.DryRunTransport().request("DELETE", "/listings/1")

    def test_cli_dry_run(self):
        f = os.path.join(self.d, "d.json")
        json.dump(GOOD, open(f, "w"))
        self.assertEqual(m.main(["create", "--file", f, "--cap-file", self.cap]), 0)
        self.assertEqual(m.CapCounter(self.cap).counts()[0], 1)


if __name__ == "__main__":
    unittest.main()
