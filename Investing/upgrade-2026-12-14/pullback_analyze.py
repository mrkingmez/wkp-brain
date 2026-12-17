"""Step 2: trade simulation from the signals, regime tagging, stats. Cached bars only. Output: results.json and a text dump."""
import bisect, datetime as dt, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RS = r"D:\WKP\software\wkt-regime-shadow"
sys.path.insert(0, RS); sys.dont_write_bytecode = True
import yaml
from vendor.stock import engine as eng
from rs import common
ET = common.ET; UTC = common.UTC
cfg = yaml.safe_load(open(os.path.join(RS, "vendor", "stock", "config.yaml"), encoding="utf-8"))
D = r"D:\WKP\Investing\replay\data"
H = common.read_gz(os.path.join(D, "stocks-1hour.json.gz")); DL = common.read_gz(os.path.join(D, "stocks-1day.json.gz"))
bars = {s: eng.filter_session(common.stock_bars(H[s]), cfg)[0] for s in cfg["symbols"]}
S = json.load(open(os.path.join(HERE, "pullback_signals.json")))["signals"]
FH = cfg["fills"]["session_open_fill_hour_et"]; TS = cfg["rules"]["time_stop_sessions"]; RM = cfg["rules"]["reward_multiple"]; AM = cfg["rules"]["atr_stop_multiple"]
# SPY daily regime, past only
spy = sorted(({"d": common.stock_bars([r])[0]["t"].astimezone(ET).date(), "c": r["c"]} for r in DL["SPY"]), key=lambda x: x["d"])
dates = [x["d"] for x in spy]; cl = [x["c"] for x in spy]
def regime(day):
    i = bisect.bisect_left(dates, day)  # bars strictly before day
    if i < 201: return None
    c = cl[i - 1]; s50 = sum(cl[i - 50:i]) / 50; s200 = sum(cl[i - 200:i]) / 200; r20 = c / cl[i - 21] - 1
    b50, b200 = c < s50, c < s200
    if (b50 or b200) and r20 < 0: p = "FALLING"
    elif (not b50) and (not b200) and r20 > 0: p = "RISING"
    else: p = "MIXED"
    sec = "50only" if (b50 and not b200 and r20 < 0) else ("200only" if (b200 and not b50 and r20 < 0) else ("both" if b50 and b200 and r20 < 0 else "none"))
    return p, sec, r20
def bdays(a, b):
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5: n += 1
    return n
def simulate(cbps):
    c = cbps / 1e4
    sigs = sorted(S, key=lambda x: x["t"])
    free_at = {}   # symbol -> datetime when free
    out = []
    for sg in sigs:
        s = sg["sym"]; sb = bars[s]; ts = [b["t"] for b in sb]
        st = common.fromiso(sg["t"]); sd = dt.date.fromisoformat(sg["date"])
        if s in free_at and st < free_at[s]: continue
        k = bisect.bisect_left(ts, st + dt.timedelta(hours=1))
        e = None
        while k < len(sb):
            b = sb[k]; bd = b["t"].astimezone(ET).date()
            if bd > sd and b["t"].astimezone(ET).hour >= FH: e = k; break
            if bdays(sd, bd) > 2: break
            k += 1
        if e is None or bdays(sd, sb[e]["t"].astimezone(ET).date()) > 2: continue
        raw = sb[e]["o"]; fill = raw * (1 + c); stop = fill - AM * sg["atr"]; target = fill + RM * (fill - stop); risk = fill - stop
        days = set(); ex = None
        for b in sb[e:]:
            days.add(b["t"].astimezone(ET).date()); el = len(days) - 1
            if el >= TS and b["t"].astimezone(ET).hour >= FH: ex = (b["o"], "time_stop", b["t"]); break
            if b["l"] <= stop: ex = (min(stop, b["o"]), "stop", b["t"]); break
            if b["h"] >= target: ex = (target, "target", b["t"]); break
        if ex is None: continue
        xf = ex[0] * (1 - c); R = (xf - fill) / risk
        free_at[s] = ex[2] + dt.timedelta(hours=1)
        ed = sb[e]["t"].astimezone(ET).date()
        rg = regime(sd)
        if rg is None: continue
        out.append({"sym": s, "sig": sg["date"], "entry_t": common.iso(sb[e]["t"]), "R": R, "reason": ex[1], "reg": rg[0], "sec": rg[1], "r20": rg[2], "score": sg["score"]})
    return out
def part(tr, name):
    lo, hi = {"design": ("2022-01-03", "2024-12-31"), "heldout": ("2025-01-01", "2026-11-25")}[name]
    return [t for t in tr if lo <= t["sig"] <= hi]
def stats(tr):
    n = len(tr)
    if n == 0: return {"n": 0}
    R = [t["R"] for t in sorted(tr, key=lambda t: t["entry_t"])]
    w = sum(1 for r in R if r > 0); m = sum(R) / n
    sd = (sum((r - m) ** 2 for r in R) / (n - 1)) ** .5 if n > 1 else float("nan")
    cum = pk = dd = 0.0
    for r in R:
        cum += r; pk = max(pk, cum); dd = max(dd, pk - cum)
    p = w / n; z = 1.96; den = 1 + z * z / n
    lo = (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / den
    hi = (p + z * z / (2 * n) + z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / den
    return {"n": n, "win": round(p, 3), "win_ci": [round(lo, 3), round(hi, 3)], "avgR": round(m, 3), "avgR_ci": [round(m - 1.96 * sd / math.sqrt(n), 3), round(m + 1.96 * sd / math.sqrt(n), 3)] if n > 1 else None,
            "netR": round(sum(R), 1), "maxDD_R": round(dd, 1), "stop%": round(sum(1 for t in tr if t["reason"] == "stop") / n, 3), "target%": round(sum(1 for t in tr if t["reason"] == "target") / n, 3), "time%": round(sum(1 for t in tr if t["reason"] == "time_stop") / n, 3)}
def boot_diff(a, b, k=5000, seed=7):
    if len(a) < 2 or len(b) < 2: return None
    rnd = random.Random(seed); ra = [t["R"] for t in a]; rb = [t["R"] for t in b]; d = []
    for _ in range(k):
        d.append(sum(rnd.choices(ra, k=len(ra))) / len(ra) - sum(rnd.choices(rb, k=len(rb))) / len(rb))
    d.sort(); return [round(d[int(.025 * k)], 3), round(d[int(.975 * k)], 3)]
def spy_bh(lo, hi):
    tot = 0.0; byreg = {"FALLING": 0.0, "RISING": 0.0, "MIXED": 0.0}; cnt = {"FALLING": 0, "RISING": 0, "MIXED": 0}
    for i in range(1, len(dates)):
        d = dates[i]
        if not (lo <= d.isoformat() <= hi): continue
        r = cl[i] / cl[i - 1] - 1; tot += r
        g = regime(d)
        if g: byreg[g[0]] += r; cnt[g[0]] += 1
    return {"all_sum_daily_pct": round(tot * 100, 1), "by_regime_sum_daily_pct": {k: round(v * 100, 1) for k, v in byreg.items()}, "days": cnt}
res = {}
for cb in (5, 30):
    tr = simulate(cb); res[cb] = {}
    for pn in ("design", "heldout"):
        p = part(tr, pn); blk = {}
        for g in ("FALLING", "RISING", "MIXED"): blk[g] = stats([t for t in p if t["reg"] == g])
        blk["ALL"] = stats(p)
        blk["diff_fall_minus_rise_ci95"] = boot_diff([t for t in p if t["reg"] == "FALLING"], [t for t in p if t["reg"] == "RISING"])
        for sec in ("50only", "200only", "both"): blk["sec_" + sec] = stats([t for t in p if t["sec"] == sec])
        res[cb][pn] = blk
res["spy"] = {"design": spy_bh("2022-01-03", "2024-12-31"), "heldout": spy_bh("2025-01-01", "2026-11-25")}
res["signals_raw"] = len(S)
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
