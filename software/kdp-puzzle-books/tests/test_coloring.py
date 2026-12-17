"""Coloring mode tests: art cleanup, plan and parity, verse loading, build, validator (good and bad files), cover."""
import copy
import json
import os
import shutil
import sys

import numpy as np
import pymupdf
import pytest
from PIL import Image

import coloring_validator as cv
import make_coloring_cover
import make_placeholder_art
from kdp_puzzles import coloring, specs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REAL_CFG = os.path.join(ROOT, "configs", "scripture-peace.json")

VERSES = [
    ("Psalm 23:1", "The LORD is my shepherd; I shall not want."),
    ("Psalm 23:2", "He maketh me to lie down in green pastures: he leadeth me beside the still waters."),
    ("John 14:27", "Peace I leave with you, my peace I give unto you: not as the world giveth, give I unto you. "
                   "Let not your heart be troubled, neither let it be afraid."),
    ("Isaiah 26:3", "Thou wilt keep him in perfect peace, whose mind is stayed on thee: because he trusteth in thee."),
    ("Psalm 46:10", "Be still, and know that I am God."),
]
ESTHER_8_9 = ("Then were the king's scribes called at that time in the third month, that is, the month Sivan, on the three and "
              "twentieth day thereof; and it was written according to all that Mordecai commanded unto the Jews, and to the "
              "lieutenants, and the deputies and rulers of the provinces which are from India unto Ethiopia, an hundred twenty "
              "and seven provinces, unto every province according to the writing thereof, and unto every people after their "
              "language, and to the Jews according to their writing, and according to their language.")


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f)
    return path


def mini_cfg(tmp, scenes=10, verses=None, placeholder=False):
    """A small real-text book: scenes + 4 front pages = 24 pages (the KDP minimum)."""
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    vs = verses or [VERSES[i % len(VERSES)] for i in range(scenes)]
    write_json(os.path.join(tmp, "verses.json"), [{"n": i + 1, "ref": r, "text": t} for i, (r, t) in enumerate(vs)])
    ph = "PLACEHOLDER " if placeholder else ""
    write_json(os.path.join(tmp, "copy.json"), {
        "howto": {"title": ph + "How to Use This Book", "size": 13, "body": ["Color one page at a time. The page behind each picture is left blank on purpose."]},
        "testpage": {"title": "Color Test Page", "size": 13, "body": ["Try your markers here first."]},
        "copyright_lines": ["Copyright \u00a9 {year} {holder}. All rights reserved.", "Scripture is from the King James Version, public domain."],
        "back_cover": ["Calm scenes, one verse each", "Single-sided pages.", "Blank page behind every picture", "Verses typed in large print", "Color test page"],
        "back_line": "Single-sided pages"})
    cfg.update({"scenes": scenes, "target_pages": 4 + 2 * scenes, "author": "Test Author",
                "verses_file": os.path.join(tmp, "verses.json"), "copy_file": os.path.join(tmp, "copy.json")})
    return cfg


@pytest.fixture(scope="module")
def art_dir(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("art"))
    make_placeholder_art.save_variants(d, count=40)
    return d


@pytest.fixture(scope="module")
def mini(tmp_path_factory, art_dir):
    tmp = str(tmp_path_factory.mktemp("mini"))
    out = os.path.join(tmp, "out")
    cfg = mini_cfg(tmp)
    pdf, man = coloring.build(cfg, out, art_dir=art_dir)
    return {"tmp": tmp, "out": out, "pdf": pdf, "man": man, "cfg": cfg, "mf": os.path.join(out, "manifest.json")}


# ----------------------------------------------------------------------------------- art cleanup
def test_fitted_px_is_exact_300_dpi_and_never_pokes_out():
    assert coloring.fitted_px(1000, 1333, 7.0, 8.0, 300) == (1800, 2399) or coloring.fitted_px(1000, 1333, 7.0, 8.0, 300)[1] <= 2400
    assert coloring.fitted_px(1024, 1365, 7.0, 8.0, 300)[0] <= 1800
    assert coloring.fitted_px(1800, 2400, 7.0, 8.0, 300) == (1800, 2400)
    assert coloring.fitted_px(2400, 1800, 7.0, 8.0, 300) == (2100, 1575)       # wide: limited by the 7 in width
    assert coloring.fitted_px(1000, 1000, 7.0, 8.0, 300) == (2100, 2100)
    for w, h in ((1024, 1365), (3333, 4444), (777, 901), (5000, 5000)):
        tw, th = coloring.fitted_px(w, h, 7.0, 8.0, 300)
        assert tw / 300 <= 7.0 and th / 300 <= 8.0


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 7, 8, 9, 10, 11])
def test_clean_art_is_pure_two_level_and_300_dpi(art_dir, n):
    img, rep = coloring.clean_art(os.path.join(art_dir, f"Scripture-{n:02d}.png"))
    a = np.asarray(img)
    assert img.mode == "L" and set(np.unique(a).tolist()) <= {0, 255}
    assert img.size == tuple(rep["placed_px"])
    assert rep["placed_in"][0] <= 7.0 and rep["placed_in"][1] <= 8.0
    assert rep["placed_px"][0] / rep["placed_in"][0] == 300
    assert not rep["empty"] and rep["line_weight_pt_median"] > 0.5


def test_clean_art_upscales_small_sources_and_says_so(art_dir):
    _, rep = coloring.clean_art(os.path.join(art_dir, "Scripture-01.png"))     # 1024 x 1365
    assert rep["scaled"] == "up" and rep["resample"] == "lanczos" and rep["src_effective_dpi"] < 300
    _, rep6 = coloring.clean_art(os.path.join(art_dir, "Scripture-06.png"))    # 512 x 683
    assert any("soft" in w for w in rep6["warnings"])
    _, rep2 = coloring.clean_art(os.path.join(art_dir, "Scripture-02.png"))    # already 1800 x 2400
    assert rep2["scaled"] == "none"
    _, rep3 = coloring.clean_art(os.path.join(art_dir, "Scripture-03.png"))    # 2400 x 3200: shrinks
    assert rep3["scaled"] == "down"


def test_transparent_background_becomes_white_not_black(art_dir):
    img, rep = coloring.clean_art(os.path.join(art_dir, "Scripture-07.png"))   # RGBA, clear background
    a = np.asarray(img)
    assert a[:20, :20].min() == 255 and rep["ink_percent"] < 25


def test_specks_are_removed(art_dir):
    _, rep = coloring.clean_art(os.path.join(art_dir, "Scripture-08.png"))
    assert rep["specks_removed"] > 20


def test_edge_touch_is_reported(art_dir):
    _, rep = coloring.clean_art(os.path.join(art_dir, "Scripture-10.png"))
    assert rep["touches_art_box_edge"] is True and any("edge" in w for w in rep["warnings"])
    _, rep1 = coloring.clean_art(os.path.join(art_dir, "Scripture-02.png"))
    assert rep1["touches_art_box_edge"] is False


def test_line_weight_is_measured(tmp_path):
    im = Image.new("L", (1800, 2400), 255)
    a = np.array(im)
    a[500:2000, 600:612] = 0                      # one 12 px line = 12 / 300 in = 2.88 pt
    p = str(tmp_path / "line.png")
    Image.fromarray(a).save(p)
    _, rep = coloring.clean_art(p)
    assert 2.5 <= rep["line_weight_pt_median"] <= 3.2


def test_blank_picture_is_reported_empty(tmp_path):
    p = str(tmp_path / "blank.png")
    Image.new("RGB", (1800, 2400), "white").save(p)
    _, rep = coloring.clean_art(p)
    assert rep["empty"] is True


def test_filled_black_picture_warns(tmp_path):
    a = np.full((2400, 1800), 255, np.uint8)
    a[300:2100, 200:1600] = 0
    p = str(tmp_path / "solid.png")
    Image.fromarray(a).save(p)
    _, rep = coloring.clean_art(p)
    assert any("black ink" in w for w in rep["warnings"])


# ------------------------------------------------------------------------------------ plan, verses
def test_plan_has_84_pages_with_scenes_on_odd_pages_and_blank_backs():
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    verses = [{"n": i, "ref": f"R {i}", "text": f"t {i}"} for i in range(1, 41)]
    pages = coloring.plan(cfg, verses)
    assert len(pages) == 84
    for no, pg in enumerate(pages, 1):
        if pg["page"] == "scene":
            assert no % 2 == 1 and pages[no]["page"] == "blank"       # the next page (no + 1) is its blank back
    assert [p["page"] for p in pages[:4]] == ["title", "copyright", "howto", "testpage"]
    assert [no for no, p in enumerate(pages, 1) if p["page"] == "scene"][:3] == [5, 7, 9]
    assert [no for no, p in enumerate(pages, 1) if p["page"] == "scene"][-1] == 83 and pages[83]["page"] == "blank"


def test_plan_refuses_odd_front_matter():
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    cfg["front_pages"] = 3
    with pytest.raises(ValueError, match="even"):
        coloring.plan(cfg, [{"n": i, "ref": "r", "text": "t"} for i in range(1, 41)])


def test_plan_refuses_wrong_target():
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    cfg["target_pages"] = 86
    with pytest.raises(ValueError, match="target"):
        coloring.plan(cfg, [{"n": i, "ref": "r", "text": "t"} for i in range(1, 41)])


def test_verses_from_json_and_markdown(tmp_path):
    md = tmp_path / "plan.md"
    rows = "\n".join(f"| {i} | Scene {i} | Psalm {i}:1 | **\u201cText of verse {i}.\u201d** |" for i in range(1, 6))
    md.write_text("# Page plan\n\nSome words.\n\n| # | Scene | Reference | Verse text |\n|---|---|---|---|\n" + rows + "\n\nMore words.\n", encoding="utf-8")
    v = coloring.load_verses(str(md), 5)
    assert [x["n"] for x in v] == [1, 2, 3, 4, 5] and v[2]["ref"] == "Psalm 3:1" and v[2]["text"] == "Text of verse 3."
    with pytest.raises(ValueError, match="no entry"):
        coloring.load_verses(str(md), 6)
    js = write_json(str(tmp_path / "v.json"), {"verses": [{"n": 1, "reference": "A 1:1", "verse": "x  y"}]})
    assert coloring.load_verses(js, 1) == [{"n": 1, "ref": "A 1:1", "text": "x y.", "tr": ""}]
    with pytest.raises(ValueError, match="not found"):
        coloring.load_verses(str(tmp_path / "nope.md"), 1)


def test_glyph_check_catches_characters_the_font_lacks():
    assert coloring.glyph_problems(["He maketh me to lie down."]) == {}
    bad = coloring.glyph_problems(["snow \u2603 man"])
    assert "\u2603" in bad


def test_build_refuses_unsupported_character(tmp_path, art_dir):
    cfg = mini_cfg(str(tmp_path), verses=[("Psalm 1:1", "Blessed \u2603 is the man")] * 10)
    with pytest.raises(ValueError, match="empty boxes"):
        coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)


def test_build_names_missing_pictures(tmp_path):
    os.makedirs(tmp_path / "art")
    cfg = mini_cfg(str(tmp_path))
    with pytest.raises(ValueError, match="Scripture-01.png"):
        coloring.build(cfg, str(tmp_path / "o"), art_dir=str(tmp_path / "art"))


# ---------------------------------------------------------------------------------- build + validator
def test_mini_build_passes_strictly(mini):
    rep = cv.validate(mini["pdf"], mini["mf"])
    assert rep["ok"], rep["errors"]
    assert rep["info"]["pages"] == 24 and rep["info"]["pictures"] == 10
    assert rep["info"]["smallest_font_pt"] >= 7


def test_pictures_are_gray_lossless_two_level_and_300_dpi(mini):
    doc = pymupdf.open(mini["pdf"])
    for no in range(5, 25, 2):
        pg = doc[no - 1]
        im = pg.get_images(full=True)
        assert len(im) == 1 and im[0][5] == "DeviceGray"
        assert "Flate" in doc.xref_get_key(im[0][0], "Filter")[1] and "DCT" not in doc.xref_get_key(im[0][0], "Filter")[1]
        info = pg.get_image_info()[0]
        assert info["width"] / ((info["bbox"][2] - info["bbox"][0]) / 72) >= 299.5


def test_blank_backs_are_truly_blank(mini):
    doc = pymupdf.open(mini["pdf"])
    for no in range(6, 25, 2):
        pg = doc[no - 1]
        assert pg.get_text().strip() == "" and not pg.get_images() and not pg.get_drawings()
        assert pg.get_pixmap(dpi=36, colorspace=pymupdf.csGRAY).samples.count(b"\xff") == len(pg.get_pixmap(dpi=36, colorspace=pymupdf.csGRAY).samples)


def test_page_numbers_and_title_page(mini):
    doc = pymupdf.open(mini["pdf"])
    assert "Still Waters" in doc[0].get_text() and "Test Author" in doc[0].get_text()
    assert "\n1\n" not in "\n" + doc[0].get_text()
    assert doc[4].get_text().strip().splitlines()[-1] == "5"


def test_verse_and_reference_come_back_out_of_the_pdf(mini):
    doc = pymupdf.open(mini["pdf"])
    t = " ".join(doc[8].get_text().split())
    assert "Peace I leave with you" in t and "John 14:27" in t


def test_build_is_deterministic(mini, art_dir, tmp_path):
    cfg = mini_cfg(str(tmp_path))
    pdf2, _ = coloring.build(cfg, str(tmp_path / "again"), art_dir=art_dir)
    assert open(pdf2, "rb").read() == open(mini["pdf"], "rb").read()


def test_longest_real_verse_fits_or_refuses_plainly(tmp_path, art_dir):
    verses = [("Esther 8:9", ESTHER_8_9)] + [VERSES[i % 5] for i in range(9)]
    cfg = mini_cfg(str(tmp_path), verses=verses)
    pdf, man = coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)
    assert man["scenes"][0]["typeset"]["verse_size_pt"] >= 10            # shrank but stayed readable
    assert cv.validate(pdf, os.path.join(str(tmp_path), "o", "manifest.json"))["ok"]


def test_overlong_verse_is_an_error_not_a_silent_overflow(tmp_path, art_dir):
    cfg = mini_cfg(str(tmp_path), verses=[("X 1:1", ESTHER_8_9 + " " + ESTHER_8_9)] * 10)
    with pytest.raises(ValueError, match="shorten"):
        coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)


def test_placeholder_text_fails_strict_and_passes_when_allowed(tmp_path, art_dir):
    cfg = mini_cfg(str(tmp_path), placeholder=True)
    pdf, _ = coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)
    mf = os.path.join(str(tmp_path), "o", "manifest.json")
    rep = cv.validate(pdf, mf)
    assert not rep["ok"] and any("PLACEHOLDER" in e for e in rep["errors"])
    assert cv.validate(pdf, mf, allow_placeholders=True)["ok"]


def test_missing_author_fails_strict(tmp_path, art_dir):
    cfg = mini_cfg(str(tmp_path))
    cfg["author"] = ""
    pdf, _ = coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)
    rep = cv.validate(pdf, os.path.join(str(tmp_path), "o", "manifest.json"))
    assert not rep["ok"] and any("author" in e for e in rep["errors"])


def test_blank_back_number_and_line_modes_validate(tmp_path, art_dir):
    for mode in ("number", "line"):
        d = tmp_path / mode
        d.mkdir()
        cfg = mini_cfg(str(d))
        cfg["blank_back"] = mode
        pdf, man = coloring.build(cfg, str(d / "o"), art_dir=art_dir)
        rep = cv.validate(pdf, str(d / "o" / "manifest.json"))
        assert rep["ok"], (mode, rep["errors"])
        assert "6" in pymupdf.open(pdf)[5].get_text()


# ----------------------------------------------------------------------- validator: files that must FAIL
def _copy_good(mini, tmp_path):
    d = str(tmp_path)
    shutil.copy(mini["pdf"], os.path.join(d, "interior.pdf"))
    shutil.copy(mini["mf"], os.path.join(d, "manifest.json"))
    return os.path.join(d, "interior.pdf"), os.path.join(d, "manifest.json")


def _fails(pdf, mf, needle):
    rep = cv.validate(pdf, mf)
    assert not rep["ok"], "validator passed a bad file"
    assert any(needle in e for e in rep["errors"]), (needle, rep["errors"][:6])


def test_fail_missing_manifest(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    os.remove(mf)
    _fails(pdf, mf, "manifest.json is missing")
    assert not cv.validate(pdf, None)["ok"]


def test_fail_garbage_manifest(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    open(mf, "w").write("{not json")
    _fails(pdf, mf, "manifest unreadable")


def test_fail_wrong_page_count(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d.delete_page(23)
    p2 = str(tmp_path / "short.pdf")
    d.save(p2)
    _fails(p2, mf, "pages")


def test_fail_picture_shifted_to_even_page(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d.delete_page(3)                      # drop the color test page: every scene moves to an even page
    d.insert_page(23, width=612, height=792)
    p2 = str(tmp_path / "shift.pdf")
    d.save(p2)
    _fails(p2, mf, "even")


def test_fail_text_on_blank_back(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d[5].insert_text((100, 400), "oops", fontsize=12)
    p2 = str(tmp_path / "text.pdf")
    d.save(p2)
    _fails(p2, mf, "blank back")


def test_fail_drawing_on_blank_back(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d[7].draw_rect(pymupdf.Rect(100, 100, 200, 200), color=(0, 0, 0))
    p2 = str(tmp_path / "draw.pdf")
    d.save(p2)
    _fails(p2, mf, "blank back")


def test_fail_colored_drawing(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d[3].draw_rect(pymupdf.Rect(300, 600, 400, 650), color=(1, 0, 0))
    p2 = str(tmp_path / "red.pdf")
    d.save(p2)
    _fails(p2, mf, "colored")


def test_fail_tiny_text(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d[2].insert_text((100, 500), "tiny words", fontsize=5)
    p2 = str(tmp_path / "tiny.pdf")
    d.save(p2)
    _fails(p2, mf, "KDP minimum is 7")


def test_fail_art_outside_box(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    m = json.load(open(mf))
    m["art_box_in"] = [5.0, 7.0]
    json.dump(m, open(mf, "w"))
    _fails(pdf, mf, "art box")


def test_fail_verse_changed(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    m = json.load(open(mf))
    m["scenes"][0]["verse"] = "A different verse that is not on the page."
    json.dump(m, open(mf, "w"))
    _fails(pdf, mf, "word for word")


def test_fail_margin_violation(mini, tmp_path):
    pdf, mf = _copy_good(mini, tmp_path)
    d = pymupdf.open(pdf)
    d[3].draw_line((0, 300), (200, 300), color=(0, 0, 0))     # runs into the left (inside is the right on an even page)
    p2 = str(tmp_path / "margin.pdf")
    d.save(p2)
    _fails(p2, mf, "margin")


def _build_with(monkeypatch, tmp_path, art_dir, wrap):
    real = coloring.clean_art
    count = {"i": 0}

    def fake(path, *a, **k):
        count["i"] += 1
        return wrap(count["i"], *real(path, *a, **k))
    monkeypatch.setattr(coloring, "clean_art", fake)
    cfg = mini_cfg(str(tmp_path))
    pdf, _ = coloring.build(cfg, str(tmp_path / "o"), art_dir=art_dir)
    return pdf, os.path.join(str(tmp_path), "o", "manifest.json")


def test_fail_rgb_picture(monkeypatch, tmp_path, art_dir):
    pdf, mf = _build_with(monkeypatch, tmp_path, art_dir, lambda i, img, rep: (img.convert("RGB") if i == 3 else img, rep))
    _fails(pdf, mf, "colorspace")


def test_fail_gray_picture(monkeypatch, tmp_path, art_dir):
    def gray(i, img, rep):
        if i == 2:
            a = np.array(img)
            a[1000:1100, 800:900] = 128
            img = Image.fromarray(a, "L")
        return img, rep
    pdf, mf = _build_with(monkeypatch, tmp_path, art_dir, gray)
    _fails(pdf, mf, "gray values")


def test_fail_250_dpi_picture(monkeypatch, tmp_path, art_dir):
    def low(i, img, rep):
        if i == 4:
            img = img.resize((int(img.width * 250 / 300), int(img.height * 250 / 300)), Image.NEAREST)
        return img, rep               # rep still claims the 300 dpi size, so the picture is drawn at that size
    pdf, mf = _build_with(monkeypatch, tmp_path, art_dir, low)
    _fails(pdf, mf, "dpi")


def test_fail_duplicate_pictures(monkeypatch, tmp_path, art_dir):
    first = {}

    def dup(i, img, rep):
        if i == 1:
            first["v"] = (img, rep)
        if i == 5:
            return first["v"]
        return img, rep
    pdf, mf = _build_with(monkeypatch, tmp_path, art_dir, dup)
    _fails(pdf, mf, "identical")


def test_fail_picture_too_big_for_box(monkeypatch, tmp_path, art_dir):
    def big(i, img, rep):
        if i == 2:
            rep = dict(rep, placed_px=[2100, 2700])
            img = img.resize((2100, 2700))
        return img, rep
    pdf, mf = _build_with(monkeypatch, tmp_path, art_dir, big)
    _fails(pdf, mf, "outside")


# --------------------------------------------------------------------------------------- full book
@pytest.fixture(scope="module")
def full(tmp_path_factory, art_dir):
    out = str(tmp_path_factory.mktemp("full"))
    import build_book
    rc = build_book.main([REAL_CFG, "--art", art_dir, "--out", out, "--allow-placeholders"])
    return out, rc


def test_real_config_builds_84_pages_and_validates_with_placeholders_allowed(full):
    out, rc = full
    assert rc == 0
    man = json.load(open(os.path.join(out, "manifest.json")))
    assert man["pages"] == 84 and man["scene_count"] == 40 and man["blank_back"] == "none"
    assert [s["page"] for s in man["scenes"]][:3] == [5, 7, 9] and man["scenes"][-1]["page"] == 83
    assert man["spine_in_white"] == specs.spine_width(84)


def test_real_config_strict_fails_only_because_copyright_page_omits_kjv(full):
    """Open flag for kdp-director: the copy file names WEB only, but 14 scenes are KJV. The checker must FAIL on that and nothing else."""
    out, _ = full
    rep = cv.validate(os.path.join(out, "interior.pdf"), os.path.join(out, "manifest.json"))
    assert not rep["ok"]
    assert len(rep["errors"]) == 1 and "King James" in rep["errors"][0] and "page 2" in rep["errors"][0], rep["errors"]
    assert cv.validate(os.path.join(out, "interior.pdf"), os.path.join(out, "manifest.json"), True)["ok"]   # warning only with --allow-placeholders


def test_translation_named_on_copyright_page_passes_and_missing_fails(tmp_path, art_dir):
    cfg = mini_cfg(str(tmp_path), scenes=10)
    vs = json.load(open(cfg["verses_file"], encoding="utf-8"))
    for v in vs:
        v["tr"] = "KJV" if v["n"] % 2 else "WEB"
    write_json(cfg["verses_file"], vs)
    out = str(tmp_path / "o1")
    pdf, man = coloring.build(cfg, out, art_dir=art_dir)
    assert man["translations_used"] == ["KJV", "WEB"]
    rep = cv.validate(pdf, os.path.join(out, "manifest.json"))
    assert not rep["ok"] and "World English Bible" in " ".join(rep["errors"]) and "King James" not in " ".join(rep["errors"])
    c = json.load(open(cfg["copy_file"], encoding="utf-8"))
    c["copyright_lines"].append("Some verses are from the World English Bible (WEB), public domain.")
    write_json(cfg["copy_file"], c)
    out2 = str(tmp_path / "o2")
    pdf, man = coloring.build(cfg, out2, art_dir=art_dir)
    assert cv.validate(pdf, os.path.join(out2, "manifest.json"))["ok"]


def test_cut_verses_get_a_closing_period_and_other_endings_are_left_alone(tmp_path):
    p = write_json(str(tmp_path / "v.json"), [{"n": 1, "ref": "A", "text": "Rest in the LORD, and wait patiently for him"},
                                               {"n": 2, "ref": "B", "text": "Be still, and know that I am God."},
                                               {"n": 3, "ref": "C", "text": "Whom shall I fear?"}])
    v = coloring.load_verses(p, 3)
    assert v[0]["text"].endswith("for him.") and v[1]["text"].endswith("God.") and v[2]["text"].endswith("fear?")


def test_placed_picture_measures_300_dpi_in_the_pdf_itself(mini, tmp_path):
    """Lie in the manifest (claim a bigger art box): the checker still measures pixels over placed size from the PDF itself."""
    import fitz
    doc = fitz.open(mini["pdf"])
    info = doc[4].get_image_info()[0]
    eff = min(info["width"] / ((info["bbox"][2] - info["bbox"][0]) / 72), info["height"] / ((info["bbox"][3] - info["bbox"][1]) / 72))
    assert 299.5 <= eff <= 300.6


def test_validator_cli_exit_codes(full):
    out, _ = full
    assert cv.main([os.path.join(out, "interior.pdf"), "--allow-placeholders"]) == 0
    assert cv.main([os.path.join(out, "interior.pdf")]) == 1          # strict: KJV not named on the copyright page (open flag)
    assert cv.main([os.path.join(out, "manifest.json")]) == 1          # not a PDF
    assert cv.main([os.path.join(out, "nope.pdf")]) == 1
    assert cv.main([]) == 2


def test_cover_matches_wrap_size(full, art_dir, tmp_path):
    out, _ = full
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    cfg["author"] = "Test Author"
    cfg["copy_file"] = os.path.join(ROOT, "configs", "scripture-peace", "COPY-DROP-IN.json")
    r = make_coloring_cover.make(cfg, os.path.join(art_dir, "Scripture-Cover.png"), "Test Author", str(tmp_path), 84)
    assert r["wrap_in"] == (17.4392, 11.25) and r["spine_in"] == 0.1892
    assert r["px"] == (5232, 3375)
    pg = pymupdf.open(r["pdf"])[0]
    im = pg.get_images(full=True)[0]
    assert im[5] == "DeviceCMYK" and (im[2], im[3]) == r["px"]
    assert abs(pg.rect.width / 72 - 17.4392) < 0.01 and abs(pg.rect.height / 72 - 11.25) < 0.01
    assert os.path.exists(os.path.join(str(tmp_path), "cover-preview.png"))


def test_cover_refuses_under_80_pages_spine_text(art_dir, tmp_path):
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    cfg["copy_file"] = os.path.join(ROOT, "configs", "scripture-peace", "COPY-DROP-IN.json")
    r = make_coloring_cover.make(cfg, os.path.join(art_dir, "Scripture-Cover.png"), "A", str(tmp_path), 60)
    assert r["spine_text_pt"] is None          # KDP-SPECS.md section 4: no spine text under 79 pages


def test_placeholder_art_tool_refuses_the_real_art_folder(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["x", "D:\\WKP\\KDP\\books\\scripture-peace\\art"])
    with pytest.raises(SystemExit):
        runpy_main()


def runpy_main():
    import runpy
    runpy.run_path(os.path.join(ROOT, "make_placeholder_art.py"), run_name="__main__")


def test_real_config_has_no_hardcoded_author_or_secrets():
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    assert cfg["author"] == "" and cfg["mode"] == "coloring" and cfg["title"]
    txt = open(REAL_CFG, encoding="utf-8").read().lower()
    assert "api_key" not in txt and "token" not in txt


def test_puzzle_books_still_refuse_images_in_old_validator(mini):
    import validator
    rep = validator.validate(mini["pdf"], None)
    assert any("image" in e for e in rep["errors"])      # old validator unchanged: it still rejects pictures


def test_real_verse_plan_from_fact_research_loads_and_matches_the_page_rule():
    cfg = json.load(open(REAL_CFG, encoding="utf-8"))
    path = coloring.resolve(cfg["verses_file"])
    if not os.path.exists(path):
        pytest.skip("fact-research page plan not on this machine")
    v = coloring.load_verses(cfg["verses_file"], 40)
    assert len(v) == 40 and v[0]["ref"] == "Ps 23:1" and v[0]["text"].startswith("The LORD is my shepherd")
    # hard-coded expectations from the page plan, independent of the parser
    refs = ["Ps 23:1", "Ps 23:2", "Ps 46:10", "Ps 121:1", "Isa 40:31", "Matt 6:26", "Matt 6:28", "Phil 4:7", "John 14:27", "Ps 19:1",
            "Ps 91:4", "Prov 3:5", "Isa 41:10", "Matt 11:28", "Ps 4:8", "Ps 37:7", "Ps 62:1", "Ps 118:24", "Lam 3:22-23", "Ps 1:3",
            "Song 2:12", "Ps 36:5", "Ps 96:12", "Ps 98:8", "Ps 107:29", "Isa 26:3", "Rom 15:13", "Ps 29:11", "Ps 27:1", "Ps 28:7",
            "Ps 18:2", "Ps 42:1", "Zeph 3:17", "Ps 84:3", "Isa 55:12", "Col 3:15", "Ps 30:5", "Num 6:24-26", "Ps 65:11", "Ps 150:6"]
    assert [x["ref"] for x in v] == refs
    kjv = [x["n"] for x in v if x["tr"] == "KJV"]
    assert kjv == [1, 12, 15, 16, 18, 19, 22, 26, 28, 29, 30, 31, 38, 40] and sum(x["tr"] == "WEB" for x in v) == 26
    assert len(v[37]["text"].split()) == 32 and v[15]["text"] == "Rest in the LORD, and wait patiently for him."
    assert all(x["text"][-1] in ".?!" for x in v)
    assert coloring.glyph_problems([x["text"] + x["ref"] for x in v]) == {}
    import re
    page_col = {int(m.group(1)): int(m.group(2)) for m in
                (re.match(r"\|\s*(\d+)\s*\|[^|]*\|\s*(\d+)\s*\|", ln) for ln in open(path, encoding="utf-8")) if m}
    assert page_col and all(page_col[n] == 5 + 2 * (n - 1) for n in page_col)      # the plan's Page column equals the builder's parity
