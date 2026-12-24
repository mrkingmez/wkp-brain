"""Offline tests: card discovery (.xls/.xlsx, '(1)' copies) and no pick = loss.
Run: python test_pickem.py"""
import os
import tempfile
import time
import unittest
from pathlib import Path

import openpyxl
from openpyxl.styles import PatternFill

import config
import pickem_card
import poller

GREEN = PatternFill("solid", fgColor="FF339966")


def make_xlsx(path: Path, marks: list):
    """marks: one entry per game, 'fav', 'dog' or None."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws["B1"] = "NFL ( 20 December)"
    for i, mark in enumerate(marks, start=2):
        ws.cell(i, 2, f"FAV{i}")
        ws.cell(i, 3, 3.5)
        ws.cell(i, 4, f"DOG{i}")
        if mark:
            ws.cell(i, 2 if mark == "fav" else 4).fill = GREEN
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


class Cards(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.saved = config.CARD_ROOTS
        config.CARD_ROOTS = [self.root]

    def tearDown(self):
        config.CARD_ROOTS = self.saved
        self.tmp.cleanup()

    def card(self, name, marks, age):
        p = self.root / "Week 15" / name
        make_xlsx(p, marks)
        t = time.time() - age
        os.utime(p, (t, t))
        return p

    def test_finds_numbered_xlsx(self):
        p = self.card("Sanders_Week 15 Entry (1).xlsx", ["fav"], 0)
        self.assertEqual(config.hybrid_card_path(15), p)
        self.assertFalse(config.control_card_path(15).exists())

    def test_newest_with_picks_wins(self):
        good = self.card("Sanders_Week 15 Entry (1).xlsx", ["fav", "dog"], 60)
        self.card("Sanders_Week 15 Entry (2).xlsx", [None, None], 0)
        self.assertEqual(config.hybrid_card_path(15), good)

    def test_ignores_other_names(self):
        self.card("CODENAME_Week 15 Entry.xlsx", ["fav"], 0)
        self.card("~$Sanders_Week 15 Entry.xlsx", ["fav"], 0)
        self.card("Sanders_Week 15P Entry.xlsx", ["fav"], 0)
        self.assertFalse(config.hybrid_card_path(15).exists())
        self.assertTrue(config.control_card_path(15).exists())

    def test_xlsx_picks_read(self):
        card = pickem_card.read_card(self.card("Sanders_Week 15 Entry.xlsx", ["fav", "dog", None], 0))
        self.assertEqual([g["pick"] for g in card["games"]], ["favored", "underdog", None])

    def test_no_pick_is_a_loss(self):
        self.card("Sanders_Week 15 Entry.xlsx", ["fav", None], 0)
        panel = poller.build_pickem_panel(15, {"events": []}, {"events": []}, [])
        rec = panel["record"]["record"]
        self.assertEqual((rec["lost"], rec["unmarked"], rec["undecided"], rec["total"]), (1, 1, 1, 2))
        self.assertEqual(panel["games"][1]["verdict"], "LOST")
        self.assertEqual(panel["games"][1]["pick_display"], "NO PICK")


if __name__ == "__main__":
    unittest.main()
