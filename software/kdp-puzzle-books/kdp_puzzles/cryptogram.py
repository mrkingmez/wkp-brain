"""Cryptograms: letter-substitution ciphers of public-domain quotes.

Uniqueness: the cipher is a verified bijection with no letter mapping to itself (derangement), the
quote text is shipped with the generator, and decoding the cipher with the key must reproduce it.
That the ciphertext has only ONE sensible English reading is ensured by length and letter variety
rules (see MIN_LETTERS / MIN_DISTINCT), plus hint letters on easier levels. This is a heuristic proof
for English uniqueness and the report says so.
"""
import string
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B, FONT_M
from .quotes import QUOTES

# level: (tier, hint letters, group by 5 (no word breaks), min letters, min distinct)
LEVEL_DEF = {
    "kids": ("kids", 4, False, 14, 8),
    "easy": ("adult", 3, False, 20, 10),
    "medium": ("adult", 1, False, 30, 12),
    "hard": ("adult", 0, False, 40, 14),
    "expert": ("adult", 0, True, 50, 15),
}
LEVELS = list(LEVEL_DEF)


def letters_of(t):
    return [ch for ch in t.upper() if ch in string.ascii_uppercase]


def make_key(rng):
    abc = list(string.ascii_uppercase)
    for _ in range(1000):
        perm = abc[:]
        rng.shuffle(perm)
        if all(a != b for a, b in zip(abc, perm)):
            return dict(zip(abc, perm))
    raise PuzzleGenerationError("no derangement")


def encode(text, key):
    return "".join(key.get(ch, ch) if ch in string.ascii_uppercase else ch for ch in text.upper())


def decode(cipher, key):
    inv = {v: k for k, v in key.items()}
    return "".join(inv.get(ch, ch) if ch in string.ascii_uppercase else ch for ch in cipher)


ROW_H = 42
CELL_W = 17.0
FS = 13       # letter size; a large print book raises these
HINT_FS = 10


def _words(text, grouped):
    if grouped:
        letters = [ch for ch in text if ch in string.ascii_uppercase]
        return ["".join(letters[i:i + 5]) for i in range(0, len(letters), 5)]
    return text.split(" ")


def _pack(words, per):
    lines, cur = [], []
    for wd in words:
        if cur and sum(len(t) + 1 for t in cur) + len(wd) > per:
            lines.append(cur)
            cur = []
        cur.append(wd)
    if cur:
        lines.append(cur)
    return lines


def line_count(text, grouped, per):
    return len(_pack(_words(text.upper(), grouped), per))


def needed_height(p, w):
    per = max(8, int(w // CELL_W))
    n = line_count(p.solution["text"], p.data["grouped"], per)
    return n * ROW_H + 36


def generate(rng, level, used=None, per_line=30, max_lines=4):
    tier, hints, grouped, min_l, min_d = LEVEL_DEF[level]
    used = used if used is not None else set()
    pool = [q for q in QUOTES if q[2] == tier and q[0] not in used]
    if tier == "adult":
        pool = [q for q in pool if len(letters_of(q[0])) >= min_l and len(set(letters_of(q[0]))) >= min_d]
    grouped_ = LEVEL_DEF[level][2]
    pool = [q for q in pool if line_count(q[0], grouped_, per_line) <= max_lines]
    if not pool:
        # relax: allow reuse across levels but not within a build
        pool = [q for q in QUOTES if q[2] == tier and len(letters_of(q[0])) >= min_l and len(set(letters_of(q[0]))) >= min_d
                and line_count(q[0], grouped_, per_line) <= max_lines]
    if not pool:
        raise PuzzleGenerationError(f"cryptogram {level}: no quote meets length/variety rules")
    text, attrib, _ = rng.choice(pool)
    used.add(text)
    key = make_key(rng)
    cipher = encode(text, key)
    plain_letters = sorted(set(letters_of(text)))
    freq = {}
    for ch in letters_of(text):
        freq[ch] = freq.get(ch, 0) + 1
    hint_plain = sorted(plain_letters, key=lambda ch: (-freq[ch], ch))
    rng.shuffle(hint_plain)
    hint_plain = hint_plain[:hints]
    hint_pairs = sorted((key[ch], ch) for ch in hint_plain)   # (cipher letter, plain letter)
    p = Puzzle("cryptogram", level,
               {"cipher": cipher, "grouped": grouped, "hints": hint_pairs, "attrib_hidden": True},
               {"text": text.upper(), "attrib": attrib, "key": key},
               proof="cipher is a verified bijection (no fixed letters); decode(encode(q)) == q; English-uniqueness is a length/variety heuristic")
    p.verified = verify(p)
    if not p.verified:
        raise PuzzleGenerationError("cryptogram verify failed")
    return p


def verify(p):
    key = p.solution["key"]
    if sorted(key.values()) != list(string.ascii_uppercase) or any(k == v for k, v in key.items()):
        return False
    if decode(p.data["cipher"], key) != p.solution["text"]:
        return False
    return all(decode(ci, key) == pl for ci, pl in p.data["hints"])


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    cipher = d["cipher"]
    plain = p.solution["text"]
    cw = CELL_W
    per = max(8, int(w // cw))
    cw_words = _words(cipher, d["grouped"])
    pw_words = _words(plain, d["grouped"])
    lines = []
    for lc in _pack(list(zip(cw_words, pw_words)), per) if False else []:
        pass
    cur_c, cur_p = [], []
    for a, b in zip(cw_words, pw_words):
        if cur_c and sum(len(t) + 1 for t in cur_c) + len(a) > per:
            lines.append((cur_c, cur_p))
            cur_c, cur_p = [], []
        cur_c.append(a)
        cur_p.append(b)
    if cur_c:
        lines.append((cur_c, cur_p))
    row_h = ROW_H
    top = y + h
    hint_map = dict(d["hints"])
    c.setFillGray(0)
    c.setStrokeGray(0)
    for li, (cs, ps) in enumerate(lines):
        yy = top - 18 - li * row_h
        xx = x
        for cwd, pwd in zip(cs, ps):
            for a, b in zip(cwd, pwd):
                if a in string.ascii_uppercase:
                    c.setFont(FONT_B, FS)
                    c.drawCentredString(xx + cw / 2, yy, a)
                    if solution:
                        c.setFont(FONT_B, FS)
                        c.drawCentredString(xx + cw / 2, yy - 17, b)
                    else:
                        c.setLineWidth(0.7)
                        c.line(xx + 1.5, yy - 19, xx + cw - 1.5, yy - 19)
                        if a in hint_map:
                            c.setFont(FONT, FS)
                            c.drawCentredString(xx + cw / 2, yy - 17, hint_map[a])
                else:
                    c.setFont(FONT_B, FS)
                    c.drawCentredString(xx + cw / 2, yy, a)
                xx += cw
            xx += cw * 0.7
    yb = top - 18 - len(lines) * row_h - 4
    if d["hints"] and not solution:
        c.setFont(FONT, HINT_FS)
        c.drawString(x, yb, "Hint letters: " + ", ".join(f"{a} = {b}" for a, b in d["hints"]))
        yb -= 14
    if solution:
        c.setFont(FONT, max(9, HINT_FS - 2))
        c.drawString(x, yb, "- " + p.solution["attrib"])


HOWTO = {
    "title": "Cryptograms",
    "text": ["A cryptogram is a famous line that has been scrambled. Every letter has been swapped for a different letter, and the same swap is used all through the puzzle (if G stands for T in one place, it stands for T everywhere).",
             "Write your guess for each letter on the line under it. Use clues: one-letter words are usually A or I, E and T are the most common letters, and double letters are often LL, SS, EE or OO.",
             "Easier levels give you hint letters. Expert puzzles have no word breaks: the letters are grouped in fives. The author is named in the answer key."],
}
