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
3. (2026-12-13, Max's picture ladder) the person's Wikipedia lead photo when its Wikimedia Commons page marks it free to
   use (public domain, CC0, CC BY, CC BY-SA); its credit goes in <out-dir>/credits.json for the video description.
   The Commons query APIs answer 429 to cloud boxes, so the license is read from the file page and the file comes from
   a standard thumbnail size, with retries.
Anyone else gets no photo: the card shows the name in big type. Never a generated image of a real person or event.

Usage: python3 portraits.py <out-dir> "John Thune" "Mike Johnson" "Rick Scott" ...
Prints JSON [{"name", "photo" (file name in out-dir) or null, "why"}]. Exit 1 only when the list cannot be fetched.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "LITMUS-pipeline/1.0 (news video portraits)"}
FREE = re.compile(r"public domain|^pd|cc0|cc by", re.I)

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


def get(url, timeout=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()


def commons(name, out, tries=3):
    for k in range(tries):  # Wikimedia answers 429 to cloud boxes now and then; it clears within seconds
        f, why = _commons(name, out)
        if f or "429" not in why:
            return f, why
        time.sleep(8 * (k + 1))
    return f, why


def _commons(name, out):
    """Rung 3: the Wikipedia lead image, only when its Commons page marks it free to use. Returns (file, credit) or
    (None, why). The Commons and Wikipedia query APIs answer 429 to cloud boxes (measured 2026-12-12/13), so the license
    and author are read from the Commons file page itself, and the file comes from upload.wikimedia.org."""
    try:
        summ = json.loads(get("https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(name.replace(" ", "_"))))
        src = (summ.get("originalimage") or {}).get("source") or ""
        m = re.search(r"/commons/(?:thumb/)?([0-9a-f])/([0-9a-f]{2})/([^/?]+)", src)
        if not m:
            return None, "no Commons lead image on Wikipedia"
        a, ab, fn = m.groups()
        page = get("https://commons.wikimedia.org/wiki/File:" + fn).decode("utf-8", "replace")
        lic = re.search(r'licensetpl&#95;short"[^>]*>([^<]*)', page)
        lic = lic.group(1).strip() if lic else ""
        if not FREE.search(lic) and "public domain" not in page.lower()[:200000]:
            return None, f"Commons license {lic or 'unknown'!r} is not free to use"
        au = re.search(r'licensetpl&#95;attr"[^>]*>(.*?)</div>', page, re.S)
        artist = re.sub(r"<[^>]+>", "", au.group(1)).strip() if au else ""
        data, last = None, None
        # standard thumbnail sizes (Wikimedia asks for these; it answers 429 now and then), with backoff, then the original
        for attempt, url in enumerate([f"https://upload.wikimedia.org/wikipedia/commons/thumb/{a}/{ab}/{fn}/{w}px-{fn}"
                                       for w in (960, 1280, 960, 500)] + [f"https://upload.wikimedia.org/wikipedia/commons/{a}/{ab}/{fn}"]):
            try:
                data = get(url, timeout=120); break
            except Exception as e:  # noqa: BLE001
                last = e; time.sleep(2 * (attempt + 1))
        if data is None:
            return None, f"Commons download refused: {last}"
        if data[:2] != b"\xff\xd8":
            return None, "Commons file is not a jpeg"
        f = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-") + ".jpg"
        path = os.path.join(out, f)
        open(path, "wb").write(data)
        if len(data) > 2_000_000:  # keep run folders small: 900 px wide is plenty for a 1080 card
            tmp = path + ".s.jpg"
            if os.system(f"ffmpeg -v error -y -i '{path}' -vf scale=900:-2 -q:v 3 '{tmp}'") == 0:
                os.replace(tmp, path)
        return f, f"{artist or 'Wikimedia Commons'}, {lic or 'public domain'}, via Wikimedia Commons (https://commons.wikimedia.org/wiki/File:{fn})"
    except Exception as e:  # noqa: BLE001
        return None, f"Commons lookup failed: {e}"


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
            f, why = commons(name, out)
            if f:
                res.append({"name": name, "photo": f, "why": "Wikimedia Commons, free to use", "credit": why}); continue
            res.append({"name": name, "photo": None, "why": ("not in Congress, no official portrait; " + why) if not h else f"ambiguous: {h}"}); continue
        f = f"{h[0]}.jpg"
        try:
            open(os.path.join(out, f), "wb").write(fetch(PHOTO.format(h[0])))
            res.append({"name": name, "photo": f, "why": f"{src} {h[0]}"})
        except Exception as e:  # noqa: BLE001
            res.append({"name": name, "photo": None, "why": f"photo fetch failed: {e}"})
    json.dump([{"name": r["name"], "credit": r["credit"]} for r in res if r.get("credit")], open(os.path.join(out, "credits.json"), "w"), indent=1)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
