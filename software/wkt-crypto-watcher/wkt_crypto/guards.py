"""Startup guards. Paper mode only, allowlist holds no write path, no trade-sending name in the source tree,
no network library outside http_gate, counted-period gate. The banned words are built from fragments so this file does not trip its own scan."""
import os
import re

from . import http_gate

_J = "".join
BANNED_WORDS_ANY_CASE = [_J(["ord", "er"]), _J(["ord", "ers"]), _J(["can", "cel"]), _J(["place", "_", "ord", "er"]),
                         _J(["hold", "ings"]), _J(["acc", "ounts"]), _J(["pos", "itions_api"])]
BANNED_VERBS_UPPER = [_J(["PO", "ST"]), _J(["P", "UT"]), _J(["DEL", "ETE"]), _J(["PAT", "CH"])]
NETWORK_IMPORTS = ["urllib", "http.client", "httplib", "socket", "requests", "httpx", "aiohttp", "ssl", "ftplib", "smtplib",
                   "subprocess", "webbrowser", "asyncio"]
ALLOWED_NETWORK_FILE = "http_gate.py"


class GuardError(RuntimeError):
    pass


def source_files(root):
    files = []
    pkg = os.path.join(root, "wkt_crypto")
    for n in sorted(os.listdir(pkg)):
        if n.endswith(".py"):
            files.append(os.path.join(pkg, n))
    rp = os.path.join(root, "run.py")
    if os.path.isfile(rp):
        files.append(rp)
    return files


def scan_source(root):
    """Return a list of violations (empty list = clean). Used at startup and by the tests."""
    bad = []
    any_rx = re.compile(r"\b(" + "|".join(BANNED_WORDS_ANY_CASE) + r")\b", re.I)
    verb_rx = re.compile(r"\b(" + "|".join(BANNED_VERBS_UPPER) + r")\b")
    imp_rx = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][\w\.]*)", re.M)
    url_rx = re.compile(r"https?://([^/\s\"']+)")
    for p in source_files(root):
        name = os.path.basename(p)
        with open(p, "r", encoding="utf-8") as f:
            txt = f.read()
        for m in any_rx.finditer(txt):
            bad.append("%s: banned word %r" % (name, m.group(0)))
        for m in verb_rx.finditer(txt):
            bad.append("%s: banned HTTP verb word %r" % (name, m.group(0)))
        if name != ALLOWED_NETWORK_FILE:
            for m in imp_rx.finditer(txt):
                mod = m.group(1)
                for n in NETWORK_IMPORTS:
                    if mod == n or mod.startswith(n + "."):
                        bad.append("%s: network or process import %r outside http_gate" % (name, mod))
        for m in url_rx.finditer(txt):
            if m.group(1) not in http_gate.ALLOW:
                bad.append("%s: URL host %r is not on the allowlist" % (name, m.group(1)))
    return bad


def assert_paper(cfg):
    if cfg.get("mode") != "paper":
        raise GuardError("refusing to start: mode is not paper")


def assert_allowlist_read_only():
    """Every allowed path is a public market-data path. No path may name anything private."""
    rx = re.compile(r"\b(" + "|".join(BANNED_WORDS_ANY_CASE) + r")\b", re.I)
    for host, rules in http_gate.ALLOW.items():
        for prx, _names in rules:
            if rx.search(prx.pattern):
                raise GuardError("refusing to start: allowlist holds a write-looking path")
            if "/public/" not in prx.pattern and "/products/" not in prx.pattern and prx.pattern != "^/time$":
                raise GuardError("refusing to start: allowlist holds an unexpected path")


def startup_asserts(cfg, root):
    assert_paper(cfg)
    assert_allowlist_read_only()
    v = scan_source(root)
    if v:
        raise GuardError("refusing to start: source scan found " + "; ".join(v[:5]))


def counted_gate(outdir, flag_present):
    """Counted scans need the explicit counted flag AND a release file written by the trading-director
    after the security pass and qa-director check."""
    gate = os.path.join(outdir, "GO-COUNTED.flag")
    if not flag_present:
        raise GuardError("counted mode needs --counted")
    if not os.path.isfile(gate):
        raise GuardError("counted scans are locked until GO-COUNTED.flag exists in the crypto watch folder")
    return True


def acquire_lock(outdir):
    """Single instance per output folder. The operating system drops the lock if the process dies, so a crash never leaves a stale lock.
    Returns the open handle: keep it referenced for the life of the run."""
    import msvcrt
    os.makedirs(outdir, exist_ok=True)
    f = open(os.path.join(outdir, "watcher.lock"), "a+")
    try:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        f.close()
        raise GuardError("another watcher already holds this folder, not starting")
    return f
