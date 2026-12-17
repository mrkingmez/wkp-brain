"""Bowl supplement panel for the dashboard (added 2026-12-12). Read-only.
Source of truth for picks = the filled card .xls (green cell = pick). Confidence, market and
reasons come from the Week 14 report table; this morning's news from bowl_notes.json.
Grading: ESPN college scoreboard for dates that have started; otherwise pending.
No invented numbers: anything missing is returned as null / 'no data'."""
import json, re, datetime as dt
from pathlib import Path
import xlrd, requests
import config

CARD = Path(r"D:\WKP Reports\Fantasy Football\2026-12-12 - Sanders_2026_NCAA_Bowl_Supplemental.xls")
REPORT = config.FF_ROOT / "reports" / "Week14-Picks-and-Lineup-and-Bowl-Card-2026-12-09-wed.md"
NOTES = config.DASHBOARD_DIR / "bowl_notes.json"
CACHE = {}

def _norm(s):
    s = re.sub(r"[^a-z0-9 ]", " ", (s or "").lower().replace("&", "and"))
    return " ".join(w for w in s.split() if w not in ("state_",))

def _report_rows():
    out = {}
    try:
        md = REPORT.read_text(encoding="utf-8").split("# College Bowl Card")[1].split("## CFP bracket")[0]
    except Exception:
        return out
    for l in md.splitlines():
        m = re.match(r"\| (\d+) \| [^|]+\| [^|]+\| \*\*[^*]+\*\* \| (\w+) \| ([^|]*)\| ([^|]*)\| (.*) \|$", l)
        if m:
            out[int(m.group(1))] = {"conf": m.group(2), "su": m.group(3).strip(), "market": m.group(4).strip(), "reason": m.group(5).strip()}
    return out

def _fill(wb, s, r, c):
    i = wb.xf_list[s.cell_xf_index(r, c)].background.pattern_colour_index
    return None if i in (64, 65) else wb.colour_map.get(i)

def _scores(date):
    if date in CACHE and (dt.datetime.now().timestamp() - CACHE[date][0]) < 120:
        return CACHE[date][1]
    j = {"events": []}
    for grp in (80, 81):
      try:
        jj = requests.get("https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard",
                         params={"dates": date.strftime("%Y%m%d"), "limit": 300, "groups": grp}, timeout=10).json()
        j["events"] += jj.get("events", [])
      except Exception:
        return None
    g = []
    for ev in j.get("events", []):
        comp = ev["competitions"][0]
        teams = {c["homeAway"]: c for c in comp["competitors"]}
        g.append({"state": ev["status"]["type"]["state"], "names": [_norm(c["team"].get("displayName", "")) for c in comp["competitors"]],
                  "pts": {_norm(c["team"].get("displayName", "")): c.get("score") for c in comp["competitors"]}})
    CACHE[date] = (dt.datetime.now().timestamp(), g)
    return g

def panel():
    if not CARD.exists():
        return {"error": f"filled card not found: {CARD}"}
    wb = xlrd.open_workbook(str(CARD), formatting_info=True)
    s = wb.sheet_by_index(0)
    rep = _report_rows()
    try: notes = json.loads(NOTES.read_text(encoding="utf-8"))
    except Exception: notes = {}
    over = {int(k): v for k, v in notes.get("conf_override", {}).items()}
    games, now = [], dt.datetime.now()
    rec = {"win": 0, "loss": 0, "push": 0, "pending": 0}
    for r in range(3, 48):
        fav, dog, sp = s.cell_value(r, 1).strip(), s.cell_value(r, 3).strip(), s.cell_value(r, 2)
        ff, df = _fill(wb, s, r, 1), _fill(wb, s, r, 3)
        FG = (34, 139, 34)
        pick = "fav" if ff == FG else "dog" if df == FG else None
        when = xlrd.xldate.xldate_as_datetime(s.cell_value(r, 0), wb.datemode)
        n = r - 2
        g = {"n": n, "when": when.strftime("%a %m/%d %I:%M %p"), "fav": fav, "spread": sp, "dog": dog, "bowl": s.cell_value(r, 4),
             "pick_team": fav if pick == "fav" else dog if pick == "dog" else None,
             "pick_line": (f"-{sp}" if pick == "fav" else f"+{sp}") if pick else None, "result": "pending", "score": None}
        g.update({k: rep.get(n, {}).get(k) for k in ("su", "market", "reason")})
        if str(n) in notes.get("reason_override", {}): g["reason"] = notes["reason_override"][str(n)]
        g["conf"] = over.get(n) or rep.get(n, {}).get("conf")
        if when < now and pick:
            sc = _scores(when.date())
            if sc is None: g["result"] = "no data (ESPN unreachable)"
            else:
                m = [x for x in sc if _norm(fav) in x["names"] and _norm(dog) in x["names"]] or \
                    [x for x in sc if any(_norm(fav) in nm or nm in _norm(fav) for nm in x["names"]) and any(_norm(dog) in nm or nm in _norm(dog) for nm in x["names"])]
                if m and m[0]["state"] == "post":
                    p = m[0]["pts"]; fk = next((k for k in p if _norm(fav) in k or k in _norm(fav)), None); dk = next((k for k in p if k != fk), None)
                    try:
                        fp, dp = float(p[fk]), float(p[dk]); g["score"] = f"{fav} {int(fp)}, {dog} {int(dp)}"
                        margin = fp - dp - float(sp)  # favorite covers if > 0
                        g["result"] = "push" if margin == 0 else ("win" if (margin > 0) == (pick == "fav") else "loss")
                    except Exception: g["result"] = "no data (score parse)"
                elif m: g["result"] = "in progress"
                else:
                    try:
                        import espn_client
                        ev = espn_client.cfb_pair_event(fav, dog, f"{when.day} {when.strftime('%B')}")
                    except Exception:
                        ev = None
                    if ev and ev["competitions"][0]["status"]["type"].get("completed"):
                        cs = ev["competitions"][0]["competitors"]
                        fc = next((c for c in cs if _norm(fav) in _norm(c["team"].get("displayName", "")) or _norm(c["team"].get("shortDisplayName", "")) in _norm(fav)), cs[0])
                        dc = next(c for c in cs if c is not fc)
                        fp, dp = float(fc["score"]), float(dc["score"]); g["score"] = f"{fav} {int(fp)}, {dog} {int(dp)}"
                        margin = fp - dp - float(sp)
                        g["result"] = "push" if margin == 0 else ("win" if (margin > 0) == (pick == "fav") else "loss")
                    elif ev: g["result"] = "in progress"
                    else: g["result"] = "no data (game not matched on ESPN)"
        if g["result"] in rec: rec[g["result"]] += 1
        elif g["result"] == "pending" or g["result"] == "in progress": rec["pending"] += 1
        games.append(g)
    c = wb.sheet_by_index(1)
    cfp = {"first_round_winners": [c.cell_value(r_, 2) for r_ in (4, 7, 10, 13)],
           "quarterfinal_winners": [c.cell_value(r_, 4) for r_ in (4, 7, 10, 13)],
           "semifinal_winners": [c.cell_value(6, 6), c.cell_value(11, 6)],
           "champion": c.cell_value(9, 7), "total_points": c.cell_value(11, 7), "code_name": c.cell_value(16, 4)}
    return {"code_name": s.cell_value(1, 2), "card_file": str(CARD), "lock": "Sat 12/12 11:00 AM ET (Celebration Bowl)", "games": games,
            "record_ats": rec, "cfp": cfp, "news": notes.get("news", []), "news_asof": notes.get("asof"),
            "grading_note": "Graded vs the card spread from ESPN final scores. Pending until a game is final. The CFP sheet is graded by hand (straight up, 1 point each, 5 for champion)."}
