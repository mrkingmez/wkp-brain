"""Check every quoted manuscript string in the Draft 3 cards md against the chapter text.
Cards: '### CH n ITEM n' blocks. Checks LOCATION paragraph numbers and every `FIND exactly:` / `QUOTE:` backtick string.
Usage: python verify_cards.py <cards.md>
Exit 1 if any FIND/QUOTE string is not found in the cited paragraph (or anywhere in the chapter, reported separately).
"""
import re, sys, os
base = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    return (s.replace('[EM DASH]', '\u2014').replace('\u2019', "'").replace('\u2018', "'")
             .replace('\u201c', '"').replace('\u201d', '"').replace('\u2026', '...'))
def load(ch):
    p = os.path.join(base, 'numbered', f'ch_{ch:02d}.txt')
    paras = {}
    for line in open(p, encoding='utf-8'):
        m = re.match(r'\[P(\d+)\] (.*)', line.rstrip('\n'))
        if m: paras[int(m.group(1))] = m.group(2)
    return paras
text = open(sys.argv[1], encoding='utf-8').read()
cards = re.split(r'\n(?=### (?:CH \d+|PROLOGUE|EPILOGUE) ITEM)', text)
bad = 0; checked = 0; moved = 0
cache = {}
for c in cards:
    m = re.match(r'### (CH (\d+)|PROLOGUE|EPILOGUE) ITEM (\d+)', c)
    if not m: continue
    ch = int(m.group(2)) if m.group(2) else (0 if m.group(1) == 'PROLOGUE' else 99)
    item = m.group(3)
    if ch not in cache: cache[ch] = load(ch)
    paras = cache[ch]
    pnums = [int(x) for x in re.findall(r'paragraph (\d+)', c)]
    for q in re.findall(r'\*\*(?:FIND exactly|QUOTE):\*\* `([^`]+)`', c):
        checked += 1
        nq = norm(q)
        hit = [n for n in pnums if n in paras and nq in norm(paras[n])]
        if hit: continue
        anywhere = [n for n, t in paras.items() if nq in norm(t)]
        if anywhere:
            moved += 1
            print(f'CH {ch} ITEM {item}: quote found at P{anywhere} not at cited {pnums}: {q[:70]}')
        else:
            bad += 1
            print(f'CH {ch} ITEM {item}: NOT FOUND in chapter: {q[:90]}')
print(f'checked {checked}, not found {bad}, wrong paragraph {moved}')
sys.exit(1 if bad or moved else 0)
