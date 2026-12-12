#!/usr/bin/env python3
"""Official portraits for the people in a deep-dive video (story-deepdive.html faces, thumb_card.mjs lineup).

Members of Congress only, from the public-domain congressional photo set (unitedstates.github.io/images, keyed by
bioguide id from congress-legislators). bioguide.congress.gov answers 404 for photos and Wikimedia rate-limits the cloud
(measured 2026-12-12), so those are not used. Anyone else (the president, cabinet, judges) gets no photo: the card shows
the name alone. Names, never jobs.

Usage: python3 portraits.py <out-dir> "John Thune" "Mike Johnson" "Rick Scott" ...
Prints JSON [{"name", "photo" (file name in out-dir) or null, "why"}]. Exit 1 only when the list cannot be fetched.
"""
import json, os, sys, urllib.request

LIST = "https://unitedstates.github.io/congress-legislators/legislators-current.json"
PHOTO = "https://unitedstates.github.io/images/congress/450x550/{}.jpg"


def match(name, legislators):
    n = name.lower().replace(".", "").strip()
    hits = []
    for x in legislators:
        nm = x["name"]
        forms = {nm.get("official_full", ""), f"{nm.get('first','')} {nm['last']}", f"{nm.get('nickname','')} {nm['last']}"}
        if n in {f.lower().replace(".", "").strip() for f in forms if f.strip()}:
            hits.append(x["id"]["bioguide"])
    return hits


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    try:
        legs = json.load(urllib.request.urlopen(LIST, timeout=60))
    except Exception as e:  # noqa: BLE001
        sys.exit(f"portraits: could not fetch the legislators list: {e}")
    res = []
    for name in sys.argv[2:]:
        h = match(name, legs)
        if len(h) != 1:
            res.append({"name": name, "photo": None, "why": "not a current member of Congress" if not h else f"ambiguous: {h}"}); continue
        f = f"{h[0]}.jpg"
        try:
            data = urllib.request.urlopen(PHOTO.format(h[0]), timeout=60).read()
            if data[:2] != b"\xff\xd8": raise ValueError("not a jpeg")
            open(os.path.join(out, f), "wb").write(data)
            res.append({"name": name, "photo": f, "why": f"bioguide {h[0]}"})
        except Exception as e:  # noqa: BLE001
            res.append({"name": name, "photo": None, "why": f"photo fetch failed: {e}"})
    print(json.dumps(res))


if __name__ == "__main__":
    main()
