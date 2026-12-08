"""Overnight gap-down frequencies for the watch list. Definitions: 2026-12-08-gap-study-PREREG.md. Reads cached data only, no network."""
import gzip, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "stocks-1day.json.gz")
ETF = "SPY QQQ IWM DIA XLK XLF XLE XLV".split()
TH = [0.5, 1, 1.5, 2, 3]
DESIGN_MONTHS = {1, 3, 4, 6, 7, 9, 10, 12}
SPANS = {"2022-2025": ("2022-01-01", "2025-12-31", None),
         "2022-2025 design months only": ("2022-01-01", "2025-12-31", DESIGN_MONTHS),
         "2026 Jan-Nov (check)": ("2026-01-01", "2026-11-30", None)}

with gzip.open(DATA, "rt") as f:
    raw = json.load(f)
bars = {s: {b["t"][:10]: b for b in v} for s, v in raw.items()}
cal = sorted(bars["SPY"])
spy_c = [bars["SPY"][d]["c"] for d in cal]
# above[i]: SPY close of day i against its 200-day mean ending day i
above = [None if i < 199 else spy_c[i] > sum(spy_c[i - 199:i + 1]) / 200 for i in range(len(cal))]
gap = {s: [None] + [(b[cal[i]]["o"] / b[cal[i - 1]]["c"] - 1) if cal[i] in b and cal[i - 1] in b else None
                    for i in range(1, len(cal))] for s, b in bars.items()}

def cells(span):
    lo, hi, months = SPANS[span]
    inside = lambda i: lo <= cal[i] <= hi
    ok = lambda i: inside(i) and (months is None or int(cal[i][5:7]) in months)
    singles, windows = [], []
    for s in gap:
        for t in range(1, len(cal)):
            if ok(t) and gap[s][t] is not None:
                singles.append((s, t, above[t - 1], gap[s][t]))
        first = next(i for i in range(len(cal)) if inside(i))
        for e in range(first, len(cal) - 5):
            g = gap[s][e + 1:e + 6]
            # design-month view: a window belongs to the month of its entry (HOLDOUT.md convention)
            if ok(e) and inside(e + 5) and None not in g:
                windows.append((s, e, above[e - 1], min(g), (e - first) % 5 == 0))
    return singles, windows

def row(rows, x, nonoverlap=False):
    hit = [r for r in rows if r[3] < -x / 100]
    # distinct underlying gap events (symbol, day). A hold window repeats one gap up to 5 times, so the 30 rule counts events.
    if rows and len(rows[0]) == 5:
        events = {(r[0], t) for r in hit for t in range(r[1] + 1, r[1] + 6) if gap[r[0]][t] < -x / 100}
    else:
        events = {(r[0], r[1]) for r in hit}
    out = {"n": len(rows), "hits": len(hit), "events": len(events), "dates": len({t for _, t in events}),
           "pct": round(100 * len(hit) / len(rows), 2) if rows and len(events) >= 30 else None}
    if nonoverlap:
        nr = [r for r in rows if r[4]]
        nh = sum(r[3] < -x / 100 for r in nr)
        out.update(no_n=len(nr), no_hits=nh, no_pct=round(100 * nh / len(nr), 2) if nr and nh >= 30 else None)
    return out

GROUPS = {"all 20": lambda s: True, "ETFs (8)": lambda s: s in ETF, "singles (12)": lambda s: s not in ETF}
REG = {"all days": lambda a: True, "SPY above 200d": lambda a: a is True, "SPY at/below 200d": lambda a: a is False}

def fmt(c):
    return "too few (%d gaps)" % c["events"] if c["pct"] is None else "%.2f%% (%d/%d, %d gaps on %d dates)" % (c["pct"], c["hits"], c["n"], c["events"], c["dates"])

lines = ["# Overnight gap-down frequencies, 20 watch-list names", "",
         "Run 2026-12-08. Script: gap_study.py. Definitions: 2026-12-08-gap-study-PREREG.md. IEX daily, split adjusted, NOT dividend adjusted.",
         "Each cell: share (hits / cases, distinct gap events, distinct gap dates). Under 30 distinct gap events = too few.", ""]
for span in SPANS:
    singles, windows = cells(span)
    assert all(r[2] is not None for r in singles + windows)
    for title, rows, win in (("Single overnight opens", singles, False), ("5-session holds with at least one such open", windows, True)):
        lines += ["## %s: %s" % (span, title), "", "| group | regime | n | " + " | ".join(">%s%%" % x for x in TH) + " |",
                  "|---|---|---|" + "---|" * len(TH)]
        for gn, gf in GROUPS.items():
            for rn, rf in REG.items():
                sub = [r for r in rows if gf(r[0]) and rf(r[2])]
                lines.append("| %s | %s | %d | " % (gn, rn, len(sub)) + " | ".join(fmt(row(sub, x)) for x in TH) + " |")
        if win:
            lines += ["", "Non-overlapping check (every 5th entry day, all regimes):", ""]
            for gn, gf in GROUPS.items():
                sub = [r for r in rows if gf(r[0])]
                c = [row(sub, x, True) for x in TH]
                lines.append("- %s (n=%d): " % (gn, c[0]["no_n"]) + ", ".join(
                    ">%s%% %s" % (x, "too few" if v["no_pct"] is None else "%.2f%%" % v["no_pct"]) for x, v in zip(TH, c)))
        lines.append("")

singles, windows = cells("2022-2025")
lines += ["## Per symbol, 2022-2025, all regimes (single opens / 5-session holds, percent; too few = under 30 distinct gap events)", "",
          "| symbol | " + " | ".join(">%s%%" % x for x in TH) + " | worst gap | worst date |", "|---|" + "---|" * (len(TH) + 2)]
for s in gap:
    a = [r for r in singles if r[0] == s]; w = [r for r in windows if r[0] == s]
    f = lambda rows, x: (lambda c: "too few" if c["pct"] is None else "%.1f" % c["pct"])(row(rows, x))
    worst = min(a, key=lambda r: r[3])
    lines.append("| %s | " % s + " | ".join("%s / %s" % (f(a, x), f(w, x)) for x in TH) + " | %.1f%% | %s |" % (100 * worst[3], cal[worst[1]]))
with open(os.path.join(HERE, "2026-12-08-gap-study-tables.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))

# Data checks
print("\nmissing bars vs SPY calendar:", {s: [d for d in cal if d not in bars[s]] for s in bars if len(bars[s]) != len(cal)})
print("regime days 2022-2025 at/below:", sum(1 for i in range(1, len(cal)) if "2022" <= cal[i][:4] <= "2025" and above[i - 1] is False),
      "of", sum(1 for d in cal if "2022" <= d[:4] <= "2025"))
by_year = {}
for i in range(1, len(cal)):
    if "2022" <= cal[i][:4] <= "2026" and above[i - 1] is False:
        by_year[cal[i][:7]] = by_year.get(cal[i][:7], 0) + 1
print("at/below days by month:", by_year)
big = sorted((100 * g, s, cal[i]) for s in gap for i, g in enumerate(gap[s]) if g is not None and abs(g) > 0.15 and cal[i] >= "2022")
print("abs gaps over 15%:", big)
# Possible ex-dividend effect: gaps in the 0.5-1.5% down band in third-month mid/late weeks (description only)
for s in ("XLE", "XLF", "XOM", "SPY"):
    h = [cal[i] for i, g in enumerate(gap[s]) if g is not None and g < -0.005 and "2022" <= cal[i][:4] <= "2025"]
    q = sum(1 for d in h if int(d[5:7]) % 3 == 0 and 14 <= int(d[8:]) <= 26)
    print(s, "gaps >0.5% down:", len(h), "of which in Mar/Jun/Sep/Dec days 14-26:", q)
