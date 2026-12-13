"""Etsy draft-only listing tool (offline skeleton).

Rules built in:
- Scopes asked for: listings_r, listings_w, transactions_r, shops_r. Nothing else.
- Keys and tokens come from environment variables only. Never from files.
- 3 new drafts a day and 8 a week, counted in a local file, enforced here.
- Never sets a listing active. No delete. No state field accepted.
- Default is dry run with fake responses. Live needs --live AND ETSY_ALLOW_LIVE=1.
- Buyer names, emails and addresses are removed from order data.
The Etsy trademark line the API terms ask for is in README.md.
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.parse
import urllib.request

SCOPES = ("listings_r", "listings_w", "transactions_r", "shops_r")
DAY_CAP = 3
WEEK_CAP = 8
API = "https://api.etsy.com/v3/application"
AI_LINE = "This design was created with AI image tools by the shop owner."
BUYER_FIELDS = {"name", "first_line", "second_line", "city", "state", "zip",
                "country_iso", "formatted_address", "buyer_email", "buyer_user_id",
                "message_from_buyer", "message_from_seller", "message_from_payment"}


class ToolError(Exception):
    pass


class CapError(ToolError):
    pass


class BlockedError(ToolError):
    pass


def env_config(environ=None):
    """Read credentials from environment variables only."""
    e = os.environ if environ is None else environ
    need = ("ETSY_KEYSTRING", "ETSY_SHARED_SECRET", "ETSY_ACCESS_TOKEN", "ETSY_SHOP_ID")
    missing = [k for k in need if not e.get(k)]
    if missing:
        raise ToolError("Missing environment variables: " + ", ".join(missing))
    return {k: e[k] for k in need}


class CapCounter:
    """Counts drafts created, stored in a local JSON file (no secrets)."""

    def __init__(self, path, today=None):
        self.path = path
        self.today = today or dt.date.today()

    def _load(self):
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, encoding="utf8") as f:
                data = json.load(f)
            return [d for d in data if isinstance(d, str)]
        except (ValueError, OSError):
            raise CapError("Cap file unreadable, refusing to create anything: " + self.path)

    def counts(self):
        days = self._load()
        cut = self.today - dt.timedelta(days=6)
        parsed = []
        for d in days:
            try:
                parsed.append(dt.date.fromisoformat(d))
            except ValueError:
                raise CapError("Bad date in cap file, refusing: " + d)
        return (sum(1 for d in parsed if d == self.today),
                sum(1 for d in parsed if cut <= d <= self.today))

    def check(self):
        day, week = self.counts()
        if day >= DAY_CAP:
            raise CapError("Daily cap reached (%d of %d)" % (day, DAY_CAP))
        if week >= WEEK_CAP:
            raise CapError("Weekly cap reached (%d of %d)" % (week, WEEK_CAP))

    def record(self):
        days = self._load()
        days.append(self.today.isoformat())
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf8") as f:
            json.dump(days, f)
        os.replace(tmp, self.path)


class DryRunTransport:
    """Fake Etsy. Records calls, makes no network request."""

    def __init__(self):
        self.calls = []
        self._next = 1000

    def request(self, method, path, params=None, headers=None):
        self.calls.append((method, path, dict(params or {})))
        if method == "POST" and path.endswith("/listings"):
            self._next += 1
            return {"listing_id": self._next, "state": "draft",
                    "title": (params or {}).get("title")}
        if method == "GET" and path.endswith("/listings"):
            return {"count": 1, "results": [{"listing_id": 1, "state": "draft",
                                             "title": "Fake", "num_favorers": 2}]}
        if method == "GET" and path.endswith("/receipts"):
            return {"count": 1, "results": [{
                "receipt_id": 7, "grand_total": {"amount": 1500, "divisor": 100},
                "name": "Fake Buyer", "buyer_email": "x@example.com",
                "formatted_address": "1 Fake St", "transactions": [
                    {"listing_id": 1, "quantity": 1, "title": "Fake"}]}]}
        raise BlockedError("Dry run has no fake for %s %s" % (method, path))


class LiveTransport:
    """Real calls. Locked unless ETSY_ALLOW_LIVE=1. Not used in tests."""

    def __init__(self, cfg, environ=None):
        e = os.environ if environ is None else environ
        if e.get("ETSY_ALLOW_LIVE") != "1":
            raise BlockedError("Live calls are locked. Set ETSY_ALLOW_LIVE=1 and pass --live.")
        self.cfg = cfg

    def request(self, method, path, params=None, headers=None):
        h = {"x-api-key": self.cfg["ETSY_KEYSTRING"] + ":" + self.cfg["ETSY_SHARED_SECRET"],
             "Authorization": "Bearer " + self.cfg["ETSY_ACCESS_TOKEN"]}
        data = None
        url = API + path
        if method == "GET" and params:
            url += "?" + urllib.parse.urlencode(params)
        elif params:
            data = urllib.parse.urlencode(params, doseq=True).encode()
        req = urllib.request.Request(url, data=data, headers=h, method=method)
        with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310
            return json.loads(r.read().decode("utf8"))


def validate_draft(d):
    """Return the form fields for createDraftListing, or raise ToolError."""
    for banned in ("state", "status", "active", "publish"):
        if banned in d:
            raise BlockedError("Field '%s' is not allowed. Drafts only." % banned)
    for k in ("title", "description", "price", "quantity", "taxonomy_id"):
        if not d.get(k) and d.get(k) != 0:
            raise ToolError("Missing field: " + k)
    if len(d["title"]) > 140:
        raise ToolError("Title over 140 characters")
    tags = d.get("tags", [])
    if len(tags) > 13:
        raise ToolError("More than 13 tags")
    for t in tags:
        if len(t) > 20:
            raise ToolError("Tag over 20 characters: " + t)
    if "—" in d["title"] or "—" in d["description"]:
        raise ToolError("Em dash found in copy")
    if AI_LINE not in d["description"]:
        raise ToolError("Description must contain the AI disclosure line")
    if d.get("who_made", "i_did") not in ("i_did", "someone_else", "collective"):
        raise ToolError("Bad who_made")
    out = {
        "title": d["title"], "description": d["description"],
        "price": d["price"], "quantity": d["quantity"],
        "taxonomy_id": d["taxonomy_id"],
        "who_made": d.get("who_made", "i_did"),
        "when_made": d.get("when_made", "2020_2026"),
        "is_supply": False,
        "type": d.get("type", "download"),
    }
    if tags:
        out["tags"] = ",".join(tags)
    for k in ("shipping_profile_id", "return_policy_id", "production_partner_ids"):
        if d.get(k) is not None:
            out[k] = d[k]
    return out


def scrub_buyer(obj):
    """Remove buyer personal fields from order data, recursively."""
    if isinstance(obj, dict):
        return {k: scrub_buyer(v) for k, v in obj.items() if k not in BUYER_FIELDS}
    if isinstance(obj, list):
        return [scrub_buyer(v) for v in obj]
    return obj


class EtsyDraftTool:
    def __init__(self, transport, shop_id, counter):
        self.t = transport
        self.shop_id = shop_id
        self.counter = counter

    def create_draft(self, draft):
        fields = validate_draft(draft)
        self.counter.check()
        res = self.t.request("POST", "/shops/%s/listings" % self.shop_id, fields)
        if res.get("state") not in (None, "draft"):
            raise BlockedError("Etsy returned a non-draft state; stop and tell Zac")
        self.counter.record()
        return res

    def list_listings(self):
        return self.t.request("GET", "/shops/%s/listings" % self.shop_id, {"state": "draft"})

    def get_orders(self):
        res = self.t.request("GET", "/shops/%s/receipts" % self.shop_id, {"limit": 25})
        return scrub_buyer(res)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Etsy draft-only tool (dry run by default)")
    ap.add_argument("action", choices=["create", "listings", "orders", "cap"])
    ap.add_argument("--file", help="JSON file with the draft fields")
    ap.add_argument("--cap-file", default="cap-counter.json")
    ap.add_argument("--live", action="store_true")
    a = ap.parse_args(argv)
    counter = CapCounter(a.cap_file)
    if a.action == "cap":
        print("today, last 7 days:", counter.counts(), "caps", DAY_CAP, WEEK_CAP)
        return 0
    if a.live:
        cfg = env_config()
        transport = LiveTransport(cfg)
        shop = cfg["ETSY_SHOP_ID"]
    else:
        transport, shop = DryRunTransport(), "0000"
        print("DRY RUN: fake responses, no network.")
    tool = EtsyDraftTool(transport, shop, counter)
    if a.action == "create":
        if not a.file:
            raise ToolError("--file required")
        with open(a.file, encoding="utf8") as f:
            print(json.dumps(tool.create_draft(json.load(f)), indent=2))
    elif a.action == "listings":
        print(json.dumps(tool.list_listings(), indent=2))
    else:
        print(json.dumps(tool.get_orders(), indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ToolError as ex:
        print("STOPPED:", ex)
        sys.exit(2)
