"""Build one whole KDP puzzle book interior from a config file.

    python build_book.py configs\\thistle-and-quill.json
    python build_book.py configs\\tin-whistle.json --out D:\\somewhere

Writes interior.pdf and manifest.json to <repo>\\KDP\\books\\<name>\\ (or --out), then runs the validator.
Exit code 0 only if the build and every validator check pass.
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from kdp_puzzles import book  # noqa: E402
import validator  # noqa: E402


def default_out(name):
    return os.path.join(os.path.dirname(os.path.dirname(HERE)), "KDP", "books", name)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("--out", help="output folder (default <repo>\\KDP\\books\\<name>)")
    ap.add_argument("--no-validate", action="store_true")
    a = ap.parse_args(argv)
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    name_file = os.path.join(HERE, "author.txt")     # one place for the author name, all three books
    if not cfg.get("author") and os.path.exists(name_file):
        with open(name_file, encoding="utf-8-sig") as f:
            cfg["author"] = f.read().strip()
    out = a.out or default_out(cfg["name"])
    t0 = time.time()
    try:
        pdf, man = book.build(cfg, out)
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        print(f"BUILD FAILED: config problem: {type(e).__name__}: {e}")
        return 2
    print(f"built {pdf}: {man['pages']} pages, {len(man['puzzles'])} puzzles, spine {man['spine_in_white']} in "
          f"(white paper), {time.time() - t0:.0f} s")
    if a.no_validate:
        return 0
    rep = validator.validate(pdf, os.path.join(out, "manifest.json"))
    validator.print_report(rep)
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
