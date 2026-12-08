"""Free data for the replay, cached to disk. Alpaca IEX (read-only market data, keys from env, never printed) and Coinbase public candles.
Throttled so the running watchers keep their headroom: about 24 Alpaca requests a minute, 2 Coinbase requests a second."""
import datetime as dt, gzip, json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
SYMS = "SPY QQQ IWM DIA XLK XLF XLE XLV AAPL MSFT NVDA AMZN GOOGL META TSLA JPM XOM UNH COST AMD".split()

def alpaca(tf, start, end, name):
    path = os.path.join(D, name)
    if os.path.exists(path): print("cached", name); return
    k, s = os.environ["APCA_API_KEY_ID"], os.environ["APCA_API_SECRET_KEY"]
    out = {x: [] for x in SYMS}; n = 0
    for sym in SYMS:
        part = os.path.join(D, "part-%s-%s.json.gz" % (tf, sym))
        if os.path.exists(part):
            with gzip.open(part, "rt") as f: out[sym] = json.load(f)
            continue
        tok = None
        while True:
            p = {"symbols": sym, "timeframe": tf, "start": start, "end": end, "feed": "iex", "adjustment": "split", "limit": "10000"}
            if tok: p["page_token"] = tok
            req = urllib.request.Request("https://data.alpaca.markets/v2/stocks/bars?" + urllib.parse.urlencode(p),
                                         headers={"APCA-API-KEY-ID": k, "APCA-API-SECRET-KEY": s})
            for attempt in range(6):
                try:
                    with urllib.request.urlopen(req, timeout=60) as r: d = json.load(r)
                    break
                except Exception as e:
                    print("retry", sym, type(e).__name__, flush=True); time.sleep(15 * (attempt + 1))
            else:
                raise SystemExit("alpaca failed for " + sym)
            n += 1; out[sym] += (d.get("bars") or {}).get(sym, []); tok = d.get("next_page_token")
            time.sleep(2.5)
            if not tok: break
        with gzip.open(part, "wt") as f: json.dump(out[sym], f)
        print(name, sym, len(out[sym]), out[sym][0]["t"] if out[sym] else None, flush=True)
    with gzip.open(path, "wt") as f: json.dump(out, f)
    print(name, "requests", n)

def coinbase(pair, start, end):
    path = os.path.join(D, "cb-%s.json.gz" % pair)
    if os.path.exists(path): print("cached", pair); return
    t, rows, n = start, {}, 0
    step = dt.timedelta(hours=300)
    while t < end:
        u = "https://api.exchange.coinbase.com/products/%s/candles?%s" % (pair, urllib.parse.urlencode(
            {"granularity": 3600, "start": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "end": min(t + step - dt.timedelta(hours=1), end).strftime("%Y-%m-%dT%H:%M:%SZ")}))
        for attempt in range(8):
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "wkt-research/1.0"}), timeout=30) as r: got = json.load(r)
                break
            except Exception as e:
                print("retry", type(e).__name__, getattr(e, "reason", ""), flush=True); time.sleep(10 * (attempt + 1))
        else:
            raise SystemExit("coinbase failed for " + pair)
        for row in got: rows[row[0]] = row
        n += 1; t += step; time.sleep(0.5)
    with gzip.open(path, "wt") as f: json.dump([rows[x] for x in sorted(rows)], f)
    print(pair, len(rows), "requests", n)

if sys.argv[1] == "stocks":
    alpaca("1Day", "2020-10-01T00:00:00Z", "2026-12-01T00:00:00Z", "stocks-1day.json.gz")
    alpaca("1Hour", "2021-11-01T00:00:00Z", "2026-12-01T00:00:00Z", "stocks-1hour.json.gz")
else:
    for p in ("BTC-USD", "ETH-USD", "SOL-USD"):
        coinbase(p, dt.datetime(2021, 11, 1, tzinfo=dt.timezone.utc), dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc))
