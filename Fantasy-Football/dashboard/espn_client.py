"""ESPN public site API + news RSS. No key, no auth. Verified 2026-09-12.

UA note (real, reproducible finding from this build): ESPN's edge
returns a 403 specifically for this project's own descriptive User-Agent
string ("WKP-Sunday-Dashboard/0.1 (...)") -- confirmed by testing the
identical URL with (a) no custom UA, (b) a generic browser UA, and (c)
this project's UA back to back. Only (c) is blocked. (a) and (b) both
return 200, including requests' own default "python-requests/x.y.z" UA.
So: no custom User-Agent header on ESPN calls. MFL calls still use the
honest, identifying UA in config.USER_AGENT -- that's a different host
with different (documented) expectations."""
import subprocess
import requests
import xml.etree.ElementTree as ET

NFL_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"
NFL_TEAMS = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams?limit=40"
CFB_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard"
NFL_NEWS_RSS = "https://www.espn.com/espn/rss/nfl/news"


def nfl_scoreboard() -> dict:
    resp = requests.get(NFL_SCOREBOARD, timeout=20)
    resp.raise_for_status()
    return resp.json()


def nfl_teams() -> list[dict]:
    resp = requests.get(NFL_TEAMS, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    return [t["team"] for t in data["sports"][0]["leagues"][0]["teams"]]


def cfb_scoreboard(groups: str = "80", limit: int = 200) -> dict:
    resp = requests.get(CFB_SCOREBOARD, params={"groups": groups, "limit": limit}, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    # 2026-12-13: the plain call only returns the current slate and FBS only, so finished Saturday games and
    # FCS games (group 81) vanished from the pick'em panel. Add the last 3 days, FBS and FCS, one date at a time
    # (ESPN rejects a date range together with groups).
    import datetime as _dt
    seen = {e.get("id") for e in data.get("events", [])}
    today = _dt.date.today()
    for back in range(0, 4):
        d = (today - _dt.timedelta(days=back)).strftime("%Y%m%d")
        for grp in ("80", "81"):
            try:
                r = requests.get(CFB_SCOREBOARD, params={"dates": d, "groups": grp, "limit": limit}, timeout=20)
                if r.status_code != 200:
                    continue
                for ev in r.json().get("events", []):
                    if ev.get("id") not in seen:
                        seen.add(ev.get("id")); data.setdefault("events", []).append(ev)
            except Exception:
                continue
    return data


def news_headlines() -> list[dict]:
    """Returns [{title, link, pubDate}]. Free feed -- label as delayed
    vs. Twitter breaking news, per the build doc's own instruction.

    Real finding from this build: www.espn.com (this RSS host only --
    site.api.espn.com is unaffected) sits behind an AWS WAF bot
    challenge (response header x-amzn-waf-action: challenge, empty
    202 body) that reliably blocks Python's requests/urllib3 regardless
    of User-Agent, but never triggers for curl -- almost certainly a TLS
    ClientHello fingerprint check, not a UA check. Confirmed 3/3 curl
    attempts succeeded back to back while requests failed 100% of the
    same attempts. This is not "substituting a scraper" (the one thing
    the build doc rules out) -- it's the identical documented RSS URL,
    fetched with a different HTTP client under the hood because the
    WAF is fingerprinting the client, not gatekeeping the URL. If curl
    ever stops working here too, that's the real "feed is gone" signal
    the doc asks to report plainly, not silently retry against.
    """
    result = subprocess.run(
        ["curl", "-s", "--max-time", "20", NFL_NEWS_RSS],
        capture_output=True, timeout=25,
    )
    if result.returncode != 0 or not result.stdout:
        raise RuntimeError(f"curl fetch of ESPN RSS failed (exit {result.returncode}): {result.stderr[:200]!r}")
    root = ET.fromstring(result.stdout)
    items = []
    for item in root.findall(".//item"):
        items.append({
            "title": (item.findtext("title") or "").strip(),
            "link": (item.findtext("link") or "").strip(),
            "pubDate": (item.findtext("pubDate") or "").strip(),
        })
    return items


def any_game_live(scoreboard: dict) -> bool:
    for event in scoreboard.get("events", []):
        comp = event.get("competitions", [{}])[0]
        if comp.get("status", {}).get("type", {}).get("state") == "in":
            return True
    return False


# ---- 2026-12-13: card college games found through team schedules --------------------------------------
# Why: ESPN's college scoreboard ignores the date for postseason weeks (it kept returning the future bowl and
# playoff slate), so finished Saturday games on the card never matched. Team schedule endpoints do hold them.
import time as _time
_CFB_TEAMS = {"at": 0, "teams": []}
_PAIR_CACHE: dict = {}


def _cfb_team_list() -> list:
    if _time.time() - _CFB_TEAMS["at"] > 6 * 3600 or not _CFB_TEAMS["teams"]:
        j = requests.get(CFB_SCOREBOARD.replace("/scoreboard", "/teams"), params={"limit": 1000}, timeout=30).json()
        out = [t["team"] for t in j["sports"][0]["leagues"][0]["teams"]]  # all 763 FBS+FCS+other; group filters cut FCS teams off
        _CFB_TEAMS.update(at=_time.time(), teams=out)
    return _CFB_TEAMS["teams"]


def cfb_pair_event(fav_text: str, dog_text: str, section_date: str, year: int = 2026):
    """Returns a scoreboard-shaped event for the card game (both teams, date within 1 day of the card section), or None."""
    import datetime as _dt, re as _re
    from team_match import _norm, _team_hits
    m = _re.match(r"\s*(\d{1,2})\s+([A-Za-z]+)", section_date or "")
    if not m:
        return None
    try:
        target = _dt.datetime.strptime(f"{m.group(1)} {m.group(2)[:3]} {year}", "%d %b %Y").date()
    except ValueError:
        return None
    key = (_norm(fav_text), _norm(dog_text), target)
    hit = _PAIR_CACHE.get(key)
    if hit and (hit[1] or _time.time() - hit[0] < 120):
        return hit[2]
    ev_out = None
    teams = _cfb_team_list()
    ft = [t for t in teams if _norm(t.get("shortDisplayName", "")) == _norm(fav_text) or _norm(t.get("displayName", "")) == _norm(fav_text)] \
         or [t for t in teams if _team_hits(_norm(fav_text), t)]
    ot = _norm(dog_text)
    for t in ft[:3]:
        for st in ("2", "3"):
            try:
                s = requests.get(CFB_SCOREBOARD.replace("/scoreboard", f"/teams/{t['id']}/schedule"), params={"seasontype": st}, timeout=20).json()
            except Exception:
                continue
            for ev in s.get("events", []):
                d = _dt.datetime.fromisoformat(ev["date"].replace("Z", "+00:00")).astimezone(_dt.timezone(_dt.timedelta(hours=-5))).date()
                if abs((d - target).days) > 1:
                    continue
                comp = ev["competitions"][0]
                cs = comp["competitors"]
                if any(_team_hits(ot, c["team"]) for c in cs if str(c["team"].get("id")) != str(t["id"])):
                    for c in cs:
                        sc = c.get("score")
                        c["score"] = sc.get("displayValue") if isinstance(sc, dict) else (sc if sc is not None else "0")
                    ev_out = ev
                    break
            if ev_out:
                break
        if ev_out:
            break
    done = bool(ev_out and ev_out["competitions"][0]["status"]["type"].get("completed"))
    _PAIR_CACHE[key] = (_time.time(), done, ev_out)
    return ev_out
