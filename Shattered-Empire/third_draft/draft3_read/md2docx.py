"""Convert the Draft 3 instructions md (edit card layout) to docx.
Usage: python md2docx.py <in.md> <out.docx>
Headings #, ##, ###; **bold** labels; `code` shown plain; '- ' bullets; '- [ ] Done' -> checkbox line.
"""
import re, sys, docx
from docx.shared import Pt, Inches

src, dst = sys.argv[1], sys.argv[2]
d = docx.Document()
for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.8)
d.styles['Normal'].font.name = 'Calibri'
d.styles['Normal'].font.size = Pt(12)

def add_runs(p, text):
    # split on **bold** and `code`
    parts = re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith('`') and part.endswith('`'):
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            p.add_run(part)

first_h3 = False
lines = open(src, encoding='utf-8').read().split('\n')
table_buf = []
def flush_table():
    rows = [r.strip().strip('|').split('|') for r in table_buf if not re.match(r'^\|[\s:|-]+\|$', r.strip())]
    if rows:
        t = d.add_table(rows=len(rows), cols=len(rows[0]))
        t.style = 'Table Grid'
        for i, r in enumerate(rows):
            for j, c in enumerate(r[:len(rows[0])]):
                cell = t.cell(i, j); cell.text = ''
                add_runs(cell.paragraphs[0], c.strip())
                if i == 0:
                    for run in cell.paragraphs[0].runs: run.bold = True
    table_buf.clear()
for line in lines:
    if line.strip().startswith('|'):
        table_buf.append(line); continue
    if table_buf:
        flush_table()
    if not line.strip():
        continue
    if line.startswith('# '):
        d.add_heading(line[2:], level=1)
    elif line.startswith('## '):
        h = line[3:]
        if h.startswith('Chapter ') or h.startswith('Prologue') or h.startswith('Epilogue'):
            d.add_page_break()
        d.add_heading(h, level=2)
    elif line.startswith('### '):
        d.add_heading(line[4:], level=3)
    elif re.match(r'^- \[ \] ', line) or line.startswith('- ☐'):
        p = d.add_paragraph()
        add_runs(p, '☐ ' + re.sub(r'^- (\[ \]|☐) ', '', line))
    elif line.startswith('- '):
        p = d.add_paragraph(style='List Bullet')
        add_runs(p, line[2:])
    elif re.match(r'^\d+\. ', line):
        p = d.add_paragraph(style='List Number')
        add_runs(p, re.sub(r'^\d+\. ', '', line))
    else:
        p = d.add_paragraph()
        add_runs(p, line)
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
for sec in d.sections:
    fp = sec.footer.paragraphs[0]
    fp.alignment = 1
    fp.add_run('Page ')
    r = fp.add_run()
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tag)
        else:
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        r._r.append(e)
d.save(dst)
print('saved', dst)
