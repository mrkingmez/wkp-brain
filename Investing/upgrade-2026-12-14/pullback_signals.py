"""Step 1: find every trend_pullback signal with the watcher's own scoring code (vendored copy). Reads cached bars only. No network.
Run: python -I -B pullback_signals.py   -> pullback_signals.json"""
import datetime as dt, gzip, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RS = r"D:\WKP\software\wkt-regime-shadow"
sys.path.insert(0, RS); sys.dont_write_bytecode = True
import yaml
from vendor.stock import scoring, risk, engine as eng
from rs import common
cfg = yaml.safe_load(open(os.path.join(RS, "vendor", "stock", "config.yaml"), encoding="utf-8"))
live = yaml.safe_load(open(r"D:\WKP\software\wkt-alpaca-watcher\config.yaml", encoding="utf-8"))
# check the vendored copy matches the live config on every number that matters here
for path in ("rules", "scoring", "filters", "fills", "session_bars", "symbols", "bars_lookback_days"):
    assert cfg[path] == live[path], "config differs: " + path
D = r"D:\WKP\Investing\replay\data"
H = common.read_gz(os.path.join(D, "stocks-1hour.json.gz"))
ET, HOUR = common.ET, dt.timedelta(hours=1)
bars = {}
for s in cfg["symbols"]:
    sb, _ = eng.filter_session(common.stock_bars(H[s]), cfg)
    bars[s] = sb
spy = bars[cfg["market_gauge"]]
spy_t = [b["t"] for b in spy]
import bisect
LOOK = dt.timedelta(days=cfg["bars_lookback_days"])
mood_cache = {}
def mood_at(end):
    i = bisect.bisect_right(spy_t, end - HOUR)  # spy bars that started by end-1h (closed by end)
    key = i
    if key not in mood_cache:
        w = spy[max(0, bisect.bisect_left(spy_t, end - LOOK)):i]
        mood_cache[key] = scoring.market_mood(w, cfg, end) if w else None
    return mood_cache[key]
sigs, nev = [], 0
START = dt.datetime(2021, 12, 15, tzinfo=dt.timezone.utc)
for s, sb in bars.items():
    ts = [b["t"] for b in sb]
    for i in range(60, len(sb)):
        b = sb[i]
        if b["t"] < START: continue
        end = b["t"] + HOUR
        # only the last completed bar of the session hour is evaluated as the watcher would; skip gaps > 1 session hour boundary issues by requiring a valid window
        j = bisect.bisect_left(ts, end - LOOK)
        w = sb[j:i + 1]
        if scoring.hard_filters(w, cfg, end): continue
        mood = mood_at(end)
        cand, note = scoring.evaluate(w, mood, cfg)
        nev += 1
        if not cand or cand["setup"] != "trend_pullback": continue
        wd = b["t"].astimezone(ET).strftime("%a")
        if risk.gate_reason(cand["score"], wd, cfg): continue
        sigs.append({"sym": s, "t": common.iso(b["t"]), "date": b["t"].astimezone(ET).date().isoformat(), "score": cand["score"], "atr": cand["atr"], "ref": cand["entry"]})
    print(s, len(sigs), flush=True)
json.dump({"evaluated": nev, "signals": sigs}, open(os.path.join(HERE, "pullback_signals.json"), "w"))
print("evaluated", nev, "signals", len(sigs))
