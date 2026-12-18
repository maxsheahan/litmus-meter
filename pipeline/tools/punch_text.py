#!/usr/bin/env python3
"""Punchline check for the words around a video (Max 2026-12-18): YouTube title, TikTok/X/Facebook caption line 1,
YouTube description line 2 (line 1 stays the litmusreport.com link). One implementation: punchline_gate.mjs, the same code
that checks thumbnails and covers; this is its Python door for upload_youtube.py, caption_txt.py, social_text.py and the rubric.

Usage: punch_text.py <package.json> [title,social_text,description]   exit 1 with the reasons, 0 = punchlines.
"""
import json, os, subprocess, sys

GATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "punchline_gate.mjs")


def problems(pkg_path, fields=None):
    """Refusals for the package at pkg_path (empty list = every checked line is a punchline)."""
    cmd = ["node", GATE, "--package", pkg_path] + ([",".join(fields)] if fields else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return json.loads(r.stdout)["errors"]
    except (ValueError, KeyError):
        return [f"punchline gate did not run: {(r.stderr or r.stdout).strip()[:200]}"]


def package_problems(pkg, base=".", fields=None):
    """Same, for an in-memory package (written beside its transcript so relative paths resolve)."""
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".json", dir=base, delete=False) as f:
        json.dump(pkg, f)
    try:
        return problems(f.name, fields)
    finally:
        os.unlink(f.name)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    bad = problems(sys.argv[1], sys.argv[2].split(",") if len(sys.argv) > 2 else None)
    if bad:
        sys.exit("punch_text: " + "; ".join(bad))
    print("punch_text: ok")
