import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

DRAFT = r"D:\WKP\Post-Production\writing-room\doom-expose\draft-07-C-doom-narrates.md"
SRC = r"D:\WKP\scratch\doom-voice\source.txt"
OUT = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\Doom Script C - ElevenLabs Paste Text ACCENT.txt"

MAP = {
 "the":"ze","this":"zis","that":"zat","than":"zan","then":"zen","them":"zem","they":"zey",
 "their":"zeir","there":"zere","these":"zese","those":"zose","though":"zough",
 "mother":"mozzer","father":"fazzer","other":"ozzer","others":"ozzers","another":"anozzer",
 "together":"togezzer","rather":"razzer","with":"viz","without":"vithout","away":"avay",
 "that's":"zat's","there's":"zere's","mother's":"mozzer's","father's":"fazzer's","they're":"zey're",
}
PROTECT = {"wakanda's","wonder","winter","wolf","wolf's"}

def cap(src, new):
    return new[0].upper()+new[1:] if src[0].isupper() else new

def respell_tokens(tokens):
    out = []
    for i, t in enumerate(tokens):
        low = t.lower()
        prev = tokens[i-1].lower() if i else ""
        if t.isupper() and len(t) > 1:
            out.append(t); continue
        if low in ("with",):
            out.append("Vith" if t[0].isupper() else "viz"); continue
        if low in MAP:
            out.append(cap(t, MAP[low])); continue
        if low == "wars" and prev == "secret":
            out.append(t); continue
        if low in PROTECT:
            out.append(t); continue
        if low[0] == "w":
            out.append(cap(t, "v"+low[1:])); continue
        out.append(t)
    return out

TOK = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")

def respell_text(s):
    toks = list(TOK.finditer(s))
    new = respell_tokens([m.group(0) for m in toks])
    res, last = [], 0
    for m, n in zip(toks, new):
        res.append(s[last:m.start()]); res.append(n); last = m.end()
    res.append(s[last:])
    return "".join(res)

def respell_with_tags(s):
    parts = re.split(r"(\[[^\]]*\])", s)
    # respell across the whole spoken run so previous-token logic works across tags
    spoken = "".join(p for p in parts if not p.startswith("["))
    # simple: respell each non-tag chunk but keep 'secret' context by passing context
    out, prev_tail = [], ""
    for p in parts:
        if p.startswith("["):
            out.append(p)
        else:
            out.append(respell_text(p))
    return "".join(out)

# ---- draft spoken tokens
d = open(DRAFT, encoding="utf-8").read()
d = re.sub(r"<!--.*?-->", "", d, flags=re.S)
body = d.split("---", 1)[1]
lines = []
for ln in body.splitlines():
    s = ln.strip()
    if not s or s.startswith("###") or s.startswith("[PIC") or s.startswith("[CLIP"):
        continue
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"^DOOM:\s*", "", s)
    lines.append(s)
draft_tokens = TOK.findall(" ".join(lines))
expected = respell_tokens(draft_tokens)

# ---- source
src = open(SRC, encoding="utf-8").read().strip()
chunks = [c.strip() for c in src.split("@@PART@@")]
parts_out = []
for c in chunks:
    paras = [p.strip() for p in c.split("\n\n") if p.strip()]
    parts_out.append("\n\n".join(respell_with_tags(p) for p in paras))

# verify words
all_src = " ".join(chunks)
spoken_only = re.sub(r"\[[^\]]*\]", " ", all_src)
produced_tokens = respell_tokens(TOK.findall(spoken_only))
# compare plain-source tokens to draft tokens (case-insensitive)
a = [t.lower() for t in TOK.findall(spoken_only)]
b = [t.lower() for t in draft_tokens]
print("draft words", len(b), "source words", len(a))
import difflib
sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
bad = [op for op in sm.get_opcodes() if op[0] != "equal"]
for op in bad:
    print("DIFF", op[0], "draft:", b[op[1]:op[2]], "src:", a[op[3]:op[4]])
print("word check", "PASS" if not bad else "FAIL")

N = len(parts_out)
final = ["DOOM VOICE SCRIPT, ACCENT VERSION, paste-only text (spoken words only, no cues)\n"]
for i, p in enumerate(parts_out, 1):
    final.append(f"===== PART {i} of {N} =====\n{p}\n")
text = "\n".join(final)
open(OUT, "w", encoding="utf-8", newline="\n").write(text)
for i, p in enumerate(parts_out, 1):
    print("PART", i, "chars", len(p))
print("total", sum(len(p) for p in parts_out))
# leftover th words and sundry checks
rest = re.sub(r"\[[^\]]*\]", " ", "\n".join(parts_out))
print("remaining th-words:", sorted(set(w for w in re.findall(r"[A-Za-z']*[Tt]h[A-Za-z']*", rest))))
print("remaining w-words:", sorted(set(w for w in re.findall(r"\b[Ww][A-Za-z']*", rest))))
print("em dash:", "\u2014" in text)
