#!/usr/bin/env python3
"""Plan CSV for the LOCKED 2026-12-03 cadence (Zac): YouTube one a day Thu to Wed at 6:30 PM ET;
Facebook and Instagram: Thursday ONE clip (evening), Fri to Tue FOUR a day, Wednesday TWO. 23 per platform a week.
Times from WWD\data\post-times.md (LOW to MED confidence). The older build_plan_csv.py (2 a day) is superseded.
  python build_plan_csv_v3.py order.json --copy EP124-approved-copy.json --out plan-input-P....csv
order.json: {"days":[{"date":"YYYY-MM-DD","clips":[curationIds best first],"youtube":"id"}]}
"""
import argparse, csv, json
from datetime import date
FB = {0:["09:30","12:00","15:30","19:00"],1:["09:30","12:00","15:30","19:00"],2:["09:00","15:30"],3:["18:00"],
      4:["09:30","12:00","15:30","19:00"],5:["11:00","14:00","17:00","19:30"],6:["10:00","13:00","17:00","19:30"]}
IG = {0:["09:00","12:00","15:00","18:00"],1:["09:00","12:00","15:00","18:00"],2:["09:00","15:00"],3:["18:00"],
      4:["12:00","15:00","18:00","20:00"],5:["10:00","14:00","18:00","20:00"],6:["10:00","14:00","18:00","20:00"]}
YT = "18:30"
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("order"); ap.add_argument("--copy", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    days = json.load(open(a.order, encoding="utf-8"))["days"]
    titles = {c["id"]: (c.get("youtube", {}).get("title") or c.get("title", "")) for c in json.load(open(a.copy, encoding="utf-8"))["clips"]}
    rows, used = [], set()
    for d in days:
        y, m, dd = map(int, d["date"].split("-")); wd = date(y, m, dd).weekday()
        if len(d["clips"]) != len(FB[wd]):
            raise SystemExit(f"{d['date']}: {len(d['clips'])} clips, cadence wants {len(FB[wd])}")
        for i, cid in enumerate(d["clips"]):
            if cid in used or cid not in titles: raise SystemExit(f"clip {cid} duplicate or no approved copy")
            used.add(cid)
            rows.append([d["date"], FB[wd][i], "facebook", cid, titles[cid]])
            rows.append([d["date"], IG[wd][i], "instagram", cid, titles[cid]])
        rows.append([d["date"], YT, "youtube", d["youtube"], titles[d["youtube"]]])
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["date", "time_et", "platform", "clip_id", "title"]] + rows)
    print(f"{len(rows)} rows, {len(used)} clips. Wrote {a.out}")
if __name__ == "__main__": main()
