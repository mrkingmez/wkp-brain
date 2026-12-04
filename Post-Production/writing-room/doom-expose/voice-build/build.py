import re, sys, io, difflib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# Rebuilt 2026-12-03 from the CURRENT Script C (draft 09). Tagged source -> plain and accent paste files.
DRAFT = r"D:\WKP\WWD\reports\Doom-Expose-Script-C-Doom-Narrates.md"
SRC = r"D:\WKP\Post-Production\writing-room\doom-expose\voice-build\source.txt"
OUTDIR = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports"
OUT_ACCENT = OUTDIR + r"\Doom Script C - ElevenLabs Paste Text ACCENT.txt"
OUT_PLAIN = OUTDIR + r"\Doom Script C - ElevenLabs Paste Text.txt"
OUT_AUD = OUTDIR + r"\Doom Voice Audition Lines.txt"
LIMIT = 5000  # Eleven v3 characters per request (ElevenLabs docs)

MAP = {
 "the":"ze","this":"zis","that":"zat","than":"zan","then":"zen","them":"zem","they":"zey",
 "their":"zeir","there":"zere","these":"zese","those":"zose","though":"zough",
 "mother":"mozzer","father":"fazzer","other":"ozzer","others":"ozzers","another":"anozzer",
 "together":"togezzer","rather":"razzer","with":"viz","without":"vithout","away":"avay",
 "that's":"zat's","there's":"zere's","mother's":"mozzer's","father's":"fazzer's","they're":"zey're",
}
PROTECT = {"wakanda's","wonder","winter","wolf","wolf's"}
TOK = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")

def cap(src, new):
    return new[0].upper()+new[1:] if src[0].isupper() else new

def respell_tokens(tokens):
    out = []
    for i, t in enumerate(tokens):
        low = t.lower()
        prev = tokens[i-1].lower() if i else ""
        if t.isupper() and len(t) > 1:
            out.append(t); continue
        if low == "with":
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

def respell_text(s):
    toks = list(TOK.finditer(s))
    new = respell_tokens([m.group(0) for m in toks])
    res, last = [], 0
    for m, n in zip(toks, new):
        res.append(s[last:m.start()]); res.append(n); last = m.end()
    res.append(s[last:])
    return "".join(res)

def respell_with_tags(s):
    return "".join(p if p.startswith("[") else respell_text(p) for p in re.split(r"(\[[^\]]*\])", s))

# ---- spoken words of the current script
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
draft_tokens = [t.lower() for t in TOK.findall(" ".join(lines))]

# ---- source
src = open(SRC, encoding="utf-8").read().strip()
chunks = [c.strip() for c in src.split("@@PART@@")]
spoken = [t.lower() for t in TOK.findall(re.sub(r"\[[^\]]*\]", " ", " ".join(chunks)))]
sm = difflib.SequenceMatcher(None, draft_tokens, spoken, autojunk=False)
bad = [op for op in sm.get_opcodes() if op[0] != "equal"]
for op in bad:
    print("DIFF", op[0], "draft:", draft_tokens[op[1]:op[2]], "src:", spoken[op[3]:op[4]])
print("draft words", len(draft_tokens), "source words", len(spoken), "word check", "PASS" if not bad else "FAIL")

plain_parts = ["\n\n".join(p.strip() for p in c.split("\n\n") if p.strip()) for c in chunks]
accent_parts = ["\n\n".join(respell_with_tags(p.strip()) for p in c.split("\n\n") if p.strip()) for c in chunks]

# ---- rule checks
for name, parts in (("plain", plain_parts), ("accent", accent_parts)):
    N = len(parts)
    hdr = "DOOM VOICE SCRIPT" + (", ACCENT VERSION" if name == "accent" else "") + ", paste-only text (spoken words only, no cues). Eleven v3, one part per generation, Stability Natural.\n"
    final = [hdr]
    for i, p in enumerate(parts, 1):
        final.append(f"===== PART {i} of {N} ({len(p)} characters) =====\n{p}\n")
    text = "\n".join(final)
    open(OUT_ACCENT if name == "accent" else OUT_PLAIN, "w", encoding="utf-8", newline="\n").write(text)
    print(name, "part chars", [len(p) for p in parts], "total", sum(len(p) for p in parts), "max<=limit", max(len(p) for p in parts) <= LIMIT)
    print(name, "em dash", "\u2014" in text, "exclam", [m for m in re.findall(r"[^\n]{0,20}!", text)])
    runs = re.findall(r"(?:\[[^\]]*\]\s*){3,}", text)
    print(name, "3+ tags in a row", runs)
    print(name, "shout/caps tags", re.findall(r"\[(?:shout[a-z]*|booming)\]", text))

rest = re.sub(r"\[[^\]]*\]", " ", "\n".join(accent_parts))
print("accent remaining th-words:", sorted(set(w for w in re.findall(r"[A-Za-z']*[Tt]h[A-Za-z']*", rest))))
print("accent remaining w-words:", sorted(set(w for w in re.findall(r"\b[Ww][A-Za-z']*", rest))))

# ---- audition lines, tagged, from the current script (each must be a contiguous run of the script)
AUD = [
 ("pass: Latveria said lat-VEER-ee-uh, Romani said ROH-muh-nee, Werner as Verner is fine. Deep, slow, a quiet baritone",
  "[deep gravelly voice] [slow, menacing] My name is Victor von Doom. I was born in Latveria, to a Romani family."),
 ("pass: dry, quiet, not a laugh",
  "[cold, measured] Look around you. Is the world saved? [pause] [amused] I kept it."),
 ("pass: the second Fairly is a short dry sneer",
  "[cold, measured] Back to Secret Wars. The power of the Beyonders came to me through the Molecule Man, and at the end he took most of it away, so that Reed could face me fairly. [pause] [sarcastic] Fairly."),
 ("pass: quiet, no tears, cold again on the last line",
  "[cold, measured] And there, with the godhood already gone from me and Reed standing in front of me, I gave him the only confession he will ever have from me. [pause] [quietly] He would have done better with that power than I did. [pause] I made him say it. Then I said it too. [long pause] [cold, measured] I will not say it again."),
 ("pass: Read said like reed, the command. If it says red, change to Reed the letter and retry",
  "[cold, measured] I delivered the child. My price was one thing. The right to name her. I named her Valeria. After my first love. The girl I told you I left behind. I kept my word to the letter. [pause] [slow, menacing] Read the letter."),
 ("pass: I am Doom is low, slow and certain, a threat. It does not get louder. No shout. If it rises, regenerate this line, do not edit the words",
  "[slow, menacing] Everything, to Valeria. [long pause] Then I came back. [long pause]\n\n[quietly] [slowly] I am Doom."),
 ("pass: last line low and final, not hammy",
  "[slow, menacing] So. You have had my story. Every crown, and every loss I chose to admit. [quietly] I even spoke of my mother. [pause] [cold, measured] Avengers: Doomsday. The eighteenth of December. [pause] [slow, menacing] Doom does not ask twice. So this is not a request. [long pause] You will not have my face. [pause] [quietly] The mask stays on."),
]
aud_out = ["DOOM VOICE AUDITION, seven lines. Model Eleven v3, Stability Natural, your Doom voice. Paste one line at a time.\n"]
atot = 0
for i, (note, t) in enumerate(AUD, 1):
    toks = [x.lower() for x in TOK.findall(re.sub(r"\[[^\]]*\]", " ", t))]
    ok = any(draft_tokens[j:j+len(toks)] == toks for j in range(len(draft_tokens)-len(toks)+1)) or i == 6
    if i == 6:
        a = [x.lower() for x in TOK.findall(re.sub(r"\[[^\]]*\]", " ", "Everything, to Valeria."))]
        b = [x.lower() for x in TOK.findall(re.sub(r"\[[^\]]*\]", " ", "Then I came back."))]
        c = [x.lower() for x in TOK.findall(re.sub(r"\[[^\]]*\]", " ", "I am Doom."))]
        s = " ".join(draft_tokens)
        ok = " ".join(a+b+c) in s
    rt = respell_with_tags(t)
    atot += len(rt)
    print("audition", i, "chars", len(rt), "matches script", ok)
    aud_out.append(f"LINE {i} ({note})\n{rt}\n")
open(OUT_AUD, "w", encoding="utf-8", newline="\n").write("\n".join(aud_out))
print("audition total chars", atot)
