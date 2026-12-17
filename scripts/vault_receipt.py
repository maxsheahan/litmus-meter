#!/usr/bin/env python3
"""Vault receipt: a PR body line proving the session fetched the current rules.

  python scripts/vault_receipt.py print   # fetch both files, print the line, record new hashes
  python scripts/vault_receipt.py check   # CI: validate the PR body (event payload via GITHUB_EVENT_PATH)
  python scripts/vault_receipt.py check --body-file F --created-at ISO --author LOGIN

Line shape:  Vault-read: ROE <8 hex> REGISTRY <8 hex> <YYYY-MM-DD>
Hashes are the first 8 hex of sha256 of the vault's Rules-of-Engagement.md and of
litmus-meter pipeline/lessons/registry.json on main. Accepted hashes live in
.github/vault-receipt-accepted.txt (`ROE <hex>` / `REGISTRY <hex>`, newest first, last 5 each).

HONEST LIMIT: CI cannot read the private vault. A passing check proves the PR body has the
right shape, a date within 2 days of the PR's creation, and hashes that were once printed by
`print` against the real files. It does NOT prove the session read or understood them (a
session could copy an old line, or the hash list could be edited in the same PR). A real proof
needs a read-only token secret for second-brain-v2 that only Max can add.
Exempt: bot authors ending in [bot] (except the Claude app, login starting "claude"), and any
body with `Receipt-exempt: <reason>` (the reason is logged).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys

ACCEPTED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".github", "vault-receipt-accepted.txt")
LINE_RE = re.compile(r"^Vault-read: ROE ([0-9a-f]{8}) REGISTRY ([0-9a-f]{8}) (\d{4}-\d{2}-\d{2})[ \t]*$", re.M)
EXEMPT_RE = re.compile(r"^Receipt-exempt:[ \t]*(\S.*?)[ \t]*$", re.M)
KEEP = 5
MAX_DAYS = 2


def short_hash(data):
    return hashlib.sha256(data).hexdigest()[:8]


def parse_line(body):
    m = LINE_RE.search(body or "")
    return m.groups() if m else None


def load_accepted(text):
    out = {"ROE": [], "REGISTRY": []}
    for l in text.splitlines():
        p = l.split()
        if len(p) == 2 and p[0] in out and re.fullmatch(r"[0-9a-f]{8}", p[1]):
            out[p[0]].append(p[1])
    return out


def dump_accepted(acc):
    lines = [f"{k} {h}" for k in ("ROE", "REGISTRY") for h in acc[k][:KEEP]]
    return "\n".join(lines) + "\n"


def add_hash(acc, kind, h):
    if h in acc[kind]:
        return False
    acc[kind].insert(0, h)
    del acc[kind][KEEP:]
    return True


def evaluate(body, created_at, author, accepted_text):
    """Returns (ok, message)."""
    author = author or ""
    if author.endswith("[bot]") and not author.lower().startswith("claude"):
        return True, f"exempt: bot author {author}"
    ex = EXEMPT_RE.search(body or "")
    if ex:
        return True, f"exempt: {ex.group(1)}"
    parsed = parse_line(body)
    if not parsed:
        return False, "PR body has no line `Vault-read: ROE <8 hex> REGISTRY <8 hex> <YYYY-MM-DD>`. Run `python scripts/vault_receipt.py print` and paste its output."
    roe, reg, day = parsed
    try:
        d = dt.date.fromisoformat(day)
    except ValueError:
        return False, f"receipt date {day} is not a real date"
    created = dt.datetime.fromisoformat(created_at.replace("Z", "+00:00")).date()
    if abs((d - created).days) > MAX_DAYS:
        return False, f"receipt date {day} is more than {MAX_DAYS} days from PR creation {created}; re-run `print`"
    acc = load_accepted(accepted_text)
    if roe not in acc["ROE"]:
        return False, f"ROE hash {roe} is not in the accepted list; the vault rules changed or the hash is wrong; re-run `print`"
    if reg not in acc["REGISTRY"]:
        return False, f"REGISTRY hash {reg} is not in the accepted list; re-run `print`"
    return True, f"receipt ok: ROE {roe} REGISTRY {reg} {day}"


def gh_raw(path):
    p = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw+json", path], capture_output=True)
    if p.returncode != 0:
        sys.exit(f"gh api {path} failed: {p.stderr.decode()[:300]}")
    return p.stdout


def cmd_print():
    roe = short_hash(gh_raw("repos/maxsheahan/second-brain-v2/contents/Rules-of-Engagement.md"))
    reg = short_hash(gh_raw("repos/maxsheahan/litmus-meter/contents/pipeline/lessons/registry.json"))
    path = os.path.normpath(ACCEPTED)
    acc = load_accepted(open(path).read() if os.path.exists(path) else "")
    changed = add_hash(acc, "ROE", roe) | add_hash(acc, "REGISTRY", reg)
    if changed or not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(dump_accepted(acc))
        print(f"(updated {os.path.relpath(path)}; commit it)", file=sys.stderr)
    print(f"Vault-read: ROE {roe} REGISTRY {reg} {dt.datetime.now(dt.timezone.utc).date().isoformat()}")


def cmd_check(a):
    if a.body_file:
        body, created, author = open(a.body_file).read(), a.created_at, a.author
    else:
        pr = json.load(open(os.environ["GITHUB_EVENT_PATH"]))["pull_request"]
        body, created, author = pr.get("body") or "", pr["created_at"], pr["user"]["login"]
    path = os.path.normpath(ACCEPTED)
    ok, msg = evaluate(body, created, author, open(path).read() if os.path.exists(path) else "")
    print(("PASS: " if ok else "FAIL: ") + msg)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(("PASS: " if ok else "FAIL: ") + msg + "\n")
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("mode", choices=["print", "check"])
    ap.add_argument("--body-file")
    ap.add_argument("--created-at")
    ap.add_argument("--author", default="")
    a = ap.parse_args(argv)
    if a.mode == "print":
        cmd_print()
        return 0
    return cmd_check(a)


if __name__ == "__main__":
    sys.exit(main())
