"""Trend coin PAPER ledger. Public GET requests only. No keys, no orders."""
import csv, json, os, sys, time, urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "Investing", "trend-ledger")
CB = "https://api.exchange.coinbase.com"
RH = "https://nummus.robinhood.com/currency_pairs/"

def http_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-ledger/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def iso(t):
    return datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M")

def num(x):
    try:
        v = float(x)
        return v if v > 0 else None
    except (TypeError, ValueError):
        return None

def new_state():
    return {"flags": [], "trades": [], "universe": [], "universe_at": 0, "last_run": 0, "notes": []}

def refresh_universe(st, get, now):
    if st["universe"] and now - st["universe_at"] < 86400:
        return
    try:
        rows = get(RH)["results"]
        coins = sorted({r["asset_currency"]["code"] for r in rows if r.get("tradability") == "tradable"
                        and not r.get("display_only") and r.get("symbol", "").endswith("USD")})
        if len(coins) < 10:
            raise ValueError("list too short")
    except Exception as e:
        st["notes"].append(f"{iso(now)} Robinhood list not available ({type(e).__name__}); using list dated "
                           f"{iso(st['universe_at']) if st['universe_at'] else 'NONE'}")
        return
    if st["universe"]:
        for c in sorted(set(coins) - set(st["universe"])):
            st["notes"].append(f"{iso(now)} NEW on Robinhood list: {c}")
    st["universe"], st["universe_at"] = coins, now

def surges(stats, c):
    out = []
    for pid, s in stats.items():
        if not pid.endswith("-USD"):
            continue
        coin = pid[:-4]
        d, m = s.get("stats_24hour") or {}, s.get("stats_30day") or {}
        o, last, hi, vol = (num(d.get(k)) for k in ("open", "last", "high", "volume"))
        if coin in c["exclude"] or not (o and last and hi and vol):
            continue
        chg = (last / o - 1) * 100
        v30 = num(m.get("volume"))
        ratio = vol / (v30 / 30) if v30 else 0
        usd = vol * last
        if usd >= c["record_floor_usd"] and (chg >= c["surge_change_pct"] or
                (chg >= c["surge_alt_change_pct"] and ratio >= c["surge_volume_ratio"])):
            out.append({"coin": coin, "last": last, "high": hi, "chg": chg, "ratio": ratio, "usd": usd})
    return sorted(out, key=lambda x: -x["chg"])

def atr_and_hour(candles, now):
    """candles: [time, low, high, open, close, vol]. Completed hours only."""
    done = sorted(k for k in candles if k[0] + 3600 <= now)[-15:]
    if len(done) < 15 or now - (done[-1][0] + 3600) > 3600 or done[-1][0] - done[0][0] > 16 * 3600:
        return None
    trs = [max(h - l, abs(h - p[4]), abs(l - p[4])) for p, (_, l, h, *_r) in zip(done, done[1:])]
    return sum(trs) / len(trs), (done[-1][4] / done[-1][3] - 1) * 100

def evaluate(s, flag_price, st, get, now, c):
    """Return (reason_not_to_enter or None, bid, ask, stop_pct)."""
    if s["usd"] < c["liquidity_floor_usd"]:
        return f"thin: ${s['usd']:,.0f} 24h volume", None, None, None
    if s["chg"] > c["max_chase_24h_pct"]:
        return f"chase: already up {s['chg']:.0f}% in 24h", None, None, None
    if (s["last"] / flag_price - 1) * 100 > c["max_above_flag_pct"]:
        return "chase: too far above first flag price", None, None, None
    if (1 - s["last"] / s["high"]) * 100 > c["max_below_high_pct"]:
        return "fading: too far under 24h high", None, None, None
    if sum(t["status"] == "OPEN" for t in st["trades"]) >= c["max_open"]:
        return "4 paper trades already open", None, None, None
    t = get(f"{CB}/products/{s['coin']}-USD/ticker")
    bid, ask = num(t.get("bid")), num(t.get("ask"))
    if not bid or not ask or ask < bid:
        return "no usable quote", None, None, None
    spread = (ask - bid) / ((ask + bid) / 2) * 100
    if spread > c["max_spread_pct"]:
        return f"spread {spread:.2f}% too wide", None, None, None
    a = atr_and_hour(get(f"{CB}/products/{s['coin']}-USD/candles?granularity=3600"), now)
    if not a:
        return "hourly bars missing", None, None, None
    atr, hour = a
    if hour > c["max_chase_1h_pct"]:
        return f"chase: up {hour:.0f}% in last hour", None, None, None
    if hour <= 0:
        return "fading: last hour closed down", None, None, None
    stop = min(max(c["atr_mult"] * atr / ask * 100, c["stop_min_pct"]), c["stop_max_pct"])
    return None, bid, ask, stop

def net_result(entry_fill, exit_fill, c):
    fee = c["fee_pct_each_side"] / 100
    qty = c["stake_usd"] * (1 - fee) / entry_fill
    back = qty * exit_fill * (1 - fee)
    return back - c["stake_usd"], (back / c["stake_usd"] - 1) * 100

def check_exit(tr, bid, now, c, gap):
    tr["peak"] = max(tr["peak"], bid)
    tr["last_bid"] = bid
    why = None
    if bid <= tr["stop"]:
        why = "stop"
    elif tr["peak"] >= tr["entry_fill"] * (1 + c["trail_arm_pct"] / 100) and bid <= tr["peak"] * (1 - c["trail_give_pct"] / 100):
        why = f"trailing exit ({c['trail_give_pct']}% off the high)"
    elif now - tr["t_in"] >= c["time_stop_days"] * 86400:
        why = f"time stop {c['time_stop_days']} days"
    if not why:
        return
    fill = bid * (1 - c["slippage_pct_each_side"] / 100)
    usd, pct = net_result(tr["entry_fill"], fill, c)
    tr.update(status="CLOSED", t_out=now, exit_fill=fill, why_out=why + (" (after PC/program gap)" if gap else ""),
              net_usd=round(usd, 2), net_pct=round(pct, 1))

def follow(f, price, now, c):
    age = now - f["t"]
    if age > c["follow_days"] * 86400:
        return
    move = (price / f["price"] - 1) * 100
    f["max_pct"] = round(max(f.get("max_pct", 0), move), 1)
    if f["outcome"] == "WATCHING":
        if age > c["judge_hours"] * 3600:
            f["outcome"] = "FIZZLED"
        elif move >= c["ran_pct"]:
            f["outcome"] = "RAN"
        elif move <= -c["failed_pct"]:
            f["outcome"] = "FAILED"

def run(st, get, now, c, pause=time.sleep):
    def g(url):
        pause(c["pause_seconds"])
        return get(url)
    gap = bool(st["last_run"]) and now - st["last_run"] > c["gap_minutes"] * 60
    if gap:
        st["notes"].append(f"{iso(now)} OFFLINE gap since {iso(st['last_run'])}: surges in that time were not seen")
    refresh_universe(st, g, now)
    stats = g(f"{CB}/products/stats")
    for f in st["flags"]:
        last = num(((stats.get(f["coin"] + "-USD") or {}).get("stats_24hour") or {}).get("last"))
        if last:
            follow(f, last, now, c)
    for tr in st["trades"]:
        if tr["status"] == "OPEN":
            try:
                bid = num(g(f"{CB}/products/{tr['coin']}-USD/ticker").get("bid"))
                if bid:
                    check_exit(tr, bid, now, c, gap)
            except Exception as e:
                st["notes"].append(f"{iso(now)} {tr['coin']} exit check failed ({type(e).__name__})")
    if not st["universe"]:
        st["notes"].append(f"{iso(now)} no coin list, no new entries")
        st["last_run"] = now
        return
    checks = 0
    for s in surges(stats, c):
        coin = s["coin"]
        prior = next((f for f in reversed(st["flags"]) if f["coin"] == coin
                      and now - f["t"] < c["cooldown_hours"] * 3600), None)
        buyable = coin in st["universe"]
        if prior and (prior["entered"] or not buyable or now - prior["t"] > c["recheck_hours"] * 3600):
            continue
        if any(t["coin"] == coin and t["status"] == "OPEN" for t in st["trades"]):
            continue
        reason, bid, ask, stop = "not on Robinhood list", None, None, None
        if buyable:
            if checks >= c["max_new_checks"]:
                reason = "not checked: too many surges at once"
            else:
                checks += 1
                try:
                    reason, bid, ask, stop = evaluate(s, prior["price"] if prior else s["last"], st, g, now, c)
                except Exception as e:
                    reason = f"data error ({type(e).__name__})"
        f = prior
        if not f:
            f = {"coin": coin, "t": now, "price": s["last"], "chg": round(s["chg"], 1), "ratio": round(s["ratio"], 1),
                 "usd": round(s["usd"]), "buyable": buyable, "entered": False, "why_not": reason or "",
                 "outcome": "WATCHING", "max_pct": 0}
            st["flags"].append(f)
        if reason is None:
            fill = ask * (1 + c["slippage_pct_each_side"] / 100)
            f["entered"] = True
            st["trades"].append({"coin": coin, "status": "OPEN", "t_in": now, "entry_fill": fill, "peak": bid, "last_bid": bid,
                "stop": fill * (1 - stop / 100),
                "why_in": f"up {s['chg']:.0f}% in 24h, volume {s['ratio']:.1f}x normal, ${s['usd']:,.0f}, stop -{stop:.0f}%"})
    st["last_run"] = now

def write_csv(path, header, rows):
    try:
        with open(path, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.writer(fh)
            w.writerow(header)
            w.writerows(rows)
    except PermissionError:
        pass  # open in Excel; state.json keeps the record and the next run rewrites it

def px(x):
    return f"{x:.10f}".rstrip("0").rstrip(".") if x else ""

def report(st, out, c):
    write_csv(os.path.join(out, "trades.csv"),
        ["coin", "status", "time_in", "price_in", "why_in", "time_out", "price_out", "why_out", "result_usd_on_10", "result_pct", "stop_price", "high_seen"],
        [[t["coin"], t["status"], iso(t["t_in"]), px(t["entry_fill"]), t["why_in"], iso(t["t_out"]) if "t_out" in t else "",
          px(t.get("exit_fill")), t.get("why_out", ""), t.get("net_usd", ""), t.get("net_pct", ""), px(t["stop"]), px(t["peak"])]
         for t in reversed(st["trades"])])
    write_csv(os.path.join(out, "flags.csv"),
        ["coin", "flagged", "price", "up_24h_pct", "volume_x_normal", "volume_usd", "on_robinhood_list", "entered", "why_not_at_first_look", "outcome_72h", "best_pct_seen_7d"],
        [[f["coin"], iso(f["t"]), px(f["price"]), f["chg"], f["ratio"], f["usd"], "yes" if f["buyable"] else "no",
          "yes" if f["entered"] else "NO", f["why_not"], f["outcome"], f["max_pct"]] for f in reversed(st["flags"])])
    lines = ["TREND COIN PAPER LEDGER (paper only, nothing was bought)", f"Last check: {iso(st['last_run'])}",
             f"Coins on Robinhood list: {len(st['universe'])} (list dated {iso(st['universe_at']) if st['universe_at'] else 'NOT AVAILABLE'})", ""]
    for label, keep in (("Flagged and ENTERED", lambda f: f["entered"]),
                        ("Flagged, on Robinhood, NOT entered", lambda f: f["buyable"] and not f["entered"]),
                        ("Surged but NOT on Robinhood list", lambda f: not f["buyable"])):
        g = [f for f in st["flags"] if keep(f)]
        n = {k: sum(f["outcome"] == k for f in g) for k in ("FAILED", "FIZZLED", "RAN", "WATCHING")}
        lines.append(f"{label}: {len(g)}  (failed {n['FAILED']}, fizzled {n['FIZZLED']}, ran {n['RAN']}, still watching {n['WATCHING']})")
    done = [t for t in st["trades"] if t["status"] == "CLOSED"]
    lines += ["", f"Closed paper trades: {len(done)}  winners {sum(t['net_usd'] > 0 for t in done)}, losers {sum(t['net_usd'] <= 0 for t in done)}",
              f"Total after fees and spread, $10 each: ${sum(t['net_usd'] for t in done):.2f}",
              f"Open now: {', '.join(t['coin'] for t in st['trades'] if t['status'] == 'OPEN') or 'none'}", "", "Recent notes:"] + st["notes"][-10:]
    with open(os.path.join(out, "SUMMARY.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

def main():
    with open(os.path.join(HERE, "config.json")) as fh:
        c = json.load(fh)
    out = os.path.abspath(OUT)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "state.json")
    st = new_state()
    if os.path.exists(path):
        with open(path) as fh:
            st = json.load(fh)  # a damaged file stops the run; history is never overwritten with an empty one
    try:
        run(st, http_get, time.time(), c)
    except Exception as e:
        st["notes"].append(f"{iso(time.time())} run failed: {type(e).__name__}: {str(e)[:100]}")
    st["notes"] = st["notes"][-200:]
    with open(path + ".tmp", "w") as fh:
        json.dump(st, fh)
    os.replace(path + ".tmp", path)
    report(st, out, c)

if __name__ == "__main__":
    main()
