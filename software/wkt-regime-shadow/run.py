"""Regime shadow (variant C). Paper only. No order code, no broker. Data reads only.

  python -I -B run.py --demo               offline, fictional data, writes demo-out\\
  python -I -B run.py --start              write START.flag once (the shadow counts only bars from then on)
  python -I -B run.py --run                one run to completion (the scheduled task uses run_shadow.ps1)
  python -I -B run.py --pull-calibration   small read-only pull of the calibration days into Investing\\replay\\data\\calib"""
import argparse
import datetime as dt
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True

from rs import calibrate, common, demo, shadow  # noqa: E402
from rs.feed import Feed  # noqa: E402

DEMO_DIR = os.path.join(HERE, "demo-out")


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--demo", action="store_true")
    g.add_argument("--start", action="store_true")
    g.add_argument("--run", action="store_true")
    g.add_argument("--pull-calibration", action="store_true")
    a = ap.parse_args(argv)
    cfg, scfg, ccfg, chash = common.load_all()
    code = common.code_sha256()
    now = dt.datetime.now(common.UTC).replace(microsecond=0)
    try:
        if a.demo:
            end = dt.datetime(2026, 6, 30, 22, 30, tzinfo=common.UTC)
            if os.path.isdir(DEMO_DIR):
                shutil.rmtree(DEMO_DIR)
            shadow.start_period(DEMO_DIR, end - dt.timedelta(days=150), chash, code)
            status = shadow.run(DEMO_DIR, demo.FakeFeed(end), end, cfg, scfg, ccfg, chash, code)
            print("DEMO, fictional data, not a result:", status)
            print("outputs in", DEMO_DIR)
        elif a.start:
            print("started:", shadow.start_period(shadow.OUT_DEFAULT, now, chash, code)["start_utc"])
        elif a.run:
            status = shadow.run(shadow.OUT_DEFAULT, Feed(), now, cfg, scfg, ccfg, chash, code)
            print(common.iso(now), "shadow run:", status)
            if any(v != "ok" for v in status.values()):
                return 1
        else:
            d = calibrate.pull(r"D:\WKP\Investing\replay\data", Feed(), scfg["symbols"], [p["id"] for p in ccfg["pairs"]])
            print("calibration data in", d)
    except shadow.ShadowError as e:
        print("stopped:", e)
        return 2
    except Exception as e:      # type only: nothing that could carry a header or a key
        print("stopped: unexpected %s. Nothing was published. Check START.flag, state.json and the cache." % type(e).__name__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
