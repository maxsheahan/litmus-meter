#!/usr/bin/env python3
"""Cloud-only source gate (Max, 2026-12-10: "we need this all to run on the cloud. Everything needs to be able to run
on the cloud.").

Every pitch, scheduled or hand-built in a thread, must name sources a cloud box can pull from the publisher's own
player. YouTube refuses cloud downloads with its bot check and C-SPAN, state.gov and defense.gov answer cloud boxes
with their own 403; none of these is ever worked around. So a pitch whose source sits on one of those hosts fails here,
before any Producer work, instead of needing Max's Mac.

Usage: source_check.py <pitch.json | issue-body.md>   (reads `source_url`, and `segments[].source_url` for compilations)
Exit 0 and prints {"ok": true, "sources": [...]} when every source is allowed; exit 1 with the reasons otherwise.
Stdlib only.
"""
import json, re, sys
from urllib.parse import urlparse

# Hosts that never download from a cloud box (measured 2026-12-10 from a thread box and in the 12-10 scheduled runs).
BLOCKED = {
    "youtube.com": "YouTube refuses cloud downloads (bot check); never worked around",
    "youtu.be": "YouTube refuses cloud downloads (bot check); never worked around",
    "youtube-nocookie.com": "YouTube refuses cloud downloads (bot check); never worked around",
    "c-span.org": "C-SPAN answers cloud boxes with its own 403",
    "state.gov": "state.gov answers cloud boxes with its own 403",
    "defense.gov": "defense.gov answers cloud boxes with its own 403",
    "archive.org": "a third party's copy, never the publisher's own player (scout.md)",
}


def host_reason(url):
    host = (urlparse(url).hostname or "").lower()
    if not host:
        return "not a URL"
    for blocked, why in BLOCKED.items():
        if host == blocked or host.endswith("." + blocked):
            return why
    return None


def sources(pitch):
    out = []
    if isinstance(pitch, dict):
        if pitch.get("source_url"):
            out.append(pitch["source_url"])
        for seg in pitch.get("segments") or []:
            if isinstance(seg, dict) and seg.get("source_url"):
                out.append(seg["source_url"])
    return out


def load(path):
    text = open(path).read()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)  # a pitch issue body carries a fenced json block
        if not m:
            sys.exit("source_check: no JSON and no ```json block found")
        return json.loads(m.group(1))


def check(pitch):
    srcs = sources(pitch)
    if not srcs:
        return srcs, ["the pitch names no source_url"]
    problems = [f"{u}: {why}" for u in srcs if (why := host_reason(u))]
    return srcs, problems


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: source_check.py <pitch.json | issue-body.md>")
    srcs, problems = check(load(sys.argv[1]))
    if problems:
        print(json.dumps({"ok": False, "sources": srcs, "problems": problems}))
        sys.exit(1)
    print(json.dumps({"ok": True, "sources": srcs}))


if __name__ == "__main__":
    main()
