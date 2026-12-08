"""Numbers from finished simulations. Trades keep the sizes of the base run; each cost level re-prices them
(the same method the frozen scorecards use). Drawdown is measured on end-of-day marks."""
import datetime as dt
import math
import statistics

from vendor.stock.stats import net_at

from .common import ET, fromiso


MIN_N = [30]          # set from config.report.min_trades_to_say by summarize()


def levels(market, cfg):
    C = cfg["costs"][market]
    out = [(str(b), float(b), 0.0) for b in C["levels_bps"]]       # (name, haircut bps each side, fee bps each side)
    if market == "crypto":
        out.append(("F95", float(C["f95_haircut_bps"]), float(C["f95_fee_bps"])))
    return out


def entry_date(t):
    x = fromiso(t["entry_t"])
    return x.astimezone(ET).date() if t["market"] == "stocks" else x.date()


def priced(t, level):
    _n, bps, fee = level
    net = net_at(t["entry_raw"], t["exit_raw"], t["qty"], bps, fee, 0.0)
    return net, (net / t["risk_usd"] if t["risk_usd"] else 0.0)


def stats(rows, level, start_equity):
    pr = [priced(t, level) for t in rows]
    n = len(pr)
    if not n:
        return {"n": 0, "win_rate": None, "avg_r": None, "se_r": None, "net_pct": 0.0, "min_n": MIN_N[0]}
    rs = [r for _x, r in pr]
    return {"min_n": MIN_N[0], "n": n, "win_rate": round(100.0 * sum(1 for x, _r in pr if x > 0) / n, 1), "avg_r": round(sum(rs) / n, 4),
            "se_r": round(statistics.stdev(rs) / math.sqrt(n), 4) if n > 1 else None,
            "net_pct": round(100.0 * sum(x for x, _r in pr) / start_equity, 3)}


def max_drawdown(sim, ledger, level, start_equity):
    _n, bps, fee = level
    rows = sim.closed_rows
    done, cum, peak, worst = 0, 0.0, start_equity, 0.0
    for _day, snap, count in sim.snapshots:
        while done < count:
            if rows[done]["ledger"] == ledger:
                cum += priced(rows[done], level)[0]
            done += 1
        eq = start_equity + cum
        for qty, entry_raw, mark in snap.get(ledger, []):
            fill = entry_raw * (1 + bps / 1e4)
            eq += qty * (mark - fill) - qty * fill * fee / 1e4
        peak = max(peak, eq)
        worst = max(worst, (peak - eq) / peak * 100.0)
    return round(worst, 3)


def summarize(sim, market, variant, cfg, start_equity):
    MIN_N[0] = cfg["report"]["min_trades_to_say"]
    out = {"market": market, "variant": variant, "ledgers": {}}
    for ledger in ("main", "zac"):
        rows = [t for t in sim.closed_rows if t["ledger"] == ledger]
        L = {"levels": {}, "by_regime": {}, "by_setup": {}, "etf_only": {},
             "end_of_replay_closes": sum(1 for t in rows if t["reason"] == "end_of_replay"),
             "reasons": {k: sum(1 for t in rows if t["reason"] == k) for k in sorted({t["reason"] for t in rows})},
             "kill_or_week_limit_days": sum(1 for lg, _d in sim.kill_days() if lg == ledger)}
        br = sim.brakes.get(ledger) if sim.brakes else None
        L["drawdown_halt_dates"] = br.halts if br else []
        L["losing_day_pauses"] = br.pauses if br else []
        gapped = [t for t in rows if t["gapped"]]
        L["gapped_stops"] = len(gapped)
        for lv in levels(market, cfg):
            name = lv[0]
            L["levels"][name] = dict(stats(rows, lv, start_equity), max_dd_pct=max_drawdown(sim, ledger, lv, start_equity))
            losses = [priced(t, lv)[1] for t in gapped if priced(t, lv)[0] < 0]
            L["levels"][name]["gapped_loss_n"] = len(losses)
            L["levels"][name]["gapped_loss_avg_r"] = round(sum(losses) / len(losses), 3) if losses else None
            for key, field in (("by_regime", "regime"), ("by_setup", "setup")):
                for v in sorted({t[field] for t in rows}):
                    L[key].setdefault(v, {})[name] = stats([t for t in rows if t[field] == v], lv, start_equity)
            if market == "stocks":
                L["etf_only"][name] = stats([t for t in rows if t["symbol"] in cfg["report"]["etf_symbols"]], lv, start_equity)
        out["ledgers"][ledger] = L
    return out


def buy_and_hold(daily, months):
    """daily: list of dated bars. months: set of (year, month). Chained returns of the months in the set."""
    value, peak, worst, prev, used = 1.0, 1.0, 0.0, None, set()
    for b in daily:
        key = (b["d"].year, b["d"].month)
        if key in months and prev is not None:
            value *= b["c"] / prev
            used.add(key)
            peak = max(peak, value)
            worst = max(worst, (peak - value) / peak)
        prev = b["c"]
    return {"net_pct": round(100 * (value - 1), 2), "max_dd_pct": round(100 * worst, 2), "months": len(used)}


def regime_share(market_obj, days):
    counts = {}
    for d in days:
        r = market_obj.regime(d)["regime"]
        counts[r] = counts.get(r, 0) + 1
    total = sum(counts.values())
    return {"days": total, "share_pct": {k: round(100.0 * v / total, 1) for k, v in sorted(counts.items())}}


def first_valid(market_obj, days):
    for d in days:
        if market_obj.regime(d)["counts"] is not None:
            return d.isoformat()
    return None


def verdict_line(summary, market, cfg):
    """The pre-registered rule: variant C, Zac ledger, the verdict cost level."""
    level = cfg["costs"][market]["verdict"]
    s = summary["ledgers"]["zac"]["levels"][level]
    cost = "95 bps fee plus 5 bps each side" if level == "F95" else "%s bps each side" % level
    head = "%s, variant C, Zac-can-act ledger, %s: " % (market.upper(), cost)
    if s["n"] < cfg["report"]["min_trades_to_say"]:
        return head + "edge NOT shown. %d trades is too few to say (average R %s)." % (s["n"], s["avg_r"])
    if s["avg_r"] <= 0:
        return head + "edge NOT shown. Net average R %s over %d trades is at or below zero." % (s["avg_r"], s["n"])
    return head + "edge NOT confirmed. Net average R %s over %d trades is above zero (standard error %s); this set can kill the idea, it very likely cannot confirm it." % (s["avg_r"], s["n"], s["se_r"])


def _row(cells):
    return "| " + " | ".join("n/a" if c is None else str(c) for c in cells) + " |"


def _stat_cells(s):
    few = " (too few to say)" if 0 < s["n"] < s.get("min_n", 30) else ""
    return [str(s["n"]) + few, s["win_rate"], s["avg_r"], s["net_pct"]]


def markdown(results, title):
    out = ["# %s" % title, "", "config hash %s, code sha256 %s" % (results["config_hash"], results["code_sha256"][:16]),
           "Paper replay from fetched bars. Not evidence for real money. Not part of the go-live checklist.",
           "The held-out set can kill this idea. It very likely cannot confirm it.",
           "Net percent and drawdown at the other cost levels re-price the base-run sizes (no re-sizing, no halts), so they can pass 100 percent of the book.", ""]
    for setname, S in results["sets"].items():
        for market, M in S.items():
            out += ["## %s, %s" % (setname, market), "",
                    "Buy and hold %s: %s percent (max drawdown %s percent). Cash: 0." % (M["benchmark_symbol"], M["benchmark"]["net_pct"], M["benchmark"]["max_dd_pct"]),
                    "Share of days per regime (%d days): %s" % (M["regime_share"]["days"], M["regime_share"]["share_pct"]), ""]
            out += [_row(["variant", "ledger", "cost", "trades", "win %", "avg R", "net % of book", "max DD %", "gapped losses", "gapped avg R"]),
                    _row(["---"] * 10)]
            for v, V in M["variants"].items():
                for lg, L in V["ledgers"].items():
                    for name, s in L["levels"].items():
                        out.append(_row([v, lg, name] + _stat_cells(s) + [s["max_dd_pct"], s["gapped_loss_n"], s["gapped_loss_avg_r"]]))
            out.append("")
            for v, V in M["variants"].items():
                for lg, L in V["ledgers"].items():
                    out.append("- %s %s: exits %s; gapped stops %d; drawdown halt dates %s; losing-day pauses %d; kill or week-limit days %d; closed by end of replay %d" %
                               (v, lg, L["reasons"], L["gapped_stops"], L["drawdown_halt_dates"] or "none", len(L["losing_day_pauses"]),
                                L["kill_or_week_limit_days"], L["end_of_replay_closes"]))
            for key, label in (("by_regime", "regime at entry"), ("by_setup", "setup")) :
                out += ["", "Split by %s:" % label, "", _row(["variant", "ledger", label, "cost", "trades", "win %", "avg R", "net %"]), _row(["---"] * 8)]
                for v, V in M["variants"].items():
                    for lg, L in V["ledgers"].items():
                        for k, per in L[key].items():
                            for name, s in per.items():
                                out.append(_row([v, lg, k, name] + _stat_cells(s)))
            if market == "stocks":
                out += ["", "ETF-only cut (the same trades filtered, not a re-run):", "", _row(["variant", "ledger", "cost", "trades", "win %", "avg R", "net %"]), _row(["---"] * 7)]
                for v, V in M["variants"].items():
                    for lg, L in V["ledgers"].items():
                        for name, s in L["etf_only"].items():
                            out.append(_row([v, lg, name] + _stat_cells(s)))
            out += ["", "Verdict line: " + M["verdict_line"], ""]
    return "\n".join(out) + "\n"
