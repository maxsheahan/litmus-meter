#!/usr/bin/env python3
"""Fill the page-derived production fields so nobody types them (Max 2026-12-18): the facts beat's `who` (how many of its lines are
the page's who-is lines) and `people` (every person the page names, with the face portraits.py found and a name card).
Usage: python3 autofill.py <production.json> <page.html> [<portraits.json>]   (portraits.json = portraits.py's printed result, saved)
Rewrites production.json in place. A person with no portrait gets an empty photo, which polish.people_problems then refuses: the run stops
on a missing face instead of shipping without one."""
import json, os, sys

import check_production as cp


def fill(prod, dd, portraits=(), base=None):
    """base: the folder portraits.py wrote into (the portraits.json folder). portraits.py prints bare file names, and plan.py
    only draws a face whose path exists from the run's cwd, so a bare name silently dropped every face (12-19). Photos are
    made absolute here."""
    jf = dd.get("justFacts") or {}
    for b in prod.get("beats", []):
        if b.get("id") == "facts": b["who"] = len(jf.get("who") or [])
    names = [str(x) for x in ((dd.get("spine") or {}).get("people") or [])] or [str(w.get("name", "")) for w in (jf.get("who") or [])]
    def where(f):
        f = str(f or "")
        if not f or f.startswith(("http://", "https://")) or os.path.isabs(f) or base is None: return f
        return os.path.abspath(os.path.join(base, f))
    photo = {str(p.get("name", "")).lower(): where(p.get("photo")) for p in portraits}
    prod["people"] = [{"name": n, "photo": photo.get(n.lower(), ""), "name_card": True} for n in names if n.strip()]
    return prod


if __name__ == "__main__":
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    prod = json.load(open(sys.argv[1])); dd, _ = cp.page_data(open(sys.argv[2], encoding="utf-8").read())
    por = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else []
    json.dump(fill(prod, dd, por, os.path.dirname(os.path.abspath(sys.argv[3])) if len(sys.argv) > 3 else None), open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
    print(f"autofill: who={[b.get('who') for b in prod['beats'] if b.get('id') == 'facts']} people={[p['name'] for p in prod['people']]}")
