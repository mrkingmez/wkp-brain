"""Build the site into site/ from copy/pages.md, copy/rooms.md, ventures.json and prices.json.
Plain Python, no installs.  Run:  python build.py
Preview with every room on (writes to scratch, never touches site/):  python build.py --preview-all
Rooms: ventures.json, set "enabled" true or false. A room that is off is not built anywhere.
Prices: prices.json. An empty value leaves the price line off the page.
"""
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).parent
PREVIEW_ALL = "--preview-all" in sys.argv
SITE = Path("D:/WKP/scratch/wkp-preview-all") if PREVIEW_ALL else ROOT / "site"
EMAIL = "zac@warriorkingproductions.com"
DOMAIN = "https://warriorkingproductions.com/"
ROOM_IDS = ("frostcast", "books", "latest")

prices = json.loads((ROOT / "prices.json").read_text(encoding="utf-8"))
ventures = json.loads((ROOT / "ventures.json").read_text(encoding="utf-8"))
rooms = [r for r in ventures["rooms"] if r["enabled"] or PREVIEW_ALL]
room_ids_on = {r["id"] for r in rooms}


def esc(t):
    return html.escape(t, quote=True)


def inline(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')


def body_html(lines, first_h2_class=""):
    out, mode = [], None

    def close():
        nonlocal mode
        if mode:
            out.append(f"</{mode}>")
            mode = None

    for l in lines:
        s = l.strip()
        m = re.fullmatch(r"\{\{price:(\w+)\}\}", s)
        if m:
            close()
            v = prices.get(m.group(1), "").strip()
            if v:
                out.append(f'<p class="stub">{esc(v)}</p>')
            continue
        if s.startswith("CTA:"):
            close()
            out.append(f'<p><a class="btn" href="mailto:{EMAIL}">{esc(s[4:].strip())}</a></p>')
            continue
        if s.startswith("### "):
            close(); out.append(f"<h3>{inline(s[4:])}</h3>"); continue
        if s.startswith("## "):
            close(); out.append(f"<h2>{inline(s[3:])}</h2>"); continue
        m2 = re.match(r"^\d+\. (.*)", s)
        if m2:
            if mode == "ul": close()
            if not mode: out.append("<ol>"); mode = "ol"
            out.append(f"<li>{inline(m2.group(1))}</li>"); continue
        if s.startswith("- "):
            if mode == "ol": close()
            if not mode: out.append("<ul>"); mode = "ul"
            out.append(f"<li>{inline(s[2:])}</li>"); continue
        close()
        if s:
            out.append(f"<p>{inline(s)}</p>")
    close()
    return "\n".join(out)


def sections(lines):
    """Split body lines into [(heading or None, [lines])] at '## '."""
    out, cur = [], [None, []]
    for l in lines:
        if l.startswith("## "):
            if cur[0] is not None or any(x.strip() for x in cur[1]):
                out.append(tuple(cur))
            cur = [l[3:].strip(), []]
        else:
            cur[1].append(l)
    if cur[0] is not None or any(x.strip() for x in cur[1]):
        out.append(tuple(cur))
    return out


def parse(path):
    pages, cur = {}, None
    for l in path.read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"=== (\w+) ===", l.strip())
        if m:
            cur = pages.setdefault(m.group(1), {"body": []})
            continue
        if cur is None:
            continue
        for k in ("TITLE", "DESCRIPTION", "H1", "LEAD", "DOOR", "MENU"):
            if l.startswith(k + ":"):
                cur[k] = l.split(":", 1)[1].strip()
                break
        else:
            cur["body"].append(l)
    return pages


pages = parse(ROOT / "copy" / "pages.md")
room_copy = parse(ROOT / "copy" / "rooms.md")

FILES = {"home": "index.html", "services": "services.html", "factory": "factory.html",
         "about": "about.html", "contact": "contact.html"}
for rid in ROOM_IDS:
    FILES[rid] = f"{rid}.html"


def nav_items(current):
    items = [("home", "Home"), ("services", "Services")]
    if rooms:
        items.append(("factory", "The Factory"))
    items += [("about", "About"), ("contact", "Contact")]
    return "".join(
        f'<li><a href="{FILES[k]}"{" aria-current=\"page\"" if k == current else ""}>{label}</a></li>'
        for k, label in items)


def shell(key, p, main_html, hero=False):
    t = esc(p["TITLE"])
    d = esc(p["DESCRIPTION"])
    fname = FILES[key]
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService",
                     "name": "Warrior King Productions", "url": DOMAIN, "email": EMAIL,
                     "areaServed": "Augusta, Georgia", "description": p["DESCRIPTION"]})
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0a0a0d">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{DOMAIN}{'' if fname == 'index.html' else fname}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:image" content="{DOMAIN}img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preload" href="fonts/Cinzel-VF.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body class="{'home' if hero else 'inner'}">
<a class="skip" href="#main">Skip to content</a>
<header class="site">
<a class="brand" href="index.html"><img src="img/wkp-aperture.webp" alt="" width="40" height="40"><span>Warrior King Productions</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{nav_items(key)}</ul></nav>
</header>
<main id="main">
{main_html}
</main>
<footer class="site">
<p class="foot-name">Warrior King Productions</p>
<p>Veteran-owned. Grovetown, Georgia, in the Augusta area.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</footer>
<script src="js/site.js" defer></script>
</body>
</html>
"""


def door_rows():
    rows = []
    for r in rooms:
        c = room_copy.get(r["id"], {})
        rows.append(f'<li><a class="door" href="{FILES[r["id"]]}"><span class="door-name">{esc(r["menu"])}</span>'
                    f'<span class="door-line">{esc(c.get("DOOR", ""))}</span><span class="door-go" aria-hidden="true">Enter</span></a></li>')
    return "\n".join(rows)


def build_home():
    p = pages["home"]
    secs = sections(p["body"])
    hero = f"""<section class="arrival" aria-labelledby="h1">
<div class="gates" aria-hidden="true"><span></span><span></span></div>
<div class="arrival-grid wrap">
<div class="arrival-copy">
<p class="wordmark">Warrior King <span>Productions</span></p>
<h1 id="h1">{esc(p["H1"])}</h1>
<p class="lead">{inline(p.get("LEAD", ""))}</p>
<p class="actions"><a class="btn" href="mailto:{EMAIL}">Email Zac</a><a class="btn ghost" href="services.html">See services</a></p>
</div>
<div class="ticket-wrap">
<div class="ticket" role="img" aria-label="A white sword set in dark rock, wearing a gold crown of thorns, in front of snowy mountains">
<img src="img/sword-crown.webp" alt="" width="960" height="422">
</div>
<img class="seal" src="img/wkp-aperture.webp" alt="" width="640" height="640">
</div>
</div>
</section>"""
    parts = [hero]
    for i, (h, lines) in enumerate(secs):
        side = "left" if i % 2 == 0 else "right"
        parts.append(f'<section class="band band-{side}"><div class="wrap">'
                     f'{"<h2>" + inline(h) + "</h2>" if h else ""}<div class="prose">{body_html(lines)}</div></div></section>')
        if i == 0 and rooms:
            parts.append(f'<section class="band doors" id="factory"><div class="wrap"><h2>{esc(pages.get("factory", {}).get("H1", "The Factory"))}</h2>'
                         f'<p class="doors-intro">{inline(pages.get("factory", {}).get("LEAD", ""))}</p><ul class="door-list">{door_rows()}</ul></div></section>')
    return shell("home", p, "\n".join(parts), hero=True)


def build_simple(key):
    p = pages[key]
    main = f'<section class="page-head"><div class="wrap"><h1>{esc(p["H1"])}</h1></div></section>'
    secs = sections(p["body"])
    main += '<div class="wrap prose-page">' + body_html(p["body"]) + "</div>"
    return shell(key, p, main)


def build_factory():
    p = pages["factory"]
    main = (f'<section class="page-head"><div class="wrap"><h1>{esc(p["H1"])}</h1><p class="lead">{inline(p.get("LEAD", ""))}</p></div></section>'
            f'<div class="wrap"><ul class="door-list">{door_rows()}</ul>'
            f'<div class="prose-page">{body_html(p["body"])}</div></div>')
    return shell("factory", p, main)


def ep_list(items):
    if not items:
        return ""
    first = items[0]
    li = "".join(
        f'<li><a class="ep" href="https://www.youtube.com/watch?v={esc(i["youtube_id"])}" rel="noopener">'
        f'<span class="ep-no">EP {i["ep"]}</span><span class="ep-title">{esc(i["title"])}</span>'
        f'<span class="ep-date">{esc(i["date"])}</span></a></li>' for i in items)
    player = (f'<div class="player" data-yt="{esc(first["youtube_id"])}" data-title="{esc(first["title"])}">'
              f'<button type="button" class="play">Play the latest listed episode here</button>'
              f'<p class="player-note">Playing loads YouTube. Nothing loads from YouTube until you press play.</p></div>')
    return player + f'<ol class="eps" reversed>{li}</ol>'


def build_room(r):
    c = room_copy[r["id"]]
    p = {"TITLE": c["TITLE"], "DESCRIPTION": c["DESCRIPTION"]}
    extra = ""
    if r["id"] == "frostcast":
        extra = ep_list(r["items"])
    elif r["items"]:
        li = "".join(
            f'<li>{"<a href=" + chr(34) + esc(i["url"]) + chr(34) + " rel=" + chr(34) + "noopener" + chr(34) + ">" if i.get("url") else ""}'
            f'<strong>{esc(i["title"])}</strong>{"</a>" if i.get("url") else ""}'
            f'{"<span>" + esc(i["blurb"]) + "</span>" if i.get("blurb") else ""}</li>' for i in r["items"])
        extra = f'<ul class="shelf">{li}</ul>'
    links = "".join(f'<li><a href="{esc(l["url"])}" rel="noopener">{esc(l["label"])}</a></li>' for l in r.get("links", []))
    main = (f'<section class="page-head"><div class="wrap"><h1>{esc(c["H1"])}</h1><p class="lead">{inline(c.get("LEAD", ""))}</p></div></section>'
            f'<div class="wrap"><div class="prose-page">{body_html(c["body"])}</div>{extra}'
            f'{"<ul class=links>" + links + "</ul>" if links else ""}'
            f'<p><a class="btn ghost" href="factory.html">Back to the factory</a></p></div>')
    return shell(r["id"], p, main)


def write(name, text):
    (SITE / name).write_text(text, encoding="utf-8")
    print("built", name)


if PREVIEW_ALL:
    if SITE.exists():
        shutil.rmtree(SITE)
    shutil.copytree(ROOT / "site", SITE, ignore=shutil.ignore_patterns("*.html"))
SITE.mkdir(parents=True, exist_ok=True)

for k in ("home", "services", "about", "contact"):
    if k not in pages:
        sys.exit(f"missing {k} in copy/pages.md")
if rooms and "factory" not in pages:
    sys.exit("missing factory in copy/pages.md")

write("index.html", build_home())
write("services.html", build_simple("services"))
write("about.html", build_simple("about"))
write("contact.html", build_simple("contact"))
if rooms:
    write("factory.html", build_factory())
for rid in ROOM_IDS:
    f = SITE / FILES[rid]
    if rid in room_ids_on:
        write(FILES[rid], build_room(next(r for r in rooms if r["id"] == rid)))
    elif f.exists():
        f.unlink()
        print("removed (room off)", FILES[rid])
if not rooms and (SITE / "factory.html").exists():
    (SITE / "factory.html").unlink()

urls = ["", "services.html"] + (["factory.html"] if rooms else []) + \
       [FILES[r["id"]] for r in rooms] + ["about.html", "contact.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"<url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
(SITE / "sitemap.xml").write_text(sm, encoding="utf-8")
print("sitemap:", len(urls), "urls")
