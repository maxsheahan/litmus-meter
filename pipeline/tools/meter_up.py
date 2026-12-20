#!/usr/bin/env python3
"""Is the local meter answering? Exit 0 yes, 1 no (any HTTP answer counts; a refused connection does not).

Usage: meter_up.py [base=http://127.0.0.1:8797]
verdict3.py calls it before the three verdict runs (Massie Short 2026-12-19: the meter was stopped before verdict3 and the run
failed late and unclearly). Producer step 4 runs it between starting the meter and the first dial run.
"""
import sys, urllib.error, urllib.request


def is_up(base="http://127.0.0.1:8797", timeout=5):
    try:
        urllib.request.urlopen(base.rstrip("/") + "/api/session", timeout=timeout)
        return True
    except urllib.error.HTTPError:
        return True          # the server answered (a 401 is still an answer)
    except Exception:
        return False


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8797"
    if is_up(base):
        print("meter up at " + base)
        sys.exit(0)
    sys.exit("meter NOT answering at %s: start it (producer step 4: MODEL=opus PORT=8797 $TSX $X/local-meter.mjs) before scoring or verdict3" % base)
