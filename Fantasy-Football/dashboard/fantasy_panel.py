"""Extra dashboard panels (2026-12-12): season pick'em record, IRFL Week 14 lineup status, DFS ledger.
Read-only, files only. Missing data returns {"data": null, "reason": ...}, never a made-up number."""
import csv, json, re, collections
import config
FF = config.FF_ROOT
W14 = FF / "reports" / "Week14-Picks-and-Lineup-and-Bowl-Card-2026-12-09-wed.md"

def pickem():
    p = FF / "tracker" / "predictions.csv"
    if not p.exists(): return {"data": None, "reason": "tracker\\predictions.csv not found"}
    c = collections.defaultdict(lambda: [0, 0, 0])
    for r in csv.DictReader(open(p, encoding="utf-8")):
        res = r["result_ats"]
        if res == "correct": c[r["source"]][0] += 1
        elif res == "incorrect": c[r["source"]][1] += 1
        else: c[r["source"]][2] += 1
    rows = [{"source": k, "correct": v[0], "incorrect": v[1], "ungraded": v[2],
             "pct": round(100 * v[0] / (v[0] + v[1]), 1) if v[0] + v[1] else None} for k, v in c.items()]
    return {"rows": rows, "note": "Against the spread, from tracker\\predictions.csv. Grading of Weeks 10 to 13 was not verified as complete. Past weeks are learning data only. Historical pool rate was about 62 percent."}

def irfl():
    if not W14.exists(): return {"data": None, "reason": "Week 14 report not found"}
    md = W14.read_text(encoding="utf-8")
    swaps = []
    m = re.search(r"## Do this on MFL.*?\n\n(\|.*?)\n\n", md, re.S)
    if m:
        for l in m.group(1).splitlines()[2:]:
            cells = [x.strip().strip("*") for x in l.strip("|").split("|")]
            if len(cells) == 3: swaps.append({"out": cells[0], "why": cells[1], "in": cells[2]})
    lineup = []
    m = re.search(r"## Final lineup \(17\).*?\n\n\| Slot.*?\n\|[-| ]+\n(.*?)\n\n", md, re.S)
    if m:
        for l in m.group(1).splitlines():
            c = [x.strip().strip("*") for x in l.strip("|").split("|")]
            if len(c) >= 5: lineup.append({"slot": c[0], "player": c[1], "team": c[2], "pts": c[3], "status": c[4]})
    sim = re.search(r"Sim total with both swaps: \*\*([\d.]+)\*\* \(10th to 90th percentile (\d+) to (\d+)\)", md)
    return {"report": W14.name, "built": "Thu 12/10 5:15 PM ET (official Thursday reports)", "swaps": swaps, "lineup": lineup,
            "sim": {"mean": sim.group(1), "p10": sim.group(2), "p90": sim.group(3)} if sim else None,
            "note": "Caerellius Lions, Week 14. Lineup is from the last report, not a live MFL pull. Live matchup score: see the Matchup panel (state.json, last poll). Zac sets the lineup on MFL."}

def dfs():
    p = FF / "dfs" / "LEARNING-LEDGER.md"
    if not p.exists(): return {"data": None, "reason": "dfs\\LEARNING-LEDGER.md not found"}
    t = p.read_text(encoding="utf-8")
    m = re.search(r"## 1\. Slate ledger.*?\n\n(\|.*?)\n\n", t, re.S)
    rows = [[x.strip() for x in l.strip("|").split("|")] for l in (m.group(1).splitlines()[2:] if m else [])]
    return {"slates": [{"week": r[0], "contest": r[1], "entries": r[2], "return": r[3], "winning": r[4], "best": r[5]} for r in rows if len(r) > 5],
            "note": "Learning ledger only, fun money. Week 12 onward: no DFS entries logged, so no data."}

def all_():
    return {"pickem": pickem(), "irfl": irfl(), "dfs": dfs()}
