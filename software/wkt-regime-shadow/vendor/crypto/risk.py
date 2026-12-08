"""Risk rules as small pure functions. risk_pct_for, loss_limit_hit, kill_switch_tripped, weekly_limit_hit and gate_reason are
COPIED unchanged from the stock watcher's risk.py (the parity test checks them). size_crypto is new (fractions, tier cap, open-risk headroom)."""
import math


def risk_pct_for(score, cfg):
    tiers = sorted(((float(k), float(v)) for k, v in cfg["rules"]["risk_per_trade_pct"].items()), reverse=True)
    for floor, pct in tiers:
        if score >= floor:
            return pct
    return 0.0


def loss_limit_hit(start_equity, equity, pct):
    """True when equity is down `pct` percent or more from start_equity. UNKNOWN inputs fail closed."""
    if start_equity is None or start_equity <= 0 or equity is None:
        return True  # UNKNOWN counts as FAIL
    loss_pct = round((start_equity - equity) / start_equity * 100.0, 9)
    return loss_pct >= float(pct)


def kill_switch_tripped(day_start_equity, equity, cfg):
    """True when the day's loss is at or beyond the kill switch percent."""
    return loss_limit_hit(day_start_equity, equity, cfg["rules"]["daily_kill_switch_pct"])


def weekly_limit_hit(week_start_equity, equity, cfg):
    return loss_limit_hit(week_start_equity, equity, cfg["sizing"]["max_loss_per_week_pct"])


def gate_reason(score, weekday_abbr, cfg):
    """Score-based block for a new trade, or None. Monday only at hot_score or higher."""
    R = cfg["rules"]
    if score is None:
        return "UNKNOWN score"
    if score < R["min_score_to_trade"]:
        return "score %.1f under %s, no trade" % (score, R["min_score_to_trade"])
    if weekday_abbr in R["watch_days"] and score < R["hot_score"]:
        return "watch day (%s): needs score %s or higher, got %.1f" % (weekday_abbr, R["hot_score"], score)
    return None


def size_crypto(equity, cash, entry_price, atr_value, score, cfg, cap_pct, open_risk_usd):
    """Fractional quantity. Smallest of: risk size, position cap, cash, open-risk headroom. Rounded DOWN to qty_decimals.
    Returns (qty, details). qty 0 means refused, details['why'] says why. A planned trade over the max loss is refused, never shrunk by moving the stop."""
    R, S, PB = cfg["rules"], cfg["sizing"], cfg["paper_book"]
    pct = min(risk_pct_for(score, cfg), float(S["max_loss_per_trade_pct"]))
    rpu = R["atr_stop_multiple"] * atr_value
    if pct <= 0 or rpu <= 0 or entry_price <= 0 or equity <= 0:
        return 0.0, {"why": "no size (risk pct, atr, price or equity unusable)", "risk_pct": pct}
    risk_usd = equity * pct / 100.0
    by_risk = risk_usd / rpu
    by_cap = equity * float(cap_pct) / 100.0 / entry_price
    by_cash = max(cash, 0.0) / entry_price
    headroom = max(0.0, equity * S["total_open_risk_cap_pct"] / 100.0 - open_risk_usd)
    by_head = headroom / rpu
    raw = min(by_risk, by_cap, by_cash, by_head)
    f = 10 ** PB["qty_decimals"]
    qty = math.floor(raw * f) / f
    binding = min((by_risk, "risk"), (by_cap, "position cap"), (by_cash, "cash"), (by_head, "open risk cap"))[1]
    det = {"risk_pct": pct, "risk_usd": round(risk_usd, 4), "risk_per_unit": rpu, "by_risk": by_risk, "by_cap": by_cap,
           "by_cash": by_cash, "by_headroom": by_head, "binding": binding}
    if qty <= 0:
        det["why"] = "size rounds to zero (%s binds)" % binding
        return 0.0, det
    if qty * entry_price < PB["min_order_usd"]:
        det["why"] = "NOT FILLABLE: position %.2f USD is under the minimum size %.2f" % (qty * entry_price, PB["min_order_usd"])
        return 0.0, det
    if qty * rpu / equity * 100.0 > S["max_loss_per_trade_pct"] + 1e-9:
        det["why"] = "loss at the stop over the hard max per trade"
        return 0.0, det
    return qty, det
