"""Scorecard builder. Reads decisions.jsonl, paper-trades.csv and state.json. Sequence follows the devils-advocate ruling:
the Zac-can-act $60 ledger in dollars at F95 first, then buy-and-hold BTC, then the percent views, and the main ledger last,
labeled "not tradeable by Zac". The line 'no edge after costs is an acceptable result' stays on the page."""
import collections
import csv
import datetime as dt
import json
import os

from .data import parse_time


def read_decisions(path):
    out = []
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue
    return out


def read_trades(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
        return list(csv.DictReader(f))


def _f(x, d=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


def level_table(exits, views):
    """Rows (label, n, net_sum, wins, survives) per haircut level. F95 first."""
    rows = []
    keys = ["F95"] + [str(v) for v in views]
    for k in keys:
        nets = []
        for r in exits:
            try:
                nets.append(float(json.loads(r["nets"])[k]))
            except (ValueError, KeyError, TypeError):
                continue
        n = len(nets)
        s = round(sum(nets), 4)
        rows.append((k, n, s, sum(1 for x in nets if x > 0), (n > 0 and s > 0)))
    return rows


def build_scorecard(outdir, cfg, note=None, chash=None):
    dec = read_decisions(os.path.join(outdir, "decisions.jsonl"))
    trades = read_trades(os.path.join(outdir, "paper-trades.csv"))
    if chash:
        dec = [d for d in dec if d.get("config_hash") == chash]
        trades = [t for t in trades if t.get("config_hash") == chash]
    sc, views = cfg["scorecard"], cfg["scorecard"]["haircut_views_bps"]
    passl = str(sc["pass_haircut_bps"])
    lines = ["# Crypto paper watcher scorecard", "",
             "Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.",
             "No edge after costs is an acceptable result. A paper pass does not mean a real pass.",
             "Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result."]
    if note:
        lines += ["", "**" + note + "**"]
    scans = [d for d in dec if d.get("action") == "SCAN"]
    lines += ["", "## Coverage", ""]
    if scans:
        first, last = parse_time(scans[0]["ts_utc"]), parse_time(scans[-1]["ts_utc"])
        span = max((last - first).total_seconds(), 1.0)
        cov = min(100.0, 100.0 * len(scans) * cfg["scan_interval_seconds"] / (span + cfg["scan_interval_seconds"]))
        off = sum(1 for d in dec if d.get("action") == "OFFLINE")
        part = " PARTIAL: under the coverage floor of %s percent." % sc["coverage_floor_pct"] if cov < sc["coverage_floor_pct"] else ""
        lines.append("Scans %d from %s to %s. Watched about %.0f percent of the period. OFFLINE gaps: %d.%s" % (len(scans), scans[0]["ts_utc"], scans[-1]["ts_utc"], cov, off, part))
    else:
        lines.append("No scans yet.")
    exits_by = collections.defaultdict(list)
    for t in trades:
        if t["event"] == "EXIT":
            exits_by[t["ledger"]].append(t)
    names = [L["name"] for L in cfg["ledgers"]]
    seq = sorted(names, key=lambda n: (cfg["ledgers"][names.index(n)]["kind"] == "main", n != "zac_60"))
    for n in seq:
        L = cfg["ledgers"][names.index(n)]
        ex = exits_by.get(n, [])
        lines += ["", "## Ledger %s%s" % (n, "  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)" if L["kind"] == "main" else "  (Zac can act, starting equity %s)" % L["equity"]), ""]
        entries = [t for t in trades if t["event"] == "ENTRY" and t["ledger"] == n]
        rs = [_f(t["r_net"]) for t in ex]
        lines.append("Entries %d, closed %d, average R %.2f, trades over 1.5R lost: %d." % (len(entries), len(ex), (sum(rs) / len(rs)) if rs else 0.0, sum(1 for r in rs if r < -1.5)))
        lines += ["", "| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |", "|---|---|---|---|---|---|"]
        for k, cnt, s, w, sv in level_table(ex, views):
            lab = {"F95": "STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line",
                   passl: "PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4)", "50": "STRESS, not measured", "100": "STRESS, not measured"}.get(k, "")
            lines.append("| %s | %d | %.2f | %d | %s | %s |" % (k, cnt, s, w, "yes" if sv else "no", lab))
    lines += ["", "## Buy and hold BTC over the same days (the first comparison)", ""]
    bh = None
    ok_scans = []
    for s in scans:
        q = (s.get("quotes") or {}).get("BTC-USD") or {}
        if q.get("ok") and q.get("bid") and q.get("ask"):
            ok_scans.append((s["ts_utc"], q["bid"], q["ask"]))
    if len(ok_scans) >= 2:
        h = sc["pass_haircut_bps"] / 1e4
        bh = ok_scans[-1][1] * (1 - h) / (ok_scans[0][2] * (1 + h)) - 1
        lines.append("Buy at the first good ask plus %s bps, sell at the last good bid minus %s bps: %.2f percent (%s to %s)." % (sc["pass_haircut_bps"], sc["pass_haircut_bps"], bh * 100, ok_scans[0][0], ok_scans[-1][0]))
    else:
        lines.append("Not available: fewer than two scans with a good BTC quote.")
    lines += ["", "## Counting", ""]
    counted = [d for d in dec if d.get("counted")]
    lines.append("Counted decisions (score %s or higher, once per setup run): %d. Plumbing check needs 20, an edge claim needs 50 counted trades." % (cfg["counting"]["min_score"], len(counted)))
    acts = collections.Counter(d.get("action") for d in dec)
    lines.append("Decision lines by action: " + ", ".join("%s %d" % (k, v) for k, v in sorted(acts.items())))
    why = collections.Counter(d.get("reason", "").split(":")[0][:60] for d in dec if d.get("action") in ("SKIP", "UNKNOWN", "DROPPED"))
    if why:
        lines.append("Top skip and unknown reasons: " + "; ".join("%s (%d)" % (k, v) for k, v in why.most_common(8)))
    costs = [d["cost_r_f95"] for d in dec if d.get("action") in ("SIGNAL", "SKIP") and d.get("cost_r_f95") is not None]
    if costs:
        lines.append("Cost to risk at F95 on evaluated setups: median %.2f R (a value over 1 R means the documented fee alone exceeds the planned risk)." % sorted(costs)[len(costs) // 2])
    sp = os.path.join(outdir, "state.json")
    if os.path.exists(sp):
        try:
            st = json.load(open(sp, encoding="utf-8"))
            lines += ["", "## Open now", ""]
            for n in seq:
                L = st["ledgers"].get(n, {})
                lines.append("%s: %d open, %d waiting, cash %.2f" % (n, len(L.get("positions", {})), len(L.get("pending", {})), L.get("cash", 0)))
        except (ValueError, OSError):
            pass
    text = "\n".join(lines) + "\n"
    with open(os.path.join(outdir, "scorecard.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return {"counted": len(counted), "trades_closed": {n: len(v) for n, v in exits_by.items()}, "buy_hold": bh, "actions": dict(acts)}
