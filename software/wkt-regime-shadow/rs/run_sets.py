"""Run variants A, B, C for one set of months on in-memory data."""
import datetime as dt

from . import detector, report
from .common import ET, UTC
from .crypto_sim import CryptoSim
from .stock_sim import StockSim

VARIANTS = ("A", "B", "C")


def months_of(setname, cfg):
    R = cfg["replay"]
    if setname == "design":
        return {(y, m) for y in R["design_years"] for m in range(1, 13) if m not in R["heldout_months"]}
    if setname == "interleaved":
        return {(y, m) for y in R["design_years"] for m in R["heldout_months"]}
    if setname == "primary2026":
        end = dt.date.fromisoformat(R["end_exclusive"]) - dt.timedelta(days=1)
        return {(R["primary_year"], m) for m in range(1, end.month + 1)}
    raise ValueError(setname)


def set_span(setname, cfg):
    """(first day to simulate, first day NOT to be read). The design run never reads 2026."""
    R = cfg["replay"]
    split = dt.date(R["primary_year"], 1, 1)
    if setname == "primary2026":
        return split, dt.date.fromisoformat(R["end_exclusive"])
    return dt.date.fromisoformat(R["start"]), split


def utc_midnight(d):
    return dt.datetime(d.year, d.month, d.day, tzinfo=UTC)


def run_market(market, data, setname, cfg, scfg, ccfg, data_id, variants=VARIANTS):
    """data: {'hourly': {sym: bars}, 'daily': {sym: dated bars}}. Returns (summary block, {variant: sim})."""
    months = months_of(setname, cfg)
    first, stop = set_span(setname, cfg)
    start, end = utc_midnight(first), utc_midnight(stop)
    hourly = {s: [b for b in v if b["t"] < end] for s, v in data["hourly"].items()}
    daily = {s: [b for b in v if b["d"] < stop] for s, v in data["daily"].items()}
    mkt = detector.Market(market, daily, cfg)
    if market == "stocks":
        def allow(now):
            d = now.astimezone(ET).date()
            return (d.year, d.month) in months
        start_eq = float(scfg["paper_book"]["starting_equity"])
    else:
        def allow(now):
            return (now.year, now.month) in months
        start_eq = 100000.0
    sims, block = {}, {"variants": {}}
    for v in variants:
        if market == "stocks":
            sim = StockSim(cfg, scfg, mkt, v, hourly, allow, data_id=data_id)
        else:
            sim = CryptoSim(cfg, ccfg, mkt, v, hourly, allow, data_id=data_id)
        sim.run(start, end)
        sims[v] = sim
        block["variants"][v] = report.summarize(sim, market, v, cfg, start_eq)
        print("  %s %s %s: %d closed trade rows" % (setname, market, v, len(sim.closed_rows)), flush=True)
    gauge = cfg["detector"][market]["gauge"]
    days = [b["d"] for b in daily[gauge] if (b["d"].year, b["d"].month) in months and b["d"] >= first]
    all_days = [b["d"] for b in daily[gauge] if b["d"] >= first]
    block["benchmark_symbol"] = gauge
    block["benchmark"] = report.buy_and_hold(daily[gauge], months)
    block["regime_share"] = report.regime_share(mkt, days)
    block["first_valid_regime_day"] = report.first_valid(mkt, all_days)
    if "C" in block["variants"]:
        block["verdict_line"] = report.verdict_line(block["variants"]["C"], market, cfg)
    return block, sims
