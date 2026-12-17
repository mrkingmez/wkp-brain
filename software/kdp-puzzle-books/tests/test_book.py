"""Layout, build, validator and cover tests."""
import copy
import glob
import json
import os
import re

import pymupdf
import pytest
from reportlab.pdfgen import canvas as rl_canvas

import cover_template
import validator
from kdp_puzzles import book, specs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIGS = [p for p in sorted(glob.glob(os.path.join(ROOT, "configs", "*.json")))
           if json.load(open(p, encoding="utf-8")).get("mode") != "coloring"]   # coloring books have their own tests
BANNED = re.compile("ken" + "ken|mur" + "dle", re.I)   # split so this file does not match itself


def mini_cfg(**kw):
    cfg = {
        "name": "mini", "title": "Mini Test Book", "subtitle": "Small", "series": "Test, Volume 1", "author": "",
        "copyright_holder": "Test Holder", "year": 2026, "trim": "8.5x11", "bleed": False, "seed": 7,
        "label": "Puzzle", "show_type": True,
        "front": [{"page": "title"}, {"page": "copyright"},
                  {"page": "howto", "types": ["sudoku", "maze"], "levels": {"sudoku": ["kids4"]}}],
        "sections": [{"pages": [{"page": "text", "kicker": "Case 1", "title": "Story", "body": ["One line."]}],
                      "blocks": [
                          {"type": "sudoku", "level": "kids4", "count": 8, "per_page": 4},
                          {"type": "logicgrid", "level": "kids", "count": 2, "opts": {"themes": "KIDS", "theme": "$case"}},
                          {"type": "logicgrid", "level": "easy", "count": 2, "spread": True, "opts": {"themes": "COZY"}},
                          {"type": "maze", "level": "easy", "count": 2},
                          {"type": "cagemath", "level": "kids", "count": 2, "per_page": 2},
                          {"type": "futoshiki", "level": "kids", "count": 2, "per_page": 2},
                          {"type": "wordsearch", "level": "kids", "count": 2}]}],
    }
    cfg["sections"][0]["blocks"][1]["opts"]["theme"] = "2d"
    cfg.update(kw)
    return cfg


@pytest.fixture(scope="module")
def mini_build(tmp_path_factory):
    out = str(tmp_path_factory.mktemp("mini"))
    cfg = mini_cfg()
    pages, _ = book.plan_book(cfg)
    cfg["target_pages"] = max(24, len(pages))
    pdf, man = book.build(cfg, out)
    return pdf, os.path.join(out, "manifest.json"), man


def test_specs_numbers():
    assert specs.gutter(110) == 0.375 and specs.gutter(150) == 0.375 and specs.gutter(151) == 0.5
    assert specs.spine_width(110) == 0.2477
    with pytest.raises(ValueError):
        specs.check_page_count(23, "8.5x11")
    with pytest.raises(ValueError):
        specs.check_page_count(591, "8.5x11")


def test_cover_wrap_size_matches_kdp_formula(tmp_path):
    s = cover_template.wrap_size(110)
    assert s["spine_in"] == 0.2477
    assert s["width_in"] == round(0.125 * 2 + 8.5 * 2 + 110 * 0.002252, 4) == 17.4977
    assert s["height_in"] == 11.25
    assert s["px_300dpi"] == (5249, 3375)
    assert cover_template.wrap_size(110, paper="cream")["spine_in"] == 0.275
    r = cover_template.build(110, str(tmp_path), title="T", png=False)
    pg = pymupdf.open(r["pdf"])[0]
    assert abs(pg.rect.width - 17.4977 * 72) < 0.1 and abs(pg.rect.height - 11.25 * 72) < 0.1
    with pytest.raises(ValueError):
        cover_template.wrap_size(10)


def test_mini_book_validates(mini_build):
    pdf, mf, man = mini_build
    rep = validator.validate(pdf, mf)
    assert rep["ok"], rep["errors"][:5]
    assert rep["info"]["pages"] == man["pages"] >= 24
    assert rep["info"]["puzzles_reverified"] == len(man["puzzles"]) == 20
    for p in man["puzzles"]:
        assert p["key_page"] > p["page"]


def test_spreads_start_on_left_pages(mini_build):
    _, _, man = mini_build
    kinds = man["page_kinds"]
    for p in man["puzzles"]:
        if p["kind"] == "logicgrid" and p["level"] == "easy":
            assert p["page"] % 2 == 0, "a two-page case must open on a left (even) page"
            assert kinds[p["page"]] == "puzzles"


def test_target_pages_enforced():
    cfg = mini_cfg(target_pages=200)
    with pytest.raises(ValueError):
        book.plan_book(cfg)


def test_validator_catches_tampered_puzzle(mini_build, tmp_path):
    pdf, mf, _ = mini_build
    m = json.load(open(mf, encoding="utf-8"))
    bad = copy.deepcopy(m)
    g = bad["puzzles"][0]["data"]["grid"]
    for i, v in enumerate(g):      # blank every given: now many solutions
        g[i] = 0
    bad["puzzles"][1]["key_page"] = bad["puzzles"][1]["page"]
    p = tmp_path / "bad.json"
    p.write_text(json.dumps(bad), encoding="utf-8")
    rep = validator.validate(pdf, str(p))
    assert not rep["ok"]
    txt = " | ".join(rep["errors"])
    assert "Puzzle 1: re-verify FAILED" in txt
    assert "Puzzle 2: answer page" in txt


def test_validator_catches_bad_pdf(tmp_path):
    f = str(tmp_path / "bad.pdf")
    c = rl_canvas.Canvas(f, pagesize=(612, 792))
    for i in range(24):
        c.setFont("Helvetica", 6)            # standard 14 font: not embedded, and under 7 pt
        c.setFillColorRGB(1, 0, 0)            # color ink
        c.drawString(5, 5, "edge")            # inside the 0.25 in margin
        c.showPage()
    c.save()
    rep = validator.validate(f, None)
    txt = " | ".join(rep["errors"])
    assert not rep["ok"]
    assert "not embedded" in txt and "KDP minimum is 7" in txt and "colored text" in txt and "margin" in txt


def test_validator_catches_wrong_page_size(tmp_path):
    f = str(tmp_path / "small.pdf")
    c = rl_canvas.Canvas(f, pagesize=(432, 648))
    for i in range(24):
        c.showPage()
    c.save()
    rep = validator.validate(f, None)
    assert any("size" in e for e in rep["errors"])


@pytest.mark.parametrize("path", CONFIGS, ids=[os.path.basename(p) for p in CONFIGS])
def test_book_configs_plan_to_target(path):
    cfg = json.load(open(path, encoding="utf-8"))
    pages, entries = book.plan_book(cfg)
    assert len(pages) == cfg["target_pages"] and len(pages) <= 112
    assert all(e.get("key_page") for e in entries)
    assert pages[-1]["page"] in ("keys", "notes")


def test_no_banned_names_in_code_configs_or_books():
    hits = []
    for pat in ("kdp_puzzles/*.py", "configs/*.json", "*.py", "README.md", "KDP-SPECS.md"):   # tester reports may name the marks
        for f in glob.glob(os.path.join(ROOT, pat)):
            if BANNED.search(open(f, encoding="utf-8").read()):
                hits.append(f)
    books = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "KDP", "books")
    for pdf in glob.glob(os.path.join(books, "*", "interior.pdf")):
        doc = pymupdf.open(pdf)
        if any(BANNED.search(pg.get_text()) for pg in doc):
            hits.append(pdf)
    assert not hits, hits


def test_built_books_validate_if_present():
    books = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "KDP", "books")
    pdfs = glob.glob(os.path.join(books, "*", "interior.pdf"))
    for pdf in pdfs:
        mf = os.path.join(os.path.dirname(pdf), "manifest.json")
        if os.path.exists(mf) and json.load(open(mf, encoding="utf-8")).get("mode") == "coloring":
            continue          # coloring books are checked by coloring_validator.py
        rep = validator.validate(pdf, mf)
        assert rep["ok"], (pdf, rep["errors"][:5])
        assert rep["info"]["pages"] in (110, 112)


def test_each_kids_case_has_one_closer_that_matches_its_story():
    """The story states when it happened; only the Closer names a culprit, and it must agree."""
    from kdp_puzzles import themes
    cfg = json.load(open(os.path.join(ROOT, "configs", "tin-whistle.json"), encoding="utf-8"))
    pages, entries = book.plan_book(cfg)
    closers = [e["puzzle"] for e in entries if e["kind"] == "logicgrid" and e["puzzle"].data.get("closing")]
    assert len(closers) == 5
    for p, key in zip(closers, ["1d", "2d", "3d", "4d", "5d"]):
        t = themes.KIDS[key]
        assert p.solution["answer"] == t["q_answer"] and t["q_answer"] in t["closing"]
        assert p.data["cats"][0]["items"][p.data["question_slot"]] == t["q_item"]


def test_book1_stories_are_dealt_evenly_and_never_back_to_back():
    cfg = json.load(open(os.path.join(ROOT, "configs", "thistle-and-quill.json"), encoding="utf-8"))
    names = [d["theme"] for blk in cfg["sections"][0]["blocks"] for d in book._deal(cfg, blk, blk["count"], None)]
    cfg.pop("_dealt")
    assert len(names) == 60 and all(names.count(n) == 3 for n in set(names))
    assert all(a != b for a, b in zip(names, names[1:]))
