"""WKT crypto paper watcher. Paper only. Simulated ledger on live public quotes. No trading code exists in this program.

  python -I run.py --demo                 offline, fictional data, no network, no keys
  python -I run.py --smoke                read-only quote and candle fetch, prints health, writes smoke-preflight.json, NO ledger write
  python -I run.py --counted --loop       counted run (locked until GO-COUNTED.flag exists in the crypto watch folder)
  python -I run.py --counted --scan-once  one counted scan
  python -I run.py --scorecard [--counted|--demo]   rebuild scorecard.md
No keys are needed or read. Calls go through http_gate (GET only, host and path allowlist)."""
import argparse
import datetime as dt
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # python -I drops the script folder from the path, our own code needs it

from wkt_crypto import data, guards, scorecard  # noqa: E402
from wkt_crypto.config import code_sha256, config_hash, load_config  # noqa: E402
from wkt_crypto.engine import Watcher  # noqa: E402
from wkt_crypto.http_gate import Gate  # noqa: E402

WATCH_DIR = r"D:\WKP\Investing\watch-week\crypto"
DEMO_DIR = os.path.join(HERE, "demo-out")


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def make_live_feed(cfg, gate=None):
    kr = {p["id"]: p["kraken"] for p in cfg["pairs"]}
    return data.LiveFeed(gate or Gate(), kr, utcnow)


def smoke(cfg, feed, outdir):
    """Read-only look at the live public feeds. Writes only smoke-preflight.json. Never touches a ledger."""
    now = utcnow()
    res = {"ts_utc": data.iso(now), "config_hash": config_hash(cfg), "pairs": {}}
    try:
        skew = feed.skew_seconds()
    except data.FeedError as e:
        skew = None
        res["skew_error"] = str(e)
    res["skew_seconds"] = skew
    for p in cfg["pairs"]:
        pid, info = p["id"], {}
        try:
            q = feed.quote(pid)
            info["bid"], info["ask"], info["quote_time"] = q["bid"], q["ask"], data.iso(q["ts"])
            info["quote_age_s"] = round((utcnow() - q["ts"]).total_seconds() + (skew or 0), 2)
            info["spread_bps"] = round((q["ask"] - q["bid"]) / ((q["ask"] + q["bid"]) / 2) * 1e4, 3)
        except data.FeedError as e:
            q, info["quote_error"] = None, str(e)
        try:
            cm = feed.cross_mid(pid)
            info["kraken_mid"] = cm
        except data.FeedError as e:
            cm, info["kraken_error"] = None, str(e)
        if q:
            ok, why = data.check_quote(q, now, skew, cm, None, cfg)
            info["quote_healthy"], info["quote_reason"] = ok, why
        try:
            raw = feed.bars(pid, now, cfg["data"]["bars_lookback_hours"])
            info["candles_returned"] = len(raw)
            if raw:
                info["first_bar"], info["last_bar_returned"] = data.iso(raw[0]["t"]), data.iso(raw[-1]["t"])
            bars, why = data.settled_window(raw, now, cfg)
            info["settled_window_ok"] = bars is not None
            info["settled_window_reason"] = why
            info["includes_unfinished_bar"] = bool(raw) and raw[-1]["t"] + data.HOUR > now
        except data.FeedError as e:
            info["bars_error"] = str(e)
        res["pairs"][pid] = info
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "smoke-preflight.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=str)
    return res


def main(argv=None, feed_factory=None, sleep=time.sleep):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--demo", action="store_true")
    g.add_argument("--smoke", action="store_true")
    g.add_argument("--scorecard", action="store_true")
    ap.add_argument("--counted", action="store_true")
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--scan-once", action="store_true")
    ap.add_argument("--config", default=os.path.join(HERE, "config.yaml"))
    a = ap.parse_args(argv)
    cfg = load_config(a.config)
    guards.startup_asserts(cfg, HERE)

    if a.demo:
        from wkt_crypto.demo import run_demo
        import shutil
        if os.path.isdir(DEMO_DIR):
            shutil.rmtree(DEMO_DIR)
        w, totals = run_demo(cfg, DEMO_DIR, root=HERE)
        sc = scorecard.build_scorecard(DEMO_DIR, cfg, note="DEMO: fictional data, not a result.")
        print("demo:", totals, sc)
        print("outputs in", DEMO_DIR)
        return 0

    if a.scorecard:
        if a.counted:
            guards.counted_gate(WATCH_DIR, True)
        d = WATCH_DIR if a.counted else (os.path.join(WATCH_DIR, "test") if os.path.isdir(os.path.join(WATCH_DIR, "test")) else DEMO_DIR)
        scorecard.build_scorecard(d, cfg, chash=config_hash(cfg) if a.counted else None)
        print("done in", d)
        return 0

    if a.smoke:
        feed = (feed_factory or make_live_feed)(cfg)
        res = smoke(cfg, feed, os.path.join(WATCH_DIR, "test"))
        print(json.dumps(res, indent=1, default=str))
        return 0

    if not a.counted:
        print("choose --demo, --smoke, --counted or --scorecard")
        return 2
    guards.counted_gate(WATCH_DIR, True)
    lock = guards.acquire_lock(WATCH_DIR)  # noqa: F841  held until the process ends
    feed = (feed_factory or make_live_feed)(cfg)
    w = Watcher(cfg, WATCH_DIR, "counted", root=HERE)
    if w.recovered:
        print("recovered %d log record(s) left by an interrupted scan (no duplicates written)" % w.recovered, flush=True)
    errors = 0
    while True:
        if w.st.get("ended"):
            print("end rule applied. Nothing more to scan. Change config.yaml (new hash, counts restart) to run again.")
            scorecard.build_scorecard(WATCH_DIR, cfg, chash=w.chash)
            break
        try:
            summ = w.scan(utcnow(), feed)
            errors = 0
            print(utcnow().strftime("%H:%M:%S"), "scan:", json.dumps(summ, default=str), flush=True)
            if utcnow().minute < cfg["scan_interval_seconds"] / 60 and a.loop:   # refresh the scorecard about once an hour
                scorecard.build_scorecard(WATCH_DIR, cfg, chash=w.chash)
        except Exception as e:  # report the TYPE only, never the message (a message could carry a URL)
            errors += 1
            print(utcnow().strftime("%H:%M:%S"), "scan error:", type(e).__name__, flush=True)
            if errors >= 10:
                print("ten scan errors in a row, stopping")
                return 1
        if not a.loop:
            break
        sleep(cfg["scan_interval_seconds"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
