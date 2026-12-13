#!/usr/bin/env python3
"""Official portraits for the people in a deep-dive video (story-deepdive.html faces, thumb_card.mjs lineup).

Sources, in order (all public domain, U.S. government works):
1. OFFICIAL: White House official portraits for the president and vice president (whitehouse.gov/administration).
   Added 2026-12-13: the Vance G20 deep dive had no photo for Vance or Trump, so its thumbnail fell back to a video frame
   and Max called it out ("Deep dive sucks too").
2. Current members of Congress, then former members (legislators-historical: a cabinet secretary or the vice president
   who served in Congress, e.g. Vance, Mullin), from the congressional photo set (unitedstates.github.io/images, keyed
   by bioguide id). bioguide.congress.gov answers 404 for photos and Wikimedia rate-limits the cloud (measured
   2026-12-12), so those are not used.
Anyone else gets no photo: the card shows the name alone. Names, never jobs.

Usage: python3 portraits.py <out-dir> "John Thune" "Mike Johnson" "Rick Scott" ...
Prints JSON [{"name", "photo" (file name in out-dir) or null, "why"}]. Exit 1 only when the list cannot be fetched.
"""
import json, os, re, sys, urllib.request

LIST = "https://unitedstates.github.io/congress-legislators/legislators-current.json"
HIST = "https://unitedstates.github.io/congress-legislators/legislators-historical.json"
WH = "https://www.whitehouse.gov/wp-content/uploads/"
OFFICIAL = {  # lower-case full name -> official portrait (check the administration page when an office changes hands)
    "donald trump": WH + "2026/01/President-Donald-Trump-Official-Presidential-Portrait.png-1-1.jpg",
    "donald j trump": WH + "2026/01/President-Donald-Trump-Official-Presidential-Portrait.png-1-1.jpg",
    "jd vance": WH + "2025/01/JD-Vance.jpg",
    "j d vance": WH + "2025/01/JD-Vance.jpg",
}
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


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (litmus portraits)"})
    data = urllib.request.urlopen(req, timeout=60).read()
    if data[:2] != b"\xff\xd8": raise ValueError("not a jpeg")
    return data


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    try:
        legs = json.load(urllib.request.urlopen(LIST, timeout=60))
    except Exception as e:  # noqa: BLE001
        sys.exit(f"portraits: could not fetch the legislators list: {e}")
    hist = None
    res = []
    for name in sys.argv[2:]:
        key = name.lower().replace(".", "").strip()
        if key in OFFICIAL:
            f = re.sub(r"[^a-z]+", "-", key) + ".jpg"
            try:
                open(os.path.join(out, f), "wb").write(fetch(OFFICIAL[key]))
                res.append({"name": name, "photo": f, "why": "White House official portrait"}); continue
            except Exception as e:  # noqa: BLE001
                why = f"official portrait fetch failed: {e}"
        h = match(name, legs); src = "bioguide"
        if not h:
            if hist is None:
                try: hist = json.load(urllib.request.urlopen(HIST, timeout=120))
                except Exception:  # noqa: BLE001
                    hist = []
            h = match(name, hist); src = "bioguide (former member)"
        if len(h) != 1:
            res.append({"name": name, "photo": None, "why": "not a member of Congress, past or present, and no official portrait" if not h else f"ambiguous: {h}"}); continue
        f = f"{h[0]}.jpg"
        try:
            open(os.path.join(out, f), "wb").write(fetch(PHOTO.format(h[0])))
            res.append({"name": name, "photo": f, "why": f"{src} {h[0]}"})
        except Exception as e:  # noqa: BLE001
            res.append({"name": name, "photo": None, "why": f"photo fetch failed: {e}"})
    print(json.dumps(res))


if __name__ == "__main__":
    main()
