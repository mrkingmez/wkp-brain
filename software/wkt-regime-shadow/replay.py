"""Replay driver. Order is enforced: design, then the hashes go into HOLDOUT.md, then held-out ONCE.

  python -I -B replay.py design
  python -I -B replay.py register           append the design and code hashes to Investing\\replay\\HOLDOUT.md
  python -I -B replay.py heldout            refuses unless the current code hash is registered and it has not run before
  python -I -B replay.py heldout --disclosed-rerun "what changed"
  python -I -B replay.py calibrate          needs data pulled by 'run.py --pull-calibration'
Reads cached bars only. No network."""
import argparse
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True

from rs import calibrate, common, detector, report, run_sets  # noqa: E402

REPLAY = r"D:\WKP\Investing\replay"
DATA = os.path.join(REPLAY, "data")
OUT = os.path.join(REPLAY, "out")
HOLDOUT = os.path.join(REPLAY, "HOLDOUT.md")
DESIGN_DOC = r"D:\WKP\Investing\upgrade-2026-12-08\SHADOW-DESIGN.md"
MARKETS = ("stocks", "crypto")


def load_market(market, ccfg):
    if market == "stocks":
        h = common.read_gz(os.path.join(DATA, "stocks-1hour.json.gz"))
        d = common.read_gz(os.path.join(DATA, "stocks-1day.json.gz"))
        files = ["stocks-1hour.json.gz", "stocks-1day.json.gz"]
        data = {"hourly": {s: common.stock_bars(v) for s, v in h.items()},
                "daily": {s: detector.stock_daily(common.stock_bars(v)) for s, v in d.items()}}
    else:
        hourly, files = {}, []
        for p in ccfg["pairs"]:
            n = "cb-%s.json.gz" % p["id"]
            files.append(n)
            hourly[p["id"]] = common.crypto_bars(common.read_gz(os.path.join(DATA, n)))
        data = {"hourly": hourly, "daily": {s: detector.utc_daily(v) for s, v in hourly.items()}}
    return data, {n: common.file_sha256(os.path.join(DATA, n)) for n in files}


def data_notes(data, market):
    notes = {}
    for s, v in data["hourly"].items():
        x = {"bars": len(v), "first": common.iso(v[0]["t"]) if v else None, "last": common.iso(v[-1]["t"]) if v else None}
        if market == "crypto" and v:
            x["missing_hours"] = int((v[-1]["t"] - v[0]["t"]) / common.HOUR) + 1 - len(v)
        notes[s] = x
    return notes


def write_outputs(name, results, trades):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + "-results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, default=str)
    with open(os.path.join(OUT, name + "-report.md"), "w", encoding="utf-8") as f:
        f.write(report.markdown(results, "Regime shadow replay: " + name))
    cols = ["set", "market", "variant", "ledger", "trade_id", "symbol", "setup", "score", "regime", "mult", "qty", "entry_t", "entry_raw",
            "stop", "target", "risk_usd", "exit_t", "exit_raw", "reason", "gapped", "config_hash"]
    with open(os.path.join(OUT, name + "-trades.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(trades)


def load_all_markets():
    _c, _s, ccfg, _h = common.load_all()
    return {m: load_market(m, ccfg) for m in MARKETS}


def run_phase(name, setnames, loaded=None):
    loaded = loaded or load_all_markets()
    cfg, scfg, ccfg, chash = common.load_all()
    code = common.code_sha256()
    results = {"phase": name, "run_at_utc": common.iso(dt.datetime.now(common.UTC)), "config_hash": chash, "code_sha256": code,
               "data_files": {}, "data_notes": {}, "sets": {s: {} for s in setnames}}
    trades = []
    for market in MARKETS:
        data, shas = loaded[market]
        results["data_files"].update(shas)
        results["data_notes"][market] = data_notes(data, market)
        for setname in setnames:
            block, sims = run_sets.run_market(market, data, setname, cfg, scfg, ccfg, data_id=market + setname)
            results["sets"][setname][market] = block
            for v, sim in sims.items():
                trades += [dict(t, set=setname, variant=v, config_hash=chash) for t in sim.closed_rows]
    write_outputs(name, results, trades)
    for s in setnames:
        for m in MARKETS:
            print(s, m, "first valid regime day:", results["sets"][s][m]["first_valid_regime_day"])
    return results


def log_line(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def design_runs():
    p = os.path.join(OUT, "design-runs.log")
    if not os.path.exists(p):
        return 0
    with open(p, encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())


def stamp():
    return common.iso(dt.datetime.now(common.UTC))


def short_data(loaded, cfg):
    """Symbols whose hourly or daily bars are empty or stop before the last month of the replay."""
    last = dt.date.fromisoformat(cfg["replay"]["end_exclusive"]) - dt.timedelta(days=7)
    bad = []
    for market, (data, _shas) in loaded.items():
        for s, v in data["hourly"].items():
            if not v or v[-1]["t"].date() < last or not data["daily"].get(s):
                bad.append("%s %s" % (market, s))
    return bad


def registration_missing(text, wanted):
    """Names of the hashes that are not in the LAST registration block."""
    if "## Registration " not in text:
        return sorted(wanted)
    block = text.split("## Registration ")[-1]
    return sorted(k for k, v in wanted.items() if v not in block)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["design", "register", "heldout", "calibrate"])
    ap.add_argument("--disclosed-rerun", metavar="WHAT_CHANGED")
    a = ap.parse_args(argv)
    cfg, _s, ccfg, chash = common.load_all()
    code = common.code_sha256()
    if a.phase == "design":
        log_line(os.path.join(OUT, "design-runs.log"), "%s started config=%s code=%s" % (stamp(), chash, code))
        run_phase("design", ["design"])
    elif a.phase == "register":
        text = ("\n## Registration %s (software-director)\n- SHADOW-DESIGN.md sha256: %s\n- shadow strategy code sha256 (rs, vendor, run.py, replay.py): %s\n"
                "- config hash (config.yaml plus vendor configs): %s\n- design-month runs before this registration: %d\n"
                % (stamp(), common.file_sha256(DESIGN_DOC), code, chash, design_runs()))
        with open(HOLDOUT, "a", encoding="utf-8") as f:
            f.write(text)
        print(text)
    elif a.phase == "heldout":
        with open(HOLDOUT, encoding="utf-8") as f:
            text = f.read()
        wanted = {"code": code, "config": chash, "design": common.file_sha256(DESIGN_DOC)}
        missing = registration_missing(text, wanted)
        if missing:
            print("refusing: the last registration in HOLDOUT.md does not match the current %s. Run 'register' first." % ", ".join(missing))
            return 2
        done = os.path.join(OUT, "heldout-runs.log")
        if (os.path.exists(done) or "## Held-out first run" in text) and not a.disclosed_rerun:
            print("refusing: held-out already ran. A rerun needs --disclosed-rerun with what changed.")
            return 2
        loaded = load_all_markets()          # a missing or empty data file must not spend the one run
        short = short_data(loaded, cfg)
        if short:
            print("refusing: data does not reach the held-out span for: " + ", ".join(short))
            return 2
        if a.disclosed_rerun:
            with open(HOLDOUT, "a", encoding="utf-8") as f:
                f.write("\n## HELD-OUT RERUN %s, disclosed\n- what changed: %s\n- code sha256: %s\n- the held-out months were already seen before this run\n"
                        % (stamp(), a.disclosed_rerun, code))
        else:
            with open(HOLDOUT, "a", encoding="utf-8") as f:
                f.write("\n## Held-out first run %s\n- code sha256: %s\n- config hash: %s\n" % (stamp(), code, chash))
        log_line(done, "%s started config=%s code=%s %s" % (stamp(), chash, code, a.disclosed_rerun or "first run"))
        res = run_phase("heldout", ["primary2026", "interleaved"], loaded)
        for s in res["sets"]:
            for m in MARKETS:
                print(s, res["sets"][s][m]["verdict_line"])
    else:
        calibrate.run(DATA, OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
