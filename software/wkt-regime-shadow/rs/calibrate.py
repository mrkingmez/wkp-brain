"""Calibration only, never scored (amendment 14): replay variant A over 2026-12-01 to 2026-12-07 and set it beside
the frozen watchers' real paper trades (a one-time COPY in scratch)."""
import csv
import datetime as dt
import os

from . import common, detector
from .common import ET, UTC, fromiso, iso
from .crypto_sim import CryptoSim
from .stock_sim import StockSim

SCRATCH = r"D:\WKP\scratch\regime-shadow"
STOCK_START = dt.datetime(2026, 12, 1, 14, 20, tzinfo=UTC)      # first counted start, watch-week config-history
CRYPTO_START = dt.datetime(2026, 12, 1, 14, 30, tzinfo=UTC)
STOCK_END = dt.datetime(2026, 12, 8, 0, 0, tzinfo=UTC)
CRYPTO_END = dt.datetime(2026, 12, 8, 0, 0, tzinfo=UTC)


def pull(data_dir, feed, symbols, pairs):
    """Small read-only pull for the calibration days (raw prices, as the live watcher asks for)."""
    d = os.path.join(data_dir, "calib")
    os.makedirs(d, exist_ok=True)
    end = dt.datetime.now(UTC) - dt.timedelta(minutes=20)
    got = feed.alpaca_bars(symbols, "1Hour", dt.datetime(2026, 10, 26, tzinfo=UTC), min(end, STOCK_END), adjustment="raw")
    common.write_gz(os.path.join(d, "stocks-1hour.json.gz"), got)
    got = feed.alpaca_bars(symbols, "1Day", dt.datetime(2025, 10, 1, tzinfo=UTC), min(end, STOCK_END), adjustment="raw")
    common.write_gz(os.path.join(d, "stocks-1day.json.gz"), got)
    for p in pairs:
        common.write_gz(os.path.join(d, "cb-%s.json.gz" % p),
                        feed.coinbase_candles(p, dt.datetime(2026, 11, 20, tzinfo=UTC), min(end, CRYPTO_END)))
    return d


def _live_stock():
    rows, out = [], {}
    with open(os.path.join(SCRATCH, "live-stock-trades.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        k = (r["ledger"], r["trade_id"])
        if r["event"] == "OPEN":
            out[k] = {"ledger": r["ledger"], "symbol": r["symbol"], "entry_t": r["bar_t"], "entry_raw": float(r["price_raw"]),
                      "qty": float(r["shares"]), "exit_t": None, "exit_raw": None, "reason": "open"}
        elif k in out:
            out[k].update(exit_t=r["bar_t"], exit_raw=float(r["price_raw"]), reason=r["reason"])
    return list(out.values())


def _live_crypto():
    out = {}
    with open(os.path.join(SCRATCH, "live-crypto-trades.csv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["ledger"] not in ("main", "zac") or fromiso(r["ts_utc"]) >= CRYPTO_END:
                continue
            k = (r["ledger"], r["trade_id"])
            if r["event"] == "ENTRY":
                out[k] = {"ledger": r["ledger"], "symbol": r["pair"], "entry_t": r["ts_utc"], "entry_raw": float(r["price_raw"]),
                          "qty": float(r["qty"]), "exit_t": None, "exit_raw": None, "reason": "open"}
            elif k in out:
                out[k].update(exit_t=r["ts_utc"], exit_raw=float(r["price_raw"]), reason=r["reason"])
    return list(out.values())


def _hour(t):
    return None if t is None else fromiso(t).replace(minute=0, second=0)


def compare(live, replayed):
    """Pair by ledger, symbol and entry hour."""
    lines = ["| ledger | symbol | live entry | live price | replay price | live exit | replay exit | note |", "|---|---|---|---|---|---|---|---|"]
    used, matched, same_exit = set(), 0, 0
    for a in sorted(live, key=lambda x: (x["entry_t"], x["ledger"], x["symbol"])):
        hit = None
        for i, b in enumerate(replayed):
            if i not in used and b["ledger"] == a["ledger"] and b["symbol"] == a["symbol"] and _hour(b["entry_t"]) == _hour(a["entry_t"]):
                hit = i
                break
        ax = "%s %s %.2f" % (a["reason"], (a["exit_t"] or "")[:13], a["exit_raw"]) if a["exit_t"] else "open"
        if hit is None:
            lines.append("| %s | %s | %s | %.4f | none | %s | none | LIVE ONLY |" % (a["ledger"], a["symbol"], a["entry_t"][:13], a["entry_raw"], ax))
            continue
        used.add(hit)
        matched += 1
        b = replayed[hit]
        bx = "%s %s %.2f" % (b["reason"], (b["exit_t"] or "")[:13], b["exit_raw"]) if b["exit_t"] else "open"
        same = (a["exit_t"] is None and b["exit_t"] is None) or (a["exit_t"] and b["exit_t"] and abs(a["exit_raw"] / b["exit_raw"] - 1) < 0.002)
        same_exit += 1 if same else 0
        lines.append("| %s | %s | %s | %.4f | %.4f | %s | %s | %s |" % (a["ledger"], a["symbol"], a["entry_t"][:13], a["entry_raw"], b["entry_raw"], ax, bx,
                                                                       "match" if same else "exit differs"))
    for i, b in enumerate(replayed):
        if i not in used:
            lines.append("| %s | %s | %s | none | %.4f | none | %s | REPLAY ONLY |" % (b["ledger"], b["symbol"], b["entry_t"][:13], b["entry_raw"], b["reason"]))
    head = "live entries %d, replay entries %d, matched on entry %d, of those same exit %d" % (len(live), len(replayed), matched, same_exit)
    return head, lines


def run(data_dir, out_dir):
    cfg, scfg, ccfg, chash = common.load_all()
    d = os.path.join(data_dir, "calib")
    report = ["# Calibration: replay variant A against the frozen watchers, 2026-12-01 to 2026-12-07 (never scored)", "",
              "config hash " + chash, ""]
    hourly = {s: common.stock_bars(v) for s, v in common.read_gz(os.path.join(d, "stocks-1hour.json.gz")).items()}
    daily = {s: detector.stock_daily(common.stock_bars(v)) for s, v in common.read_gz(os.path.join(d, "stocks-1day.json.gz")).items()}
    sim = StockSim(cfg, scfg, detector.Market("stocks", daily, cfg), "A", hourly, lambda t: t >= STOCK_START, data_id="calib-stocks")
    sim.run(STOCK_START.replace(hour=14, minute=0), STOCK_END, close_at_end=False)
    got = sim.closed_rows + [dict(t, exit_t=None, exit_raw=None, reason="open") for t in sim.open_rows.values()]
    head, lines = compare(_live_stock(), got)
    report += ["## stocks", "", head, ""] + lines + [""]
    print("calibration stocks:", head)
    chourly = {p["id"]: common.crypto_bars(common.read_gz(os.path.join(d, "cb-%s.json.gz" % p["id"]))) for p in ccfg["pairs"]}
    cdaily = {p: detector.utc_daily(v) for p, v in chourly.items()}
    csim = CryptoSim(cfg, ccfg, detector.Market("crypto", cdaily, cfg), "A", chourly, lambda t: t >= CRYPTO_START, data_id="calib-crypto")
    csim.run(CRYPTO_START.replace(minute=0), CRYPTO_END, close_at_end=False)
    got = csim.closed_rows + [dict({k: v for k, v in p.items()}, exit_t=None, exit_raw=None, reason="open")
                              for bk in csim.books.values() for p in bk["positions"].values()]
    head, lines = compare(_live_crypto(), got)
    report += ["## crypto", "", head, ""] + lines + [""]
    print("calibration crypto:", head)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "calibration.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
