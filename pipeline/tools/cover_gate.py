#!/usr/bin/env python3
"""The TikTok cover variety gate. Needs Pillow.

Max, 2026-12-17: "with TikTok, we need different looking thumbnails for every video that we put up, because I told you
this." On 2026-12-17 the Axios, CBS and Cantor/Bessent covers were the same face, the same dark card and the same orange
tag, so the profile grid read as one video five times. A cover is refused when it looks too much like ANY cover staged or
posted in the last WINDOW_DAYS days. "Looks like" is measured, never judged:

  fingerprint of a cover = the 1080x1440 centre of the 1080x1920 file (the part TikTok's grid keeps, profiles.json
  tiktok_cover_box), reduced to
    dhash   256-bit difference hash of the 17x16 greyscale: where the light and dark shapes sit
    hist    64-bin colour histogram (4 levels per channel): the dominant colours, as shares of the pixels
    look    layout|theme|arrange, read from <thumb>.stamp.json (thumb_card.mjs writes it): the layout template

  A cover is TOO SIMILAR to an earlier one (any rule is enough; thresholds are measured on the real covers, 2026-12-17:
  the Warren covers sit at 43 to 69 bits and 0.96+ colour overlap, every genuinely different pair at 93+ bits and
  <= 0.79 overlap; a recolour of one card in the orange or teal theme sits at 0.55 to 0.62 overlap):
    R1  dhash distance <= 80 of 256 bits AND colour overlap >= 0.70   same picture in nearly the same colours
    R2  same look AND colour overlap >= 0.75                          same template in the same palette
    R3  colour overlap >= 0.90 AND dhash distance <= 110              same colours and nearly the same shapes

  cover_gate.py check   --cover C [--id ID] [--day D] [--registry covers.json] [--stamp S]   exit 1 = TOO SIMILAR
  cover_gate.py add     --cover C --id ID --day D [--registry covers.json] [--stamp S] [--look L]   record it (seed a posted cover)
  cover_gate.py suggest --layout L [--day D] [--registry ...]                               unused looks in the window

The registry is the "covers" list inside pipeline/ledger/videos.json (videos_page.py stage checks and fills it, verify
re-checks every cover on the page). Pass --registry to use a standalone JSON file with a "covers" list.
"""
import argparse, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WINDOW_DAYS = 14
HASH_SAME = 80        # R1, bits of 256
HASH_NEAR = 110       # R3
OVERLAP_SHAPE = 0.70  # R1
OVERLAP_LOOK = 0.75   # R2
OVERLAP_NEAR = 0.90   # R3
THEMES = ("ink", "orange", "teal", "cream", "blue")
LAYOUT_ARRANGES = {"deepdive": ("plain", "flip")}


def cover_box():
    P = json.load(open(os.path.join(HERE, "..", "analysis", "safe-areas", "profiles.json")))["tiktok_cover_box"]
    return P["x0"], P["y0"], P["x1"], P["y1"]


def _pixels(im):
    return list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())


def fingerprint(path, stamp=None):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    if im.size == (1080, 1920):
        im = im.crop(cover_box())
    g = _pixels(im.convert("L").resize((17, 16), Image.LANCZOS))
    bits = 0
    for y in range(16):
        for x in range(16):
            bits = (bits << 1) | (g[y * 17 + x] > g[y * 17 + x + 1])
    h = [0] * 64
    for r, gg, b in _pixels(im.resize((64, 64), Image.LANCZOS)):
        h[(r >> 6) * 16 + (gg >> 6) * 4 + (b >> 6)] += 1
    n = sum(h)
    return {"dhash": f"{bits:064x}", "hist": [round(v / n, 4) for v in h], "look": read_look(path, stamp)}


def read_look(path, stamp=None):
    """layout|theme|arrange from the stamp thumb_card.mjs wrote beside thumb.jpg (the cover is thumb-tiktok-cover.jpg or
    thumb-tiktok.jpg in the same folder). No stamp = 'unknown', which never equals another look."""
    d = os.path.dirname(os.path.abspath(path))
    for c in [stamp] if stamp else [os.path.join(d, "thumb.jpg.stamp.json"), os.path.join(d, "thumb.stamp.json")]:
        if c and os.path.isfile(c):
            try:
                s = json.load(open(c))
            except ValueError:
                continue
            if s.get("look"):
                return s["look"]
            if s.get("layout"):  # a stamp from before themes existed: the dark card, plain
                return f"{s['layout']}|ink|plain"
    return "unknown"


def distance(a, b):
    return bin(int(a["dhash"], 16) ^ int(b["dhash"], 16)).count("1")


def overlap(a, b):
    return sum(min(x, y) for x, y in zip(a["hist"], b["hist"]))


def similar(a, b):
    """The reasons cover a is too close to cover b (empty = different enough)."""
    d, o = distance(a, b), overlap(a, b)
    same_look = a["look"] == b["look"] and a["look"] != "unknown"
    why = []
    if d <= HASH_SAME and o >= OVERLAP_SHAPE:
        why.append(f"same picture: {d} of 256 hash bits differ (needs more than {HASH_SAME}) in nearly the same colours (overlap {o:.2f}, needs under {OVERLAP_SHAPE})")
    if same_look and o >= OVERLAP_LOOK:
        why.append(f"same look {a['look']} in the same colours: overlap {o:.2f} (needs under {OVERLAP_LOOK})")
    if o >= OVERLAP_NEAR and d <= HASH_NEAR:
        why.append(f"same colours (overlap {o:.2f}) and nearly the same shapes ({d} bits): needs overlap under {OVERLAP_NEAR} or more than {HASH_NEAR} bits")
    return why


def in_window(day, today, window=WINDOW_DAYS):
    try:
        a, b = datetime.date.fromisoformat(day), datetime.date.fromisoformat(today)
    except (TypeError, ValueError):
        return True  # an undated cover is compared, never skipped
    return abs((b - a).days) <= window


def problems(fp, prior, day, own_id=None, window=WINDOW_DAYS):
    """Refusals for one cover against the earlier covers [{id, day, look, dhash, hist}] inside the window."""
    out = []
    for p in prior:
        if p.get("id") == own_id or not in_window(p.get("day"), day, window):
            continue
        why = similar(fp, p)
        if why:
            out.append(f"cover too close to {p.get('id')} ({p.get('day')}): " + "; ".join(why))
    return out


def free_looks(layout, prior, day, window=WINDOW_DAYS):
    used = {p.get("look") for p in prior if in_window(p.get("day"), day, window)}
    arr = LAYOUT_ARRANGES.get(layout, ("plain",))
    return [f"{layout}|{t}|{a}" for t in THEMES for a in arr if f"{layout}|{t}|{a}" not in used]


def load_registry(path):
    return json.load(open(path)).get("covers", []) if path and os.path.isfile(path) else []


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "add"):
        s = sub.add_parser(name)
        s.add_argument("--cover", required=True); s.add_argument("--id"); s.add_argument("--stamp"); s.add_argument("--look")
        s.add_argument("--day", default=datetime.date.today().isoformat()); s.add_argument("--registry")
    g = sub.add_parser("suggest"); g.add_argument("--layout", required=True); g.add_argument("--day", default=datetime.date.today().isoformat()); g.add_argument("--registry")
    a = ap.parse_args(argv)
    reg = a.registry or os.path.join(HERE, "..", "ledger", "videos.json")
    prior = load_registry(reg)
    if a.cmd == "suggest":
        print("\n".join(free_looks(a.layout, prior, a.day)) or "no free look in the window: widen the variants"); return 0
    fp = fingerprint(a.cover, a.stamp)
    if a.look:
        fp["look"] = a.look
    if a.cmd == "check":
        bad = problems(fp, prior, a.day, a.id)
        if a.stamp and not a.look:  # staging reads the stamp beside the cover, never --stamp: say now what it will say (12-31: this said ok, then two covers were refused)
            bad += [b for b in problems(fingerprint(a.cover), prior, a.day, a.id) if b not in bad]
        print("TOO SIMILAR: " + " | ".join(bad) if bad else f"ok ({fp['look']})"); return 1 if bad else 0
    data = json.load(open(reg)) if os.path.isfile(reg) else {"version": 1, "entries": []}
    data["covers"] = [c for c in data.get("covers", []) if c.get("id") != a.id] + [dict(fp, id=a.id, day=a.day)]
    json.dump(data, open(reg, "w"), indent=1, sort_keys=True); open(reg, "a").write("\n"); print(f"added {a.id}"); return 0


if __name__ == "__main__":
    sys.exit(main())
