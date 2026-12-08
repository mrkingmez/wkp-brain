"""Config loading, hashes, time helpers."""
import datetime as dt
import gzip
import hashlib
import json
import os
from zoneinfo import ZoneInfo

import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ET = ZoneInfo("America/New_York")
UTC = dt.timezone.utc
HOUR = dt.timedelta(hours=1)


def _yaml(*parts):
    with open(os.path.join(HERE, *parts), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_all(path=None):
    """Returns (shadow cfg, stock base cfg, crypto base cfg, config hash)."""
    if path:
        with open(path, "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
    else:
        cfg = _yaml("config.yaml")
    if cfg.get("mode") != "paper":
        raise ValueError("refusing to start: mode is not paper")
    scfg, ccfg = _yaml("vendor", "stock", "config.yaml"), _yaml("vendor", "crypto", "config.yaml")
    blob = json.dumps([cfg, scfg, ccfg], sort_keys=True, default=str, separators=(",", ":"))
    return cfg, scfg, ccfg, hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def code_files():
    out = []
    for sub in ("rs", "vendor", os.path.join("vendor", "stock"), os.path.join("vendor", "crypto")):
        d = os.path.join(HERE, sub)
        out += [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith(".py")]
    out += [os.path.join(HERE, n) for n in ("run.py", "replay.py") if os.path.isfile(os.path.join(HERE, n))]
    return sorted(out)


def code_sha256():
    h = hashlib.sha256()
    for p in code_files():
        with open(p, "rb") as f:
            h.update(os.path.relpath(p, HERE).replace("\\", "/").encode() + b"\0" + f.read().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()


def file_sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def fromiso(s):
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def read_gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


def write_gz(p, obj):
    tmp = p + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as f:
        json.dump(obj, f)
    os.replace(tmp, p)


def stock_bars(rows):
    """Alpaca rows to parsed bars, sorted."""
    return sorted(({"t": fromiso(r["t"]).astimezone(UTC), "o": r["o"], "h": r["h"], "l": r["l"], "c": r["c"], "v": r["v"]}
                   for r in rows), key=lambda b: b["t"])


def crypto_bars(rows):
    """Coinbase rows [time, low, high, open, close, volume] to parsed bars, sorted, one per hour."""
    out = {}
    for r in rows:
        out[int(r[0])] = {"t": dt.datetime.fromtimestamp(int(r[0]), UTC), "o": float(r[3]), "h": float(r[2]),
                          "l": float(r[1]), "c": float(r[4]), "v": float(r[5])}
    return [out[k] for k in sorted(out)]
