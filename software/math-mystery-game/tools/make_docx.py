"""Builds the delivery .docx and the two itch upload zips.
Run: python tools/make_docx.py   (python-docx needed for the docx only)
The itch copy is read from itch-page-copy.md so the document and the copy cannot drift apart."""
import re
import zipfile
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_BREAK

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(r"D:\WKP Reports\Math Mystery Game\2026-11-27 - Math Mystery Game.docx")
OUT.parent.mkdir(parents=True, exist_ok=True)

# ---- upload zips (itch wants a zip with index.html at the top for browser play) ----
up = ROOT / "dist" / "itch-upload"
up.mkdir(parents=True, exist_ok=True)
for name, src in (("math-mystery-demo.zip", "math-mystery-demo.html"), ("math-mystery-full.zip", "math-mystery-full.html")):
    with zipfile.ZipFile(up / name, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "dist" / src, "index.html")

# ---- parse the approved copy ----
md = (ROOT / "itch-page-copy.md").read_text(encoding="utf-8")
sections = {}
cur = None
for line in md.splitlines():
    m = re.match(r"^## (.+)$", line)
    if m:
        cur = m.group(1).strip()
        sections[cur] = []
    elif cur:
        sections[cur].append(line)
def sec(prefix):
    for k, v in sections.items():
        if k.startswith(prefix):
            return [l for l in v]
    raise KeyError(prefix)
def paras(lines):
    out, buf = [], []
    for l in lines:
        if l.strip() == "":
            if buf:
                out.append(" ".join(buf)); buf = []
        else:
            buf.append(l.strip())
    if buf:
        out.append(" ".join(buf))
    return out

d = Document()
st = d.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(12)

def h(text, lvl=1):
    d.add_heading(text, level=lvl)
def p(text, bold=False):
    para = d.add_paragraph()
    r = para.add_run(text)
    r.bold = bold
    return para
def steps(items):
    for it in items:
        d.add_paragraph(it, style="List Number")
def bullets(items):
    for it in items:
        d.add_paragraph(it, style="List Bullet")
def box(label, text):
    para = d.add_paragraph()
    para.add_run(label + "\n").bold = True
    para.add_run(text)

d.add_heading("Math Mystery: Case Files", 0)
p("Delivery sheet, 2026-11-27. Nothing has been published, uploaded or paid for. You do the upload.")

# ---------------- 1 ----------------
h("1. How to open and play it")
p("Two files are ready in D:\\WKP\\software\\math-mystery-game\\dist\\ :")
bullets([
    "math-mystery-full.html: all three cases.",
    "math-mystery-demo.html: the free demo, Case 1 only.",
])
p("On your computer:", bold=True)
steps([
    "Open File Explorer and go to D:\\WKP\\software\\math-mystery-game\\dist\\ .",
    "Double-click math-mystery-full.html. It opens in your browser. No internet is needed.",
    "Click Open case under The Great Pumpkin Heist, then click Open the case.",
    "Click a clue sheet (the numbered buttons). Read the problem. Tap the number keys, then click Check my answer.",
    "A right answer shows the evidence and stamps CLEARED on suspects. A wrong answer costs 5 points. The Hint button costs 15 points, then 25.",
    "When two suspects are left, an Accuse button appears on them. Click the one you think did it. A wrong accusation costs 40 points.",
    "The win screen shows the score, your detective rank and the story's ending. Click Next case to go on.",
])
p("On a phone:", bold=True)
steps([
    "Send math-mystery-full.html to the phone (email it to yourself or copy it with a cable).",
    "Open it from the phone's Files app and choose a browser (Chrome or Safari) if it asks.",
    "Play the same way. The keypad buttons are large for thumbs.",
])
p("Good to know: your progress is saved inside the browser on that one device. Clearing browser data erases it. The demo file and the full file keep separate saves. The game never connects to the internet.")
p("Tested so far: 53 automated checks pass; a scripted play-through of all three cases ran in headless Edge at phone size and desktop size with screenshots; an independent tester did a security and edge-case pass. NOT tested: a real phone, Safari, Firefox, and no teacher has checked the math. Please play Case 1 once on your phone before you upload.")

# ---------------- 2 ----------------
h("2. The itch.io page text to paste")
p("Passed through the writing room and the slop check (zero hits, no em dashes). The final judgment read is still yours.")
box("Title", paras(sec("Title"))[0])
tag = [l for l in sec("Tagline") if l.strip()]
box("Short description / tagline", tag[0].strip())
box("Full description (paste into the Description box)", "\n\n".join(paras(sec("Page description"))))
htp = [re.sub(r"^\d+\.\s*", "", l.strip()) for l in sec("How to play") if l.strip()]
d.add_paragraph().add_run("How to play (paste under the description)").bold = True
for i, t in enumerate(htp, 1):
    d.add_paragraph(f"{i}. {t}")
pack = [l.strip() for l in sec("What is in the pack") if l.strip()]
box("What is in the pack (paste under How to play)", "\n".join(pack))
box("Privacy note (paste at the bottom)", paras(sec("Privacy"))[0])
box("Genre and type", "Kind of project: HTML. Genre: Educational (secondary: Puzzle).")
tags = [t.strip() for t in sec("Tags")[-3:] if t.strip()][0]
box("Tags (itch takes up to 10)", tags)

# ---------------- 3 ----------------
h("3. Price recommendation")
bullets([
    "Free demo page: $0. It holds Case 1 only and plays in the browser.",
    "Full pack page: $3.00, fixed price, all three cases.",
])
p("Why $3: the earlier research file (research\\app-ideas-2026-11-27.md) put the target at $2 to $3 and cites itch's own page saying a recommended minimum of $2. $3 is a guess at what a parent or teacher will pay for three cases. No sales figure for any comparable game was found, so income is unknown.")
p("What you would keep per $3 sale, using the fee figures in that research file (itch's default 10 percent, plus about 2.9 percent and $0.30 for the payment processor, from itch's payments page, not re-checked today): about $2.31. itch pays out at a $5 minimum, and money is available 7 days after a sale, so the first payout needs 3 sales. Treat these as estimates and read the fee page when you set up payments.")
p("Do not discount yet. Raise to $4 or $5 only after reviews or repeat buyers show up, and add cases as a new pack at a new price.")

# ---------------- 4 ----------------
h("4. Upload steps, click by click")
p("Both zip files are already made for you in D:\\WKP\\software\\math-mystery-game\\dist\\itch-upload\\ : math-mystery-demo.zip and math-mystery-full.zip. Each holds one file named index.html, which is what itch needs for browser play. itch's screens change now and then, so a button label may differ slightly. Where I could not confirm how itch behaves, it says so.")
p("A. Make the account (free).", bold=True)
steps([
    "Open your browser and go to itch.io.",
    "Click Register at the top right.",
    "Enter a username, an email and a password. Use a password you do not use anywhere else. Click Create account.",
    "Open the confirmation email from itch and click the link in it.",
])
p("B. Make the free demo page.", bold=True)
steps([
    "Click your name at the top right, then click Dashboard.",
    "Click Create new project.",
    "Title: paste the title, then add (Free Demo) at the end.",
    "Project URL: leave what itch fills in, or type math-mystery-demo.",
    "Short description or tagline: paste the tagline from section 2.",
    "Classification: choose Games.",
    "Kind of project: choose HTML.",
    "Pricing: choose No payments.",
    "Uploads: click Upload files, pick D:\\WKP\\software\\math-mystery-game\\dist\\itch-upload\\math-mystery-demo.zip, and wait for it to finish.",
    "Under the uploaded file, tick This file will be played in the browser.",
    "Under Embed options, set the viewport size (the form shows suggested numbers, pick the standard or largest one that fits), tick Mobile friendly if you see it, and tick Fullscreen button.",
    "Description: paste the full description, then the How to play, What is in the pack and Privacy text from section 2.",
    "Genre: Educational. Tags: paste the tags one at a time.",
    "Screenshots: click Add screenshots and pick these from D:\\WKP\\software\\math-mystery-game\\screenshots\\demo-desktop\\ : 01-home.png, 02-intro.png, 08-board-after-clue-1.png, 11-win.png.",
    "Cover image: itch shows the size it wants on the form. Use 01-home.png for now, or ask me for one cut to size.",
    "Visibility: choose Draft. Click Save. Click View page and play it once in the browser, on your computer and then on your phone. This is the only way to confirm that browser play works on a phone from itch.",
    "When it works, go back to Edit, set Visibility to Public, and click Save. Publishing is your call.",
])
p("C. Make the full pack page ($3).", bold=True)
steps([
    "Dashboard, then Create new project again.",
    "Title: paste the title exactly as in section 2. URL: math-mystery-full-pack, or what itch suggests.",
    "Short description, Classification Games and Kind of project HTML, the same as the demo.",
    "Pricing: choose Paid, type 3.00 as the price. If itch asks about Pay what you want, leave it off.",
    "Uploads: click Upload files and pick math-mystery-full.zip from the itch-upload folder.",
    "Tick This file will be played in the browser, if you want paying players to play in the browser. I did not confirm that itch allows browser play on a paid page, so check the form. If it does not, do this instead: delete the zip, upload D:\\WKP\\software\\math-mystery-game\\dist\\math-mystery-full.html as a plain file, leave the browser box unticked, and add this line to the top of the description: Download the file, then double-click it to play. It works offline.",
    "Description, Genre, Tags and Screenshots: the same as the demo. Pick screenshots from screenshots\\full-desktop\\ and include 20-lighthouse-board-start.png and 20-train-board-start.png so buyers see the other two cases.",
    "Visibility: choose Draft, click Save, then use the page's own preview to confirm it loads.",
    "To test a purchase without paying, use itch's own tools if the form offers a Restricted or Draft test. I did not confirm how itch handles a test purchase, so read the page before charging anyone.",
])
p("D. Payments (you only need this for the paid page).", bold=True)
steps([
    "Dashboard, then click Payments in the menu on the left or under your settings.",
    "Choose where you want to be paid (PayPal or Stripe, whichever itch offers you). Follow the sign-in screens. Use the account you want the money to go to.",
    "Read the fee numbers it shows and compare them to section 3.",
])
p("E. Link the pages together.", bold=True)
steps([
    "Open the demo page, click Edit, and at the end of the description add a line: Want Cases 2 and 3? Get the full pack: and then paste the link to the full pack page.",
    "Open the full pack page, click Edit, and add a line at the top: Try Case 1 free first: and paste the link to the demo page.",
    "Click Save on each, then set the full pack page to Public when you are happy.",
])
p("F. After it is live.", bold=True)
bullets([
    "Share the demo link where your audience is (your call, I did not write any posts).",
    "Come back in a week and write down the plays, downloads and any sales from the itch Dashboard. Then decide: add Case 4 and 5 as a second pack, wrap it as an Android app (needs a Google fee and tester rules, see the research file), or stop.",
])

d.save(OUT)
print("saved", OUT)
