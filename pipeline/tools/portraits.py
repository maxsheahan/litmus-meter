#!/usr/bin/env python3
"""Portraits for the people in a deep-dive video (story-deepdive.html faces, thumb_card.mjs).

Picture ladder (Max 2026-12-13, "not going to generate images of people. It would just be like our graphics"):
  1. a frame from footage of the moment (chosen by the run, not here);
  2. an official portrait: Congress, current and former (public domain, unitedstates.github.io/images by bioguide id);
  3. the person's lead photo on Wikipedia when Wikimedia Commons marks it free to use (public domain, CC0, CC BY,
     CC BY-SA), with its credit kept in credits.json for the video description; official White House, cabinet,
     governor and mayor portraits usually come in this way;
  4. no photo: the card shows the name in big type (the floor; never an empty box, never a generated face).
Never a generated image of a real person or a real event.

Usage: python3 portraits.py <out-dir> "John Thune" "Mike Johnson" ...
Prints JSON [{"name", "photo" (file name in out-dir) or null, "why", "credit"}] and writes <out-dir>/credits.json.
Exit 1 only when the Congress list cannot be fetched.
Portraits for the people in a deep-dive video (story-deepdive.html faces, thumb_card.mjs).

Picture ladder (Max 2026-12-13, "not going to generate images of people. It would just be like our graphics"):
  1. a frame from footage of the moment (chosen by the run, not here);
  2. an official portrait: Congress, current and former (public domain, unitedstates.github.io/images by bioguide id);
  3. the person's lead photo on Wikipedia when Wikimedia Commons marks it free to use (public domain, CC0, CC BY,
     CC BY-SA), with its credit kept in credits.json for the video description; official White House, cabinet,
     governor and mayor portraits usually come in this way;
  4. no photo: the card shows the name in big type (the floor; never an empty box, never a generated face).
Never a generated image of a real person or a real event.

Usage: python3 portraits.py <out-dir> "John Thune" "Mike Johnson" ...
Prints JSON [{"name", "photo" (file name in out-dir) or null, "why", "credit"}] and writes <out-dir>/credits.json.
Exit 1 only when the Congress list cannot be fetched.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

LIST = "https://unitedstates.github.io/congress-legislators/legislators-current.json"
HIST = "https://unitedstates.github.io/congress-legislators/legislators-historical.json"
UA = {"User-Agent": "LITMUS-pipeline/1.0 (news video portraits)"}
FREE = re.compile(r"public domain|^pd|cc0|cc by", re.I)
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


def get(url, timeout=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()


def commons(name, out):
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
        try:
            legs += json.load(urllib.request.urlopen(HIST, timeout=90))  # former members (e.g. JD Vance)
        except Exception:  # noqa: BLE001
            pass
    except Exception as e:  # noqa: BLE001
        sys.exit(f"portraits: could not fetch the legislators list: {e}")
    res = []
    for name in sys.argv[2:]:
        h = match(name, legs)
        if len(h) > 1:
            h = h[-1:]  # current list first, so the last hit is the most recent record
        if len(h) != 1:
            f, why = commons(name, out)
            res.append({"name": name, "photo": f, "why": "Wikimedia Commons, free to use" if f else f"not in Congress; {why}",
                        "credit": why if f else None}); continue
        f = f"{h[0]}.jpg"
        try:
            data = urllib.request.urlopen(PHOTO.format(h[0]), timeout=60).read()
            if data[:2] != b"\xff\xd8": raise ValueError("not a jpeg")
            open(os.path.join(out, f), "wb").write(data)
            res.append({"name": name, "photo": f, "why": f"bioguide {h[0]}", "credit": None})
        except Exception as e:  # noqa: BLE001
            res.append({"name": name, "photo": None, "why": f"photo fetch failed: {e}"})
    json.dump([{"name": r["name"], "credit": r["credit"]} for r in res if r.get("credit")], open(os.path.join(out, "credits.json"), "w"), indent=1)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
