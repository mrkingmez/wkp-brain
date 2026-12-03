"""Config loader, validator and hashes. Based on the stock watcher's config.py (SYNC.md lists the divergence).
The config never holds a key value. A secret-looking string is rejected."""
import datetime as _dt
import hashlib
import json
import math
import os
import re

import yaml

REQUIRED = [
    "mode", "scan_interval_seconds", "pairs", "market_gauge",
    "data.timeframe_seconds", "data.bars_lookback_hours", "data.bar_settle_minutes", "data.max_gap_bars_in_window",
    "data.max_clock_skew_seconds", "data.quote_max_age_seconds", "data.spread_insane_bps", "data.source_disagree_bps",
    "data.breaker_scans", "data.breaker_clear_scans",
    "paper_book.starting_equity", "paper_book.fee_bps_each_side", "paper_book.max_gap_atr",
    "paper_book.signal_max_age_minutes", "paper_book.weekend_extra_bps", "paper_book.min_order_usd", "paper_book.qty_decimals",
    "ledgers", "zac_ledger.windows_et", "zac_ledger.ticket_max_age_hours",
    "rules.min_score_to_trade", "rules.risk_per_trade_pct", "rules.atr_stop_multiple", "rules.atr_period",
    "rules.reward_multiple", "rules.time_stop_hours", "rules.daily_kill_switch_pct", "rules.watch_days",
    "rules.hot_score", "rules.max_open_positions",
    "filters.min_bars", "filters.min_price", "filters.min_avg_dollar_volume_1h", "filters.max_stale_days",
    "filters.min_24h_usd", "filters.max_spread_bps", "filters.max_spread_bps_weekend", "filters.max_cost_to_risk",
    "filters.min_stop_to_spread",
    "tags.weekend_days", "tags.low_liq_start_hour_et", "tags.low_liq_end_hour_et", "tags.extra_gate_score",
    "counting.min_score",
    "scorecard.haircut_views_bps", "scorecard.pass_haircut_bps", "scorecard.f95", "scorecard.coverage_floor_pct",
    "end_rule.last_day", "end_rule.close_open_at_last_close",
    "sizing.max_loss_per_trade_pct", "sizing.max_loss_per_week_pct", "sizing.total_open_risk_cap_pct",
    "scoring.base", "scoring.pullback", "scoring.mean_reversion", "scoring.breakout",
]
SECRET_LOOK = re.compile(r"^[A-Za-z0-9+/=_\-]{32,}$")
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    validate(cfg)
    return cfg


def config_hash(cfg):
    """Short fingerprint of the PARSED config. Goes on every log line. A different hash is a different experiment."""
    blob = json.dumps(cfg, sort_keys=True, default=str, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def file_sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def code_sha256(root):
    """SHA-256 over the package source files and run.py (sorted names, name plus bytes). The code is frozen with the config."""
    h = hashlib.sha256()
    names = []
    pkg = os.path.join(root, "wkt_crypto")
    for n in sorted(os.listdir(pkg)):
        if n.endswith(".py"):
            names.append(("wkt_crypto/" + n, os.path.join(pkg, n)))
    names.append(("run.py", os.path.join(root, "run.py")))
    for label, p in names:
        if os.path.isfile(p):
            h.update(label.encode("utf-8"))
            with open(p, "rb") as f:
                h.update(f.read())
    return h.hexdigest()


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _walk_strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from _walk_strings(k)
            yield from _walk_strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _walk_strings(v)


def validate(cfg):
    if not isinstance(cfg, dict):
        raise ValueError("config is not a mapping")
    for dotted in REQUIRED:
        cur = cfg
        for part in dotted.split("."):
            if not isinstance(cur, dict) or part not in cur or cur[part] is None:
                raise ValueError("config missing required key: " + dotted)
            cur = cur[part]
    for s in _walk_strings(cfg):
        if SECRET_LOOK.match(s):
            raise ValueError("config holds a secret-looking value. Keys never go in this file")
    if cfg["mode"] != "paper":
        raise ValueError("mode must be paper")
    ld = cfg["end_rule"]["last_day"]
    try:
        if not isinstance(ld, str) or _dt.date.fromisoformat(ld).isoformat() != ld:
            raise ValueError
    except ValueError:
        raise ValueError("end_rule.last_day must be a quoted date written YYYY-MM-DD")
    pairs = cfg["pairs"]
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("pairs must be a non-empty list")
    ids = []
    for p in pairs:
        if not isinstance(p, dict) or not all(k in p for k in ("id", "kraken", "cap_pct")) or not _num(p["cap_pct"]) or not 0 < p["cap_pct"] <= 100:
            raise ValueError("each pair needs id, kraken and cap_pct (0 to 100)")
        ids.append(p["id"])
    if len(set(ids)) != len(ids) or cfg["market_gauge"] not in ids:
        raise ValueError("pair ids must be unique and include market_gauge")
    r = cfg["rules"]
    for k in ("min_score_to_trade", "atr_stop_multiple", "reward_multiple", "daily_kill_switch_pct", "hot_score", "time_stop_hours"):
        if not _num(r[k]) or r[k] <= 0:
            raise ValueError("rules.%s must be a positive number" % k)
    if not isinstance(r["max_open_positions"], int) or r["max_open_positions"] < 1:
        raise ValueError("bad rules.max_open_positions")
    if any(d not in WEEKDAYS for d in r["watch_days"]) or any(d not in WEEKDAYS for d in cfg["tags"]["weekend_days"]):
        raise ValueError("weekday names must be Mon..Sun")
    pb = cfg["paper_book"]
    for k in ("starting_equity", "fee_bps_each_side", "weekend_extra_bps", "min_order_usd"):
        if not _num(pb[k]) or pb[k] < 0:
            raise ValueError("paper_book.%s must be a finite non-negative number" % k)
    if not isinstance(pb["qty_decimals"], int) or not 0 <= pb["qty_decimals"] <= 12:
        raise ValueError("paper_book.qty_decimals must be a whole number 0 to 12")
    names = []
    for L in cfg["ledgers"]:
        if not isinstance(L, dict) or L.get("kind") not in ("main", "zac") or not L.get("name") or not _num(L.get("equity")) or L["equity"] <= 0 or not _num(L.get("haircut_bps")) or L["haircut_bps"] < 0:
            raise ValueError("each ledger needs name, kind (main or zac), equity above 0 and haircut_bps")
        names.append(L["name"])
    if len(set(names)) != len(names):
        raise ValueError("ledger names must be unique")
    for w in cfg["zac_ledger"]["windows_et"]:
        if not (isinstance(w, list) and len(w) == 2 and all(isinstance(h, int) for h in w) and 0 <= w[0] < w[1] <= 24):
            raise ValueError("zac_ledger.windows_et must be [[start_hour, end_hour], ...] in ET")
    views = cfg["scorecard"]["haircut_views_bps"]
    if not isinstance(views, list) or not views or not all(_num(v) and v >= 0 for v in views):
        raise ValueError("scorecard.haircut_views_bps must be a non-empty list of non-negative numbers")
    if cfg["scorecard"]["pass_haircut_bps"] not in views:
        raise ValueError("scorecard.pass_haircut_bps must be one of the haircut views")
    f95 = cfg["scorecard"]["f95"]
    if not isinstance(f95, dict) or not _num(f95.get("fee_bps")) or not _num(f95.get("haircut_bps")):
        raise ValueError("scorecard.f95 needs fee_bps and haircut_bps")
    if not _num(cfg["counting"]["min_score"]) or cfg["counting"]["min_score"] < r["min_score_to_trade"]:
        raise ValueError("counting.min_score must be at or above rules.min_score_to_trade")
    for k in ("max_loss_per_trade_pct", "max_loss_per_week_pct", "total_open_risk_cap_pct"):
        if not _num(cfg["sizing"][k]) or cfg["sizing"][k] <= 0:
            raise ValueError("sizing.%s must be a positive number" % k)
    for k in ("timeframe_seconds", "bars_lookback_hours", "bar_settle_minutes", "quote_max_age_seconds", "breaker_scans", "breaker_clear_scans"):
        if not _num(cfg["data"][k]) or cfg["data"][k] < 0:
            raise ValueError("data.%s must be a non-negative number" % k)
    if cfg["data"]["timeframe_seconds"] != 3600:
        raise ValueError("data.timeframe_seconds must be 3600 (hourly bars)")
    if cfg["data"]["bars_lookback_hours"] < cfg["filters"]["min_bars"] + 24:
        raise ValueError("data.bars_lookback_hours must cover min_bars plus 24 hours")
    return cfg
