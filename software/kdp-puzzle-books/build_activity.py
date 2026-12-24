"""Build a themed activity book: same builder and checker as build_book.py, plus word search themes
and cryptogram lines taken from the book's own config. Existing puzzle books are not touched.

    python build_activity.py configs\\<book>.json [--out FOLDER]

Extra config keys:
  "word_themes": {"Name": "WORD WORD WORD"}           word search lists for this book
  "quotes": [["line", "where it is from"], ...]       cryptogram lines, each used once
  "large_print": {"wordsearch.LIST_FS": 16, ...}        bigger type inside puzzles
"""
import json
import sys

import build_book
from kdp_puzzles import cryptogram, maze, wordlists, wordsearch


def inject(cfg):
    for name, words in cfg.get("word_themes", {}).items():
        wordlists.THEMES[name] = words.split()
        dropped = [w for w in words.split() if w not in wordsearch.clean_theme(words.split())]
        if dropped:
            print(f"NOTE theme {name}: left out by the safety list: {', '.join(dropped)}")
    for key, value in cfg.get("large_print", {}).items():      # e.g. {"wordsearch.LIST_FS": 16}
        module, attr = key.split(".")
        setattr({"wordsearch": wordsearch, "cryptogram": cryptogram, "maze": maze}[module], attr, value)
    if cfg.get("quotes"):
        cryptogram.QUOTES = [(text, ref, "kids") for text, ref in cfg["quotes"]]
    if True:                                                    # never print the same line twice
        original, used = cryptogram.generate, set()
        if cfg.get("quote_exclude"):                         # drop lines by source, e.g. King James
            cryptogram.QUOTES = [q for q in cryptogram.QUOTES if cfg["quote_exclude"] not in q[1]]
        limits = cfg.get("quote_limits", {})                  # {"per_line": 24, "max_lines": 2}

        def once(rng, level):
            if cfg.get("quotes") and len(used) >= len(cryptogram.QUOTES):
                raise cryptogram.PuzzleGenerationError("not enough quotes for the cryptograms asked for")
            p = original(rng, level, used=used, **limits)
            if sum(q[0].upper() == p.solution["text"] for q in cryptogram.QUOTES) != 1:
                raise cryptogram.PuzzleGenerationError("quote lookup failed")
            return p

        cryptogram.generate = once


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cfg_path = next(a for a in argv if a.endswith(".json"))
    with open(cfg_path, encoding="utf-8") as f:
        inject(json.load(f))
    code = build_book.main(argv)
    if code == 0:
        check_repeats(cfg_path, argv)
    return code


def check_repeats(cfg_path, argv):
    import os
    with open(cfg_path, encoding="utf-8") as f:
        name = json.load(f)["name"]
    out = argv[argv.index("--out") + 1] if "--out" in argv else build_book.default_out(name)
    with open(os.path.join(out, "manifest.json"), encoding="utf-8") as f:
        lines = [p["solution"]["text"] for p in json.load(f)["puzzles"] if p["kind"] == "cryptogram"]
    print(f"cryptogram lines: {len(lines)}, repeated: {len(lines) - len(set(lines))}")


if __name__ == "__main__":
    sys.exit(main())
