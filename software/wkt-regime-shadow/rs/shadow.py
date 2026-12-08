"""Forward shadow run of variant C. Runs once and exits.
State is a first-seen bar cache: a bar, once stored, is never replaced. Every run rebuilds the paper ledgers from the
start time out of that cache, so the same bars always give the same trades and a missed day is simply caught up.
Counts only signals from bars that started at or after the start time. Read-only on data, no orders exist."""
import bisect
import csv
import datetime as dt
import json
import math
import msvcrt
import os

from . import common, detector
from .common import ET, HOUR, UTC, fromiso, iso, read_gz, write_gz
from .crypto_sim import CryptoSim
from .stock_sim import StockSim

BANNER = "Paper shadow, computed after the close from fetched bars. Not evidence for real money. Not part of the go-live checklist."
DESIGN_DOC = r"D:\WKP\Investing\upgrade-2026-12-08\SHADOW-DESIGN.md"
OUT_DEFAULT = r"D:\WKP\Investing\shadow-regime"
FROZEN_DIRS = ("watch-week", "wkt-alpaca-watcher", "wkt-crypto-watcher")


class ShadowError(RuntimeError):
    pass


def check_outdir(outdir):
    parts = os.path.realpath(outdir).lower().replace("/", "\\").split("\\")
    if any(p in parts for p in FROZEN_DIRS):
        raise ShadowError("refusing: the output folder is inside a frozen watcher folder")


def acquire_lock(outdir):
    os.makedirs(outdir, exist_ok=True)
    f = open(os.path.join(outdir, "shadow.lock"), "a+")
    try:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        f.close()
        raise ShadowError("another shadow run holds the lock, not starting")
    return f


def _write(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)


def start_period(outdir, now, chash, code):
    """Write START.flag once. It is never overwritten."""
    check_outdir(outdir)
    os.makedirs(outdir, exist_ok=True)
    flag = os.path.join(outdir, "START.flag")
    if os.path.exists(flag):
        raise ShadowError("START.flag already exists, the start time is not changed")
    rec = {"start_utc": iso(now), "config_hash": chash, "code_sha256": code,
           "design_sha256": common.file_sha256(DESIGN_DOC) if os.path.exists(DESIGN_DOC) else None}
    _write(flag, json.dumps(rec, indent=1))
    return rec


def read_start(outdir, chash, code):
    flag = os.path.join(outdir, "START.flag")
    if not os.path.exists(flag):
        raise ShadowError("no START.flag in %s: run 'run.py --start' once first" % outdir)
    with open(flag, encoding="utf-8") as f:
        rec = json.load(f)
    if rec["config_hash"] != chash or rec["code_sha256"] != code:
        raise ShadowError("config or code changed since the shadow started. Refusing to rewrite its history. "
                          "A person must start a new period in a new folder or move the old START.flag.")
    return rec


# ---------- bar cache (first seen wins)
def merge_rows(old, new, key, close_of):
    """Append only rows newer than the last stored one. A large change in the overlapping row means a split: stop."""
    if not old:
        return sorted(new, key=key)
    last = key(old[-1])
    for r in new:
        if key(r) == last and abs(close_of(r) / close_of(old[-1]) - 1) > 0.2:
            raise ShadowError("stored and fetched price differ by more than 20 percent (split or bad data), a person must look")
    return old + sorted((r for r in new if key(r) > last), key=key)


def _akey(r):
    return fromiso(r["t"])


def check_values(symbol, o, h, l, c, v):
    vals = (o, h, l, c, v)
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in vals) \
            or min(o, h, l, c) <= 0 or h < max(o, c, l) - 1e-9 * h or l > min(o, c, h) + 1e-9 * h or v < 0:
        raise ShadowError("unusable bar values for %s, nothing stored" % symbol)


def check_stock_days(tf, merged, old):
    """Every symbol must have at least one bar on every newly stored day that any symbol has."""
    days = {s: {_akey(r).astimezone(ET).date() for r in v} for s, v in merged.items()}
    seen_from = {s: _akey(old[s][-1]).astimezone(ET).date() for s in merged if old.get(s)}
    first = min(seen_from.values()) if seen_from else max(min(d) for d in days.values())
    every = {d for v in days.values() for d in v if d >= first}
    behind = sorted(s for s, v in days.items() if every - v)
    if behind:
        raise ShadowError("short or holed %s fetch, symbols missing days: %s" % (tf, " ".join(behind)))


def check_crypto_hours(pair, merged, old, now, max_gap_hours):
    new = merged[max(0, len(old) - 1):]
    gap = dt.timedelta(hours=max_gap_hours)
    if now - dt.datetime.fromtimestamp(merged[-1][0], UTC) > gap + HOUR:
        raise ShadowError("short candle fetch for %s, newest candle is too old" % pair)
    if any(b[0] - a[0] > gap.total_seconds() for a, b in zip(new, new[1:])):
        raise ShadowError("holed candle fetch for %s, nothing stored" % pair)


def update_stocks(cache_dir, feed, symbols, now, cfg, anchor=None):
    S = cfg["shadow"]
    settle = dt.timedelta(minutes=S["bar_settle_minutes"])
    out = {}
    for tf, name, days in (("1Hour", "stocks-1hour.json.gz", S["stock_first_hourly_days"]), ("1Day", "stocks-1day.json.gz", S["stock_first_daily_days"])):
        path = os.path.join(cache_dir, name)
        old = read_gz(path) if os.path.exists(path) else {}
        if old and all(old.get(s) for s in symbols):
            start = min(_akey(old[s][-1]) for s in symbols)
        else:
            start = (anchor or now) - dt.timedelta(days=days)     # counted from the start flag, so a late first fetch is the same
        got = feed.alpaca_bars(symbols, tf, start, now - dt.timedelta(minutes=16))
        merged = {}
        for s in symbols:
            rows = got.get(s) or []
            if tf == "1Hour":
                rows = [r for r in rows if _akey(r) + HOUR + settle <= now]
            else:
                rows = [r for r in rows if _akey(r).astimezone(ET).date() < now.astimezone(ET).date()]
            for r in rows:
                check_values(s, r.get("o"), r.get("h"), r.get("l"), r.get("c"), r.get("v"))
            merged[s] = merge_rows(old.get(s) or [], rows, _akey, lambda r: r["c"])
            if not merged[s]:
                raise ShadowError("no %s bars for %s" % (tf, s))
        check_stock_days(tf, merged, old)
        out[path] = merged
    for path, merged in out.items():       # written only after every fetch succeeded
        write_gz(path, merged)


def update_crypto(cache_dir, feed, pairs, now, cfg, anchor=None):
    S = cfg["shadow"]
    settle = dt.timedelta(minutes=S["bar_settle_minutes"])
    out = {}
    for p in pairs:
        path = os.path.join(cache_dir, "cb-%s.json.gz" % p)
        old = read_gz(path) if os.path.exists(path) else []
        start = dt.datetime.fromtimestamp(old[-1][0], UTC) if old else (anchor or now) - dt.timedelta(days=S["crypto_first_hourly_days"])
        rows = [r for r in feed.coinbase_candles(p, start, now) if dt.datetime.fromtimestamp(r[0], UTC) + HOUR + settle <= now]
        for r in rows:
            check_values(p, r[3], r[2], r[1], r[4], r[5])
        merged = merge_rows(old, rows, lambda r: r[0], lambda r: r[4])
        if not merged:
            raise ShadowError("no candles for " + p)
        check_crypto_hours(p, merged, old, now, S["max_crypto_gap_hours"])
        out[path] = merged
    for path, merged in out.items():
        write_gz(path, merged)


def load_cache(cache_dir, market, symbols):
    if market == "stocks":
        h, d = os.path.join(cache_dir, "stocks-1hour.json.gz"), os.path.join(cache_dir, "stocks-1day.json.gz")
        if not (os.path.exists(h) and os.path.exists(d)):
            return None
        return {"hourly": {s: common.stock_bars(v) for s, v in read_gz(h).items()},
                "daily": {s: detector.stock_daily(common.stock_bars(v)) for s, v in read_gz(d).items()}}
    paths = {p: os.path.join(cache_dir, "cb-%s.json.gz" % p) for p in symbols}
    if not all(os.path.exists(v) for v in paths.values()):
        return None
    hourly = {p: common.crypto_bars(read_gz(v)) for p, v in paths.items()}
    return {"hourly": hourly, "daily": {p: detector.utc_daily(v) for p, v in hourly.items()}}


# ---------- person-controlled halts
def stop_intervals(outdir, state, start, now, name):
    found = [os.path.join(outdir, n) for n in os.listdir(outdir) if n.upper().startswith(name.upper())]   # STOP, stop.txt
    iv = state.setdefault("stop_intervals", [])
    if found:
        if not iv or iv[-1][1] is not None:
            floor = max(start, fromiso(state["last_run_utc"])) if state.get("last_run_utc") else start
            since = max(floor, min(now, min(dt.datetime.fromtimestamp(os.path.getmtime(p), UTC) for p in found)))
            iv.append([iso(since), None])
    elif iv and iv[-1][1] is None:
        iv[-1][1] = iso(now)
    return [(fromiso(a), fromiso(b) if b else None) for a, b in iv]


def marker_path(outdir, key):
    return os.path.join(outdir, "HALT-DRAWDOWN-%s.txt" % key)


def cleared_halts(outdir, state, now):
    """A drawdown marker that was written and is now gone was deleted by a person: new trades may resume from now."""
    cleared = state.setdefault("cleared", {})
    for key, m in state.setdefault("markers", {}).items():
        if m.get("active") and not os.path.exists(marker_path(outdir, key)):
            cleared.setdefault(key, []).append(iso(now))
            m["active"] = False
    return {k: [fromiso(x) for x in v] for k, v in cleared.items()}


def record_halts(outdir, state, market, sim):
    for ledger, br in sim.brakes.items():
        key = "%s-%s" % (market, ledger)
        m = state["markers"].setdefault(key, {"count": 0, "active": False})
        if len(br.halts) > m["count"]:
            m.update(count=len(br.halts), active=True)
            _write(marker_path(outdir, key), "Drawdown halt fired %s for the %s paper book. Delete this file to allow new paper trades again.\n"
                   % (br.halts[-1], key))


# ---------- the run
def simulate(market, data, start, now, cfg, scfg, ccfg, stops, cleared):
    mkt = detector.Market(market, data["daily"], cfg)
    allow = lambda t: t >= start
    kw = {"stop_intervals": stops, "cleared_at": {lg: cleared.get("%s-%s" % (market, lg), []) for lg in ("main", "zac")},
          "data_id": "shadow-%s-%s" % (market, iso(now))}
    if market == "stocks":
        sim = StockSim(cfg, scfg, mkt, "C", data["hourly"], allow, **kw)
    else:
        sim = CryptoSim(cfg, ccfg, mkt, "C", data["hourly"], allow, **kw)
    sim.min_signal_bar = start
    sim.run(start, now, close_at_end=False)
    return sim, mkt


def open_rows(sim, market):
    if market == "stocks":
        return list(sim.open_rows.values())
    return [{k: v for k, v in p.items() if k not in ("pair", "fill", "entry_dt", "touched", "fee_in", "h")}
            for bk in sim.books.values() for p in bk["positions"].values()]


TRADE_COLS = ["market", "ledger", "trade_id", "symbol", "setup", "score", "regime", "mult", "qty", "entry_t", "entry_raw", "entry_fill",
              "stop", "target", "risk_usd", "exit_t", "exit_raw", "reason", "gapped", "status", "config_hash"]


def csv_text(rows):
    import io
    b = io.StringIO()
    w = csv.DictWriter(b, fieldnames=TRADE_COLS, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return b.getvalue()


def scorecard(rec, now, chash, sims, mkts, cfg, status):
    from . import report
    lines = [BANNER, "",
             "# Regime shadow scorecard (variant C, paper)", "",
             "This design does NOT repair the XLF overnight gap loss or the 45-hour outage BTC loss.",
             "The held-out set can kill this idea. It very likely cannot confirm it.",
             "It changes which setups are allowed. It does not change exits, and exits are where most trades died.",
             "The shadow assumes the PC outage does not exist for Zac's windows, so it CANNOT reproduce the outage loss.", "",
             "Started %s. Last run %s. Config hash %s." % (rec["start_utc"], iso(now), chash), ""]
    for market in ("stocks", "crypto"):
        lines.append("## " + market)
        if market not in sims:
            lines += ["", "NOT AVAILABLE this run: " + status.get(market, "no data"), ""]
            continue
        sim, mkt = sims[market], mkts[market]
        if status.get(market) != "ok":
            lines += ["", "Data NOT updated this run (%s). Numbers are from cached bars only." % status.get(market)]
        today = now.astimezone(ET).date() if market == "stocks" else now.date()
        r = mkt.regime(today)
        start_day = fromiso(rec["start_utc"]).date()
        days = [b["d"] for b in mkt.series[mkt.gauge_name].bars if b["d"] >= start_day]
        share = report.regime_share(mkt, days) if days else {"days": 0, "share_pct": {}}
        lines += ["", "Regime for %s: %s%s" % (today.isoformat(), r["regime"], " (%s)" % r["checks"] if r["checks"] else ""),
                  "Days per regime since start (%d completed days): %s" % (share["days"], share["share_pct"] or "none yet"), "",
                  "| ledger | cost | closed trades | win % | avg R | closed net % of book | max drawdown % (open included) |", "|---|---|---|---|---|---|---|"]
        start_eq = 100000.0
        for ledger in ("main", "zac"):
            rows = [t for t in sim.closed_rows if t["ledger"] == ledger]
            for lv in report.levels(market, cfg):
                s = report.stats(rows, lv, start_eq)
                few = " (too few to say)" if 0 < s["n"] < cfg["report"]["min_trades_to_say"] else ""
                lines.append("| %s | %s | %d%s | %s | %s | %s | %s |" % (ledger, lv[0], s["n"], few,
                             "n/a" if s["win_rate"] is None else s["win_rate"], "n/a" if s["avg_r"] is None else s["avg_r"], s["net_pct"],
                             report.max_drawdown(sim, ledger, lv, start_eq)))
            if market == "stocks":
                for lv in report.levels(market, cfg):
                    e = report.stats([t for t in rows if t["symbol"] in cfg["report"]["etf_symbols"]], lv, start_eq)
                    lines.append("| %s ETF only | %s | %d | %s | %s | %s | n/a |" % (ledger, lv[0], e["n"], "n/a" if e["win_rate"] is None else e["win_rate"], "n/a" if e["avg_r"] is None else e["avg_r"], e["net_pct"]))
        gauge = [b for b in mkt.series[mkt.gauge_name].bars]
        before = [b["c"] for b in gauge if b["d"] < start_day]
        since = [b["c"] for b in gauge if b["d"] >= start_day]
        if before and since:
            lines += ["", "Buy and hold %s over the same days: %.2f percent (price only). Cash: 0." % (mkt.gauge_name, 100 * (since[-1] / before[-1] - 1))]
        opened = open_rows(sim, market)
        lines += ["", "Open paper positions: %s" % (", ".join("%s %s" % (t["ledger"], t["symbol"]) for t in opened) or "none")]
        for ledger, br in sim.brakes.items():
            b = br.blocked(now)
            if b:
                lines.append("BRAKE on %s ledger: %s" % (ledger, b))
        lines.append("")
    return "\n".join(lines) + "\n"


def publish(outdir, computed, trades, events, regimes):
    """Write the three ledgers. Rows of a market that could not be computed this run are carried over unchanged."""
    def old_lines(name):
        p = os.path.join(outdir, name)
        if not os.path.exists(p):
            return []
        with open(p, encoding="utf-8", newline="") as f:
            return f.read().splitlines()

    def jsonl(name, rows):
        new = [json.dumps(r, sort_keys=True, default=str) for r in rows]
        kept = [x for x in old_lines(name) if x and json.loads(x).get("market") not in computed]
        merged = sorted(kept + new, key=lambda x: json.loads(x).get("market") != "stocks")     # stable: stocks first
        _write(os.path.join(outdir, name), "".join(x + "\n" for x in merged))

    old = old_lines("trades.csv")
    kept = [r for r in csv.DictReader(old) if r.get("market") not in computed] if old else []
    rows = sorted(kept + trades, key=lambda r: r.get("market") != "stocks")
    _write(os.path.join(outdir, "trades.csv"), csv_text(rows))
    jsonl("decisions.jsonl", events)
    jsonl("regimes.jsonl", regimes)


def _why(e):
    return "%s: %s" % (type(e).__name__, e) if type(e).__name__ in ("FeedError", "ShadowError") else type(e).__name__


def run(outdir, feed, now, cfg, scfg, ccfg, chash, code):
    """One run. Returns {market: 'ok' or reason}."""
    check_outdir(outdir)
    lock = acquire_lock(outdir)
    try:
        rec = read_start(outdir, chash, code)
        start = fromiso(rec["start_utc"])
        cache_dir = os.path.join(outdir, "cache")
        os.makedirs(cache_dir, exist_ok=True)
        state_path = os.path.join(outdir, "state.json")
        state = {}
        if os.path.exists(state_path):
            with open(state_path, encoding="utf-8") as f:
                state = json.load(f)        # unreadable state stops the run: nothing is changed
        stops = stop_intervals(outdir, state, start, now, cfg["brakes"]["stop_file_name"])
        cleared = cleared_halts(outdir, state, now)
        symbols = {"stocks": scfg["symbols"], "crypto": [p["id"] for p in ccfg["pairs"]]}
        status, sims, mkts = {}, {}, {}
        for market, update in (("stocks", update_stocks), ("crypto", update_crypto)):
            try:
                update(cache_dir, feed, symbols[market], now, cfg, anchor=start)
                status[market] = "ok"
            except Exception as e:     # a failed market keeps its old cache, the other one still runs
                status[market] = _why(e)
            try:
                data = load_cache(cache_dir, market, symbols[market])
                if data is None:
                    continue
                sims[market], mkts[market] = simulate(market, data, start, now, cfg, scfg, ccfg, stops, cleared)
                record_halts(outdir, state, market, sims[market])
            except Exception as e:
                status[market] = "cached data unreadable or run failed (%s), a person must look" % _why(e)
                sims.pop(market, None)
        trades, events, regimes = [], [], []
        for market, sim in sims.items():
            trades += [dict(t, status="closed", config_hash=chash) for t in sim.closed_rows]
            trades += [dict(t, status="open", config_hash=chash) for t in open_rows(sim, market)]
            evs = sim.out.events if market == "stocks" else sim.events
            events += [dict(e, market=market, config_hash=chash) for e in evs]
            for b in mkts[market].series[mkts[market].gauge_name].bars:
                if b["d"] >= start.date():
                    r = mkts[market].regime(b["d"])
                    regimes.append({"market": market, "day": b["d"].isoformat(), "regime": r["regime"], "checks": r["checks"], "config_hash": chash})
        publish(outdir, set(sims), trades, events, regimes)
        _write(os.path.join(outdir, "scorecard.md"), scorecard(rec, now, chash, sims, mkts, cfg, status))
        state.update(last_run_utc=iso(now), status=status, config_hash=chash)
        _write(state_path, json.dumps(state, indent=1, sort_keys=True))
        with open(os.path.join(outdir, "runs.log"), "a", encoding="utf-8") as f:
            f.write("%s config=%s %s trades=%d\n" % (iso(now), chash, json.dumps(status, sort_keys=True), len(trades)))
        return status
    finally:
        lock.close()
