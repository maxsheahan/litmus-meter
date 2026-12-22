#!/usr/bin/env python3
"""The ONE TikTok cover: renderer and gate. Every cut uses it (Deep Dive 30 s cuts, trend cuts, interview Shorts).

Max, 2026-12-21: "Do we have a rule or workflow for TikTok cover images? Because they're coming out wildly
inconsistently sized." The covers were hand-made per cut: a face filling the frame (Easter cover-face.jpg), a headline
card with no face (graveyard), a card scaled into a 1080x1920 frame (Cuba, Melania). And TikTok's "add cover from
photo" editor is a 3:4 frame: a 1080x1920 cover is letterboxed with grey bars and its top is cut (Max's screenshot,
12-21 11:54 AM PT). So the cover is 1080x1440 (3:4) and its layout never moves:

  photo     y 0-920      a real face (footage frame or official portrait), scaled so hair-top-to-chin is FACE_H px,
                         hair top at y FACE_TOP, face centred at x 540; a source too narrow to fill the width is
                         extended with its own blurred, darkened copy; fades into the ink panel from y 700
  tag       y 48-106     optional series tag in an orange pill, TAG_PX ink type (TAGS: "Daily Deep Dive", Max 12-21
                         picked it for every Deep Dive: the house cover plus the tag, face and words from the cold open)
  name      y 950        NAME · SOURCE, orange, NAME_PX, uppercase, one line
  quote     y 1015-1290  the speaker's own words in quote marks, white, auto-fit QUOTE_MIN-QUOTE_MAX px, at most 3 lines
  question  QUESTION_GAP px under the quote, ending by y 1410: the cut's question, cream, QUESTION_PX, at most 2 lines
  margins   x 70-1010    every word; nothing within 30 px of the bottom

LAYOUTS (Max 12-21 1:19 PM PT: "It's the picture and then the orange and then the quote. They all look identical." /
"if we put too many that have the same cover, they're going to think we're a bot."). Same 1080x1440, same gate, four
fixed layouts, picked per story; `check --recent` refuses a layout used by either of the last two posted covers:
  house   (default) one face, NAME · SOURCE, the words, the question            one speaker, any story
  split   two faces in black and white filling their halves, same head size and eye line, a slanted orange band
          with the question, each name and a verbatim fragment of their words  two sides (Trump vs Díaz-Canel)
  quote   cream page, the words huge in black, the face in a small orange-ringed circle, name and role
                                                                                 one sharp line
  number  orange page, a huge "N of M" from the page, the finding in 2-3 lines, 1-2 small faces
                                                                                 a striking count
Every quoted fragment must appear word for word in "said" (the speaker's full sentence as recorded): … marks a cut.

One-shot: the 12-20 Kennedy homework cover (face on top at a modest size, orange name line, big white quote).
Anti-patterns (each fails here): face filling the frame (Easter cover-face.jpg: no fixed face size), no face
(graveyard headline card), a card shrunk into 1080x1920 (Cuba, Melania), any 9:16 file (letterboxed by TikTok).

  tiktok_cover.py render cover.json out.jpg   writes out.jpg and out.jpg.stamp.json (exit 1 = spec can't be met)
  tiktok_cover.py production production.json out.jpg   the full Deep Dive video's cover, from production.json's
                                              "tiktok_cover" block, or else from cold_open (still + quote + label)
                                              and a title that ends in "?"
  tiktok_cover.py check  out.jpg              exit 1 = off-spec (not 1080x1440, no stamp, stamp doesn't match the
                                              pixels, or any size/position off the spec)

cover.json: {"photo": "<path, relative to cover.json>",
             "face": {"cx": <x of the face centre>, "top": <y of the hair top>, "chin": <y of the chin>}  (source px;
                     optional: left out, the face is found with OpenCV's frontal-face detector, pip opencv-python-headless),
             "name": "Pete Hegseth", "source": "On X", "quote": "Wake up.", "question": "Who dropped Easter in Minnesota?"}
Needs Pillow and the Inter fonts (fonts-inter: /usr/share/fonts/opentype/inter) or --fonts <dir with Inter-*.otf>.
"""
import argparse, json, os, re, sys

W, H = 1080, 1440
SPEC = "litmus.tiktok-cover/1"
FACE_H, FACE_TOP, FACE_CX = 400, 120, 540
PHOTO_BOTTOM, FADE_FROM, FEATHER = 920, 700, 70
MIN_PHOTO_W = 0.45  # the face-scaled photo must cover at least this share of the width (else find a wider frame)
X0, X1 = 70, 1010
NAME_Y, NAME_PX = 950, 44
QUOTE_Y, QUOTE_BOTTOM, QUOTE_MIN, QUOTE_MAX, QUOTE_LINES, QUOTE_LH = 1015, 1290, 64, 96, 3, 1.08
QUESTION_GAP, QUESTION_BOTTOM, QUESTION_PX, QUESTION_LINES, QUESTION_LH = 28, 1410, 42, 2, 1.18
LAYOUTS = ("house", "split", "quote", "number")
TAG_X, TAG_Y, TAG_PX, TAG_H, TAGS = 70, 48, 34, 58, ("Daily Deep Dive",)
INK, ORANGE, WHITE, CREAM = (11, 12, 16), (255, 138, 31), (255, 255, 255), (241, 237, 228)
FONT_DIRS = ["/usr/share/fonts/opentype/inter"]
DHASH_MAX = 12  # bits of 256 the pixels may drift from the stamp (the project mount re-encodes JPEGs)


def font(weight, px, fonts=None):
    from PIL import ImageFont
    for d in ([fonts] if fonts else []) + FONT_DIRS:
        p = os.path.join(d, f"Inter-{weight}.otf")
        if os.path.isfile(p):
            return ImageFont.truetype(p, px)
    raise SystemExit(f"Inter-{weight}.otf not found (install fonts-inter or pass --fonts)")


def wrap(draw, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=f) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def fits(draw, lines, f, width):
    return all(draw.textlength(l, font=f) <= width for l in lines)


def dhash(im):
    from PIL import Image
    g = im.convert("L").resize((17, 16), Image.LANCZOS)
    px = g.load()
    bits = 0
    for y in range(16):
        for x in range(16):
            bits = (bits << 1) | (px[x, y] > px[x + 1, y])
    return f"{bits:064x}"


def auto_face(img):
    """{"cx", "top", "chin"} of the largest frontal face, or None. The detector's box runs brow to chin; the hair top
    sits ~0.38 box heights above it and the chin ~0.97 below its top (fitted on the 12-21 Hegseth and Trump portraits)."""
    try:
        import cv2, numpy as np
    except ImportError:
        raise SystemExit('no "face" in cover.json and OpenCV is missing: pip install opencv-python-headless==4.10.0.84, or give face {cx, top, chin}')
    g = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    found = det.detectMultiScale(g, 1.1, 5, minSize=(max(40, g.shape[1] // 12),) * 2)
    if len(found) == 0:
        return None
    x, y, w, h = (int(v) for v in max(found, key=lambda r: r[2] * r[3]))
    return {"cx": x + w / 2, "top": y - 0.38 * h, "chin": y + 0.97 * h}


def _norm(t):
    return " ".join(re.findall(r"[a-z0-9']+", str(t).lower().replace("\u2019", "'")))


def verbatim_errors(quote, said, who="quote"):
    """Each piece of the quote (… or ... marks a cut) must be in what the speaker said, word for word."""
    if not str(said or "").strip():
        return [f'{who}: "said" missing (the speaker\'s full sentence, so the cover\'s words can be checked word for word)']
    pieces = [x for x in re.split(r"\u2026|\.\.\.", str(quote)) if _norm(x)]
    bad = [x.strip() for x in pieces if f" {_norm(x)} " not in f" {_norm(said)} "]
    return [f'{who}: "{b}" is not word for word in what was said ("{said}")' for b in bad]


def story_errors(d):
    st = d.get("story") or {}
    if not (isinstance(st.get("who"), list) and st["who"] and isinstance(st.get("what"), list) and st["what"]):
        return ['story missing: cover.json needs "story": {"who": [last names of the people], "what": [the thing, in '
                'plain words, e.g. "Red Cross", "library"]}; the cover rubric checks the cover shows them']
    return []


def errors_in(d):
    lay = d.get("layout", "house")
    if lay not in LAYOUTS:
        return [f"layout must be one of {', '.join(LAYOUTS)}"]
    if lay != "house":
        return story_errors(d) + alt_errors(d)
    e = story_errors(d)
    for k in ("photo", "name", "source", "quote", "question"):
        if not str(d.get(k) or "").strip():
            e.append(f"{k} missing")
    f = d.get("face") or {}
    if f and not all(isinstance(f.get(k), (int, float)) for k in ("cx", "top", "chin")):
        e.append("face needs cx, top, chin (source pixels: face centre x, hair top y, chin y)")
    elif f and f["chin"] - f["top"] < 60:
        e.append("face: chin must be at least 60 px below the hair top in the source")
    q = str(d.get("quote") or "")
    if q and (q[0] in "\"“'" or q[-1] in "\"”'"):
        e.append("quote: give the words without quote marks (the renderer adds them)")
    if d.get("tag") not in (None, "") and d["tag"] not in TAGS:
        e.append(f"tag must be one of {', '.join(TAGS)} or left out")
    if str(d.get("question") or "").strip() and str(d["question"]).strip()[-1] != "?":
        e.append("question must end with ?")
    if q:
        e += verbatim_errors(q, d.get("said"))
    return e


def render(cfg_path, out, fonts=None):
    from PIL import Image, ImageChops, ImageDraw, ImageFilter
    d = json.load(open(cfg_path))
    errs = errors_in(d)
    if errs:
        return errs
    if d.get("layout", "house") != "house":
        return render_alt(d, os.path.dirname(os.path.abspath(cfg_path)), out, fonts)
    photo = os.path.join(os.path.dirname(os.path.abspath(cfg_path)), d["photo"])
    if not os.path.isfile(photo):
        return [f"photo {photo} not found"]
    src = Image.open(photo).convert("RGB")
    fc = d.get("face") or auto_face(src)
    if not fc:
        return ["face: no face found in the photo; use a frontal frame or give face {cx, top, chin}"]
    s = FACE_H / (fc["chin"] - fc["top"])
    sw, sh = round(src.width * s), round(src.height * s)
    fg = src.resize((sw, sh), Image.LANCZOS)
    ox, oy = round(FACE_CX - fc["cx"] * s), round(FACE_TOP - fc["top"] * s)
    # the photo band: the face-scaled photo, its edge pixels stretched out to fill the band, blurred and darkened (a
    # narrow portrait gets a seamless ground, never a ghost copy of the face), then the sharp photo on top
    import numpy as np
    arr = np.asarray(fg)
    l, t = max(0, ox), max(0, oy)
    cx0, cy0 = max(0, -ox), max(0, -oy)
    crop = arr[cy0:cy0 + PHOTO_BOTTOM - t, cx0:cx0 + W - l]
    pad = ((t, max(0, PHOTO_BOTTOM - t - crop.shape[0])), (l, max(0, W - l - crop.shape[1])), (0, 0))
    bg = Image.fromarray(np.pad(crop, pad, mode="edge")[:PHOTO_BOTTOM, :W])
    small = bg.resize((W // 4, PHOTO_BOTTOM // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    bg = Image.blend(small.resize((W, PHOTO_BOTTOM), Image.BILINEAR), Image.new("RGB", (W, PHOTO_BOTTOM), INK), 0.35)
    band = bg.copy()
    mask = Image.new("L", (sw, sh), 255)
    ramp = [round(255 * (i / FEATHER) ** 1.5) for i in range(FEATHER)]
    for edge, on in (("l", ox > 0), ("r", ox + sw < W), ("t", oy > 0), ("b", oy + sh < PHOTO_BOTTOM)):  # feather photo edges inside the band
        if not on:
            continue
        m = Image.new("L", (sw, sh), 255)
        md = ImageDraw.Draw(m)
        for i, v in enumerate(ramp):
            if edge == "l":
                md.line([(i, 0), (i, sh)], fill=v)
            elif edge == "r":
                md.line([(sw - 1 - i, 0), (sw - 1 - i, sh)], fill=v)
            elif edge == "t":
                md.line([(0, i), (sw, i)], fill=v)
            else:
                md.line([(0, sh - 1 - i), (sw, sh - 1 - i)], fill=v)
        mask = ImageChops.multiply(mask, m)
    band.paste(fg, (ox, oy), mask)
    if (min(W, ox + sw) - max(0, ox)) < MIN_PHOTO_W * W:
        return [f"photo: at this face size it covers {min(W, ox + sw) - max(0, ox)} px of {W}; use a wider frame (at least {round(MIN_PHOTO_W * W)} px)"]
    im = Image.new("RGB", (W, H), INK)
    im.paste(band, (0, 0))
    fade = Image.new("L", (W, PHOTO_BOTTOM), 0)
    fd = ImageDraw.Draw(fade)
    for y in range(FADE_FROM, PHOTO_BOTTOM):
        fd.line([(0, y), (W, y)], fill=round(255 * ((y - FADE_FROM) / (PHOTO_BOTTOM - FADE_FROM)) ** 1.3))
    im.paste(Image.new("RGB", (W, PHOTO_BOTTOM), INK), (0, 0), fade)

    dr = ImageDraw.Draw(im)
    errs, boxes = [], {}
    if d.get("tag"):
        tf, tt = font("ExtraBold", TAG_PX, fonts), d["tag"].upper()
        tw = round(dr.textlength(tt, font=tf))
        dr.rounded_rectangle([TAG_X, TAG_Y, TAG_X + tw + 36, TAG_Y + TAG_H], 10, fill=ORANGE)
        dr.text((TAG_X + 18, TAG_Y + 9), tt, font=tf, fill=INK)
        boxes["tag"] = [TAG_X, TAG_Y, TAG_X + tw + 36, TAG_Y + TAG_H]
    name = f"{d['name'].strip()} · {d['source'].strip()}".upper()
    nf = font("Bold", NAME_PX, fonts)
    if dr.textlength(name, font=nf) > X1 - X0:
        errs.append(f"name line '{name}' is wider than {X1 - X0} px at {NAME_PX} px: shorten the source")
    dr.text((X0, NAME_Y), name, font=nf, fill=ORANGE)
    boxes["name"] = list(dr.textbbox((X0, NAME_Y), name, font=nf))

    quote = f"\u201c{d['quote'].strip()}\u201d"
    qpx, ql = None, None
    for px in range(QUOTE_MAX, QUOTE_MIN - 1, -2):
        f = font("ExtraBold", px, fonts)
        lines = wrap(dr, quote, f, X1 - X0)
        if len(lines) <= QUOTE_LINES and fits(dr, lines, f, X1 - X0) and QUOTE_Y + len(lines) * px * QUOTE_LH <= QUOTE_BOTTOM:
            qpx, ql = px, lines
            break
    if qpx is None:
        errs.append(f"quote doesn't fit {QUOTE_LINES} lines at {QUOTE_MIN} px: cut it (… marks a cut)")
        qpx, ql = QUOTE_MIN, wrap(dr, quote, font("ExtraBold", QUOTE_MIN, fonts), X1 - X0)
    qf = font("ExtraBold", qpx, fonts)
    for i, l in enumerate(ql):
        dr.text((X0, QUOTE_Y + round(i * qpx * QUOTE_LH)), l, font=qf, fill=WHITE)
    boxes["quote"] = [X0, QUOTE_Y, X0 + max(round(dr.textlength(l, font=qf)) for l in ql), QUOTE_Y + round(len(ql) * qpx * QUOTE_LH)]

    af = font("SemiBold", QUESTION_PX, fonts)
    al = wrap(dr, d["question"].strip(), af, X1 - X0)
    if len(al) > QUESTION_LINES or not fits(dr, al, af, X1 - X0):
        errs.append(f"question runs past {QUESTION_LINES} lines at {QUESTION_PX} px: shorten it")
    qy = boxes["quote"][3] + QUESTION_GAP
    for i, l in enumerate(al):
        dr.text((X0, qy + round(i * QUESTION_PX * QUESTION_LH)), l, font=af, fill=CREAM)
    boxes["question"] = [X0, qy, X0 + max(round(dr.textlength(l, font=af)) for l in al), qy + round(len(al) * QUESTION_PX * QUESTION_LH)]
    if errs:
        return errs
    im.save(out, quality=92)
    stamp = {"spec": SPEC, "layout": "house", "said": d.get("said"), "size": [W, H], "face": {"h": FACE_H, "top": FACE_TOP, "cx": FACE_CX, "scale": round(s, 4),
                                                      "from": "cover.json" if d.get("face") else "detector"},
             "tag": d.get("tag") or None, "name_px": NAME_PX, "quote_px": qpx, "quote_lines": len(ql), "question_px": QUESTION_PX,
             "question_lines": len(al), "boxes": boxes, "text": {"name": name, "quote": quote, "question": d["question"].strip()}, "story": d.get("story"),
             "dhash": dhash(Image.open(out))}
    json.dump(stamp, open(out + ".stamp.json", "w"), indent=1)
    return []


LEDGER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ledger", "tiktok-covers.json")


def ledger_layouts(path=None):
    """Layouts of the covers recorded as posted, newest first."""
    path = path or LEDGER
    if not os.path.isfile(path):
        return []
    return [c["layout"] for c in sorted(json.load(open(path)).get("covers", []), key=lambda c: c["day"], reverse=True)]


def record(cover, cid, day, path=None):
    path = path or LEDGER
    st = json.load(open(cover + ".stamp.json"))
    data = json.load(open(path)) if os.path.isfile(path) else {"covers": []}
    data["covers"] = [c for c in data["covers"] if c["id"] != cid] + [{"id": cid, "day": day, "layout": st.get("layout", "house")}]
    json.dump(data, open(path, "w"), indent=1)
    open(path, "a").write("\n")


def check_for_cut(path):
    """The gate the cut routes run: on spec, and (except a Daily Deep Dive cover, which Max fixed as house + tag on
    12-21) no layout repeat with the last two covers in the ledger."""
    sp = path + ".stamp.json"
    tag = json.load(open(sp)).get("tag") if os.path.isfile(sp) else None
    return check(path, recent_layouts=() if tag else ledger_layouts())


VAGUE = re.compile(r"\byour (feed|news|timeline|fyp|for you page)\b|\bthe other (number|side)\b|\bthis story\b|"
                   r"\bwhat (they|nobody|no one) (told|tells|tell) you\b|\byou won.?t believe\b|\bleft out\b|\bthe truth\b", re.I)


def _shown(st):
    """(every string drawn on the cover, the picture labels, the lead line) from a stamp."""
    T, lay = st.get("text") or {}, st.get("layout", "house")
    if lay == "split":
        sides = T.get("sides") or []
        labels = [x.get("name", "") for x in sides if x.get("kind", "person") != "place"]
        shown = [x.get(k, "") for x in sides for k in ("name", "quote")] + [T.get("question", ""), T.get("sub", "")]
        lead = T.get("question", "")
    elif lay == "number":
        labels = list(T.get("faces") or [])
        c = T.get("count") or {}
        shown = labels + [T.get("line", ""), f"{c.get('n')} of {c.get('of')}"]
        lead = T.get("line", "")
    elif lay == "quote":
        labels = [T.get("name", "")]
        shown = [T.get(k, "") for k in ("name", "role", "quote")]
        lead = T.get("quote", "")
    else:
        labels = [T.get("name", "")]
        shown = [T.get(k, "") for k in ("name", "quote", "question")]
        lead = T.get("quote", "")
    return shown, labels, lead


def rubric(st):
    """The cover rubric (Max 12-22: "we need a rubric for our covers because that one sucks. It doesn't mention the Red
    Cross, doesn't mention Trump, doesn't mention his library."). A stranger scrolling past must tell from the cover
    alone who the story is about and what happened. Every row must pass:
      R1 who named      every story.who name is written on the cover
      R2 who pictured   every story.who name labels a face on the cover (a photo of them, not just the name)
      R3 what named     every story.what term is written on the cover
      R4 lead is plain  the biggest line is not a vague teaser ("Did your feed tell you?", "the other number") unless
                        it names the who or the what itself
    Returns a list of failed rows (empty = pass)."""
    story = st.get("story") or {}
    if not story.get("who") or not story.get("what"):
        return ["rubric: the stamp has no story {who, what}: re-render with cover.json \"story\" (examples/tiktok-cover.md)"]
    shown, labels, lead = _shown(st)
    text = " " + _norm(" ".join(shown)) + " "
    lab = " " + _norm(" ".join(labels)) + " "
    e = []
    for w in story["who"]:
        if f" {_norm(w)} " not in text:
            e.append(f"R1 who named: '{w}' is not written on the cover")
        elif f" {_norm(w)} " not in lab:
            e.append(f"R2 who pictured: '{w}' labels no face on the cover: show their photo")
    for w in story["what"]:
        if f" {_norm(w)} " not in text:
            e.append(f"R3 what named: '{w}' is not written on the cover: say what the story is about in plain words")
    terms = [_norm(x) for x in story["who"] + story["what"]]
    if VAGUE.search(lead or "") and not any(f" {t} " in f" {_norm(lead)} " for t in terms):
        e.append(f"R4 lead is plain: '{lead}' is a teaser a stranger can't place: lead with who and what")
    return e


def check(path, stamp_path=None, recent=(), recent_layouts=()):
    """Reasons the cover is off-spec (empty = on spec). recent: the last posted covers (newest first); the layout may
    not repeat either of the last two."""
    from PIL import Image
    if not os.path.isfile(path):
        return [f"{path} not found"]
    im = Image.open(path)
    e = []
    if im.size != (W, H):
        r = "9:16, which TikTok's cover editor letterboxes and cuts" if im.size[0] * 16 == im.size[1] * 9 else f"{im.size[0]}x{im.size[1]}"
        e.append(f"cover must be {W}x{H} (3:4); this one is {r}")
    sp = stamp_path or path + ".stamp.json"
    if not os.path.isfile(sp):
        return e + [f"no stamp {os.path.basename(sp)}: render the cover with pipeline/tools/tiktok_cover.py render, never by hand"]
    st = json.load(open(sp))
    if st.get("spec") != SPEC:
        e.append(f"stamp spec {st.get('spec')} is not {SPEC}: re-render")
    if e:
        return e
    bits = bin(int(st["dhash"], 16) ^ int(dhash(im.convert("RGB")), 16)).count("1")
    if bits > DHASH_MAX:
        e.append(f"the pixels don't match the stamp ({bits} of 256 bits differ): the cover was edited after rendering")
    lay = st.get("layout", "house")
    e += rubric(st)
    for r in list(recent)[:2]:
        rs = r + ".stamp.json" if not r.endswith(".json") else r
        rl = json.load(open(rs)).get("layout", "house") if os.path.isfile(rs) else None
        if rl == lay:
            e.append(f"layout {lay} repeats {os.path.basename(r)}, one of the last two posted covers: pick another layout ({', '.join(x for x in LAYOUTS if x != lay)})")
    if lay in list(recent_layouts)[:2]:
        e.append(f"layout {lay} is one of the last two posted covers' layouts {list(recent_layouts)[:2]} (pipeline/ledger/tiktok-covers.json): pick another ({', '.join(x for x in LAYOUTS if x not in list(recent_layouts)[:2])})")
    if lay != "house":
        return e + alt_check(st)
    if "layout" in st:  # stamps from before the layouts (12-21 morning) carry no "said"
        e += verbatim_errors(st.get("text", {}).get("quote", "").strip("\u201c\u201d"), st.get("said"))
    f = st.get("face", {})
    if (f.get("h"), f.get("top"), f.get("cx")) != (FACE_H, FACE_TOP, FACE_CX):
        e.append(f"face {f.get('h')} px at y {f.get('top')}, x {f.get('cx')}: must be {FACE_H} px at y {FACE_TOP}, x {FACE_CX}")
    if st.get("name_px") != NAME_PX:
        e.append(f"name line {st.get('name_px')} px, must be {NAME_PX}")
    if st.get("question_px") != QUESTION_PX or not 1 <= st.get("question_lines", 0) <= QUESTION_LINES:
        e.append(f"question must be {QUESTION_PX} px on 1 to {QUESTION_LINES} lines")
    if not (QUOTE_MIN <= st.get("quote_px", 0) <= QUOTE_MAX) or not 1 <= st.get("quote_lines", 0) <= QUOTE_LINES:
        e.append(f"quote must be {QUOTE_MIN}-{QUOTE_MAX} px on 1 to {QUOTE_LINES} lines")
    B = st.get("boxes", {})
    if st.get("tag"):
        b = B.get("tag")
        if st["tag"] not in TAGS or not b or b[:2] != [TAG_X, TAG_Y] or b[3] != TAG_Y + TAG_H or b[2] > X1:
            e.append(f"tag {st['tag']!r} at {b}: must be one of {TAGS}, pill at x {TAG_X}, y {TAG_Y}-{TAG_Y + TAG_H}")
    qtop = (B.get("quote") or [0, 0, 0, 0])[3] + QUESTION_GAP
    for k, (top, bottom) in {"name": (NAME_Y, QUOTE_Y), "quote": (QUOTE_Y, QUOTE_BOTTOM), "question": (qtop, QUESTION_BOTTOM)}.items():
        b = B.get(k)
        if not b or b[0] < X0 - 2 or b[2] > X1 or b[1] < top - 2 or b[3] > bottom:
            e.append(f"{k} box {b} is outside x {X0}-{X1}, y {top}-{bottom}")
    return e


# ---- the other three layouts (Max 12-21: covers must not all look the same) -------------------------------------------
ALT_X0, ALT_X1, ALT_BOTTOM = 50, 1030, 1420
SPLIT_W, SPLIT_H, SPLIT_EYE, SPLIT_FACE_MIN, SPLIT_FACE_MAX = 540, 880, 340, 300, 640
SPLIT_BAND_Y, SPLIT_BAND_PX, SPLIT_NAME_Y, SPLIT_NAME_PX, SPLIT_Q_PX = 760, 112, 1100, 56, 40
QUOTE_FACE, QUOTE_WORDS_MAX, QUOTE_WORDS_MIN = 360, 168, 110
NUMBER_N_PX, NUMBER_LINE_MAX, NUMBER_LINE_MIN = 520, 92, 72
GROUND = {"house": "ink", "split": "ink-bw", "quote": "cream", "number": "orange"}


def alt_errors(d):
    lay, e = d["layout"], []
    if d.get("tag") not in (None, "") and d["tag"] not in TAGS:
        e.append(f"tag must be one of {', '.join(TAGS)} or left out")
    if lay == "split":
        S = d.get("sides") or []
        if len(S) != 2:
            return ["split needs sides: two of {photo, name, quote, said}"]
        if all(x.get("kind") == "place" for x in S):
            e.append("split needs at least one person side (a face)")
        for i, x in enumerate(S):
            for k in ("photo", "name") + (() if d.get("sub") else ("quote",)):
                if not str(x.get(k) or "").strip():
                    e.append(f"side {i}: {k} missing")
            if str(x.get("quote") or "").strip():
                e += verbatim_errors(x.get("quote", ""), x.get("said"), f"side {i} quote")
        q = str(d.get("question") or "").strip()
        if not q or (not q.endswith("?") and not d.get("sub")):
            e.append("split needs the question (ends with ?) for the band, or a headline plus a sub line")
    elif lay == "quote":
        for k in ("photo", "name", "role", "quote"):
            if not str(d.get(k) or "").strip():
                e.append(f"{k} missing")
        e += verbatim_errors(d.get("quote", ""), d.get("said"))
    elif lay == "number":
        c = d.get("count") or {}
        if not (isinstance(c.get("n"), int) and isinstance(c.get("of"), int) and 0 <= c["n"] <= c["of"]):
            e.append("number needs count {n, of} (whole numbers, n <= of)")
        elif f"{c['n']} of {c['of']}" not in str(d.get("count_text") or ""):
            e.append(f'count_text must be the page sentence carrying "{c.get("n")} of {c.get("of")}" (copied, never retyped)')
        if not str(d.get("line") or "").strip():
            e.append("line missing (the finding, after the count)")
        F_ = d.get("faces") or []
        if not 1 <= len(F_) <= 2 or not all(f.get("photo") and f.get("name") for f in F_):
            e.append("number needs faces: 1 or 2 of {photo, name}")
    return e


def _face_fit(src, face, w, h, eye, fh):
    """Scale/offset putting the face's eye line at y=eye with hair-to-chin fh; None if the photo can't fill w x h."""
    s = fh / (face["chin"] - face["top"])
    ox, oy = w / 2 - face["cx"] * s, eye - (face["top"] + 0.45 * (face["chin"] - face["top"])) * s
    ok = ox <= 0 and oy <= 0 and ox + src.width * s >= w and oy + src.height * s >= h
    return (s, ox, oy) if ok else None


def _photo(base, p):
    from PIL import Image
    path = p if os.path.isabs(p) else os.path.join(base, p)
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    return Image.open(path).convert("RGB")


def _circle(src, face, size, fh):
    from PIL import Image, ImageDraw
    # The photo always covers the whole circle (12-22: a narrow portrait left its rectangle showing inside the ring):
    # grow the face only as much as covering needs, and slide the photo so no edge shows.
    s = max(fh / (face["chin"] - face["top"]), size / src.width, size / src.height)
    im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    c = Image.new("RGB", (size, size), INK)
    x = min(0, max(size - im.width, round(size / 2 - face["cx"] * s)))
    y = min(0, max(size - im.height, round(size / 2 - (face["top"] + 0.5 * (face["chin"] - face["top"])) * s)))
    c.paste(im, (x, y))
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
    return c, m


def _box(dr, xy, text, f):
    return [round(v) for v in dr.textbbox(xy, text, font=f)]


def render_alt(d, base, out, fonts=None):
    from PIL import Image, ImageDraw, ImageOps
    lay, boxes, sizes = d["layout"], {}, {}
    try:
        if lay == "split":
            srcs = [_photo(base, x["photo"]) for x in d["sides"]]
        elif lay == "quote":
            srcs = [_photo(base, d["photo"])]
        else:
            srcs = [_photo(base, f["photo"]) for f in d["faces"]]
    except FileNotFoundError as x:
        return [f"photo {x} not found"]
    faces = []
    for i, src in enumerate(srcs):
        if lay == "split" and d["sides"][i].get("kind") == "place":
            faces.append(None)  # a building or place (12-22 Red Cross HQ): fills its half, centred on "focus"
            continue
        given = (d["sides"][i] if lay == "split" else d if lay == "quote" else d["faces"][i]).get("face")
        f = given or auto_face(src)
        if not f:
            return [f"photo {i}: no face found; use a frontal frame or give face {{cx, top, chin}}"]
        faces.append(f)
    if lay == "split":
        im = Image.new("RGB", (W, H), INK)
        fh = next((x for x in range(SPLIT_FACE_MIN, SPLIT_FACE_MAX + 1, 5)
                   if all(_face_fit(s_, f_, SPLIT_W, SPLIT_H, SPLIT_EYE, x) for s_, f_ in zip(srcs, faces) if f_)), None)
        if fh is None:
            return [f"split: the photos are too tight to fill their halves with the heads at most {SPLIT_FACE_MAX} px: use wider frames"]
        for i, (s_, f_) in enumerate(zip(srcs, faces)):
            if f_:
                sc, ox, oy = _face_fit(s_, f_, SPLIT_W, SPLIT_H, SPLIT_EYE, fh)
            else:
                fc = d["sides"][i].get("focus") or {"cx": s_.width / 2, "cy": s_.height / 2}
                sc = max(SPLIT_W / s_.width, SPLIT_H / s_.height) * float(d["sides"][i].get("zoom", 1))
                ox = min(0, max(SPLIT_W - s_.width * sc, SPLIT_W / 2 - fc["cx"] * sc))
                oy = min(0, max(SPLIT_H - s_.height * sc, SPLIT_EYE - fc["cy"] * sc))
            panel = Image.new("RGB", (SPLIT_W, SPLIT_H))
            panel.paste(s_.resize((round(s_.width * sc), round(s_.height * sc)), Image.LANCZOS), (round(ox), round(oy)))
            im.paste(panel if d.get("color") else ImageOps.grayscale(panel).convert("RGB"), (i * SPLIT_W, 0))
        dr = ImageDraw.Draw(im)
        dr.rectangle([SPLIT_W - 4, 0, SPLIT_W + 4, SPLIT_H], fill=ORANGE)
        q = d["question"].strip().upper()
        # One line from 112 down to 72 px; a longer question (one that names who and what, the cover rubric) takes
        # two lines from 92 down to 64 px.
        bl = None
        for px in range(SPLIT_BAND_PX, 71, -4):
            if dr.textlength(q, font=font("ExtraBold", px, fonts)) <= 980:
                bl = [q]
                break
        if not bl:
            for px in range(92, 55, -4):
                ls_ = wrap(dr, q, font("ExtraBold", px, fonts), 980)
                if len(ls_) == 2 and fits(dr, ls_, font("ExtraBold", px, fonts), 980):
                    bl = ls_
                    break
        if not bl:
            return [f"split: the question '{q}' doesn't fit the band on 2 lines at 56 px: shorten it"]
        band = Image.new("RGBA", (1300, 230), ORANGE + (255,))
        bd = ImageDraw.Draw(band)
        bf = font("ExtraBold", px, fonts)
        lh = round(px * 1.05)
        y0 = (230 - lh * len(bl)) / 2 - 8
        for j, l in enumerate(bl):
            bd.text(((1300 - bd.textlength(l, font=bf)) / 2, y0 + j * lh), l, font=bf, fill=INK)
        band = band.rotate(4, expand=True, resample=Image.BICUBIC)
        im.paste(band, (-110, SPLIT_BAND_Y), band)
        boxes["band"] = [0, SPLIT_BAND_Y, W, SPLIT_BAND_Y + band.height]
        nf, qf = font("ExtraBold", SPLIT_NAME_PX, fonts), font("SemiBold", SPLIT_Q_PX, fonts)
        for i, x in enumerate(d["sides"]):
            right = i == 1
            nm = x["name"].strip().upper()
            nx = 1020 - dr.textlength(nm, font=nf) if right else 60
            dr.text((nx, SPLIT_NAME_Y), nm, font=nf, fill=WHITE)
            boxes[f"name{i}"] = _box(dr, (nx, SPLIT_NAME_Y), nm, nf)
            if not str(x.get("quote") or "").strip():
                continue
            lines = wrap(dr, f"\u201c{x['quote'].strip()}\u201d", qf, 440)
            if len(lines) > 2:
                return [f"side {i}: the quote runs past 2 lines at {SPLIT_Q_PX} px: use a shorter verbatim fragment (… marks a cut)"]
            for j, l in enumerate(lines):
                lx = 1020 - dr.textlength(l, font=qf) if right else 60
                dr.text((lx, SPLIT_NAME_Y + 75 + j * 48), l, font=qf, fill=CREAM)
                boxes[f"quote{i}_{j}"] = _box(dr, (lx, SPLIT_NAME_Y + 75 + j * 48), l, qf)
        if d.get("sub"):
            # one plain line under the names (12-22 Red Cross: "What 9 of 10 top TikToks left out")
            sub, sf = d["sub"].strip(), None
            for spx, nl in [(x, 1) for x in range(64, 43, -4)] + [(x, 2) for x in range(64, 39, -4)]:
                sl = wrap(dr, sub, font("ExtraBold", spx, fonts), 960)
                if len(sl) <= nl and fits(dr, sl, font("ExtraBold", spx, fonts), 960):
                    sf = font("ExtraBold", spx, fonts)
                    break
            if not sf:
                return ["split: sub doesn't fit 2 lines at 40 px: shorten it"]
            for j, l in enumerate(sl):
                lx = (W - dr.textlength(l, font=sf)) / 2
                dr.text((lx, 1215 + j * round(spx * 1.12)), l, font=sf, fill=ORANGE)
                boxes[f"sub{j}"] = _box(dr, (lx, 1215 + j * round(spx * 1.12)), l, sf)
        sizes = {"face_h": fh, "eye": SPLIT_EYE, "band_px": px, "band_lines": len(bl), "name_px": SPLIT_NAME_PX, "quote_px": SPLIT_Q_PX}
        text = {"sides": [{"name": x["name"], "quote": x.get("quote", ""), "said": x.get("said"), "kind": x.get("kind", "person")} for x in d["sides"]],
                "question": d["question"], "sub": d.get("sub", "")}
    elif lay == "quote":
        im = Image.new("RGB", (W, H), CREAM)
        dr = ImageDraw.Draw(im)
        dr.text((50, 20), "\u201c", font=font("ExtraBold", 360, fonts), fill=ORANGE)
        words, chosen = d["quote"].strip(), None
        for px in range(QUOTE_WORDS_MAX, QUOTE_WORDS_MIN - 1, -4):
            f = font("ExtraBold", px, fonts)
            lines = wrap(dr, words, f, 940)
            if fits(dr, lines, f, 940) and 300 + len(lines) * round(px * 1.01) <= 1000:
                chosen = (px, lines)
                break
        if not chosen:
            return [f"quote: the words don't fit at {QUOTE_WORDS_MIN} px: use a shorter verbatim fragment (… marks a cut)"]
        px, lines = chosen
        f = font("ExtraBold", px, fonts)
        for j, l in enumerate(lines):
            dr.text((70, 300 + j * round(px * 1.01)), l, font=f, fill=INK)
        boxes["words"] = [70, 300, 70 + max(round(dr.textlength(l, font=f)) for l in lines), 300 + len(lines) * round(px * 1.01)]
        c, m = _circle(srcs[0], faces[0], QUOTE_FACE, 230)
        im.paste(c, (70, 1030), m)
        dr.ellipse([66, 1026, 70 + QUOTE_FACE + 4, 1030 + QUOTE_FACE + 4], outline=ORANGE, width=8)
        parts = d["name"].strip().upper().split(" ", 1)
        nf = font("ExtraBold", 56, fonts)
        for j, nm in enumerate(parts):
            if dr.textlength(nm, font=nf) > 560:
                return [f"quote: name part '{nm}' is wider than 560 px at 56 px"]
            dr.text((470, 1110 + j * 62), nm, font=nf, fill=INK)
            boxes[f"name{j}"] = _box(dr, (470, 1110 + j * 62), nm, nf)
        rf = font("SemiBold", 34, fonts)
        if dr.textlength(d["role"], font=rf) > 560:
            return ["quote: role line is wider than 560 px at 34 px: shorten it"]
        dr.text((470, 1250), d["role"], font=rf, fill=(90, 90, 90))
        boxes["role"] = _box(dr, (470, 1250), d["role"], rf)
        sizes = {"words_px": px, "words_lines": len(lines), "face": QUOTE_FACE}
        text = {"name": d["name"], "role": d["role"], "quote": d["quote"], "said": d.get("said")}
    else:
        im = Image.new("RGB", (W, H), ORANGE)
        dr = ImageDraw.Draw(im)
        c_ = d["count"]
        dr.text((60, 70), "ONLY", font=font("ExtraBold", 80, fonts), fill=INK) if c_["n"] * 3 <= c_["of"] else None
        nf = font("ExtraBold", NUMBER_N_PX, fonts)
        n = str(c_["n"])
        dr.text((50, 150), n, font=nf, fill=INK)
        nb = _box(dr, (50, 150), n, nf)
        of = f"of {c_['of']}"
        ofx = nb[2] + 30
        of_f = font("ExtraBold", 170, fonts)
        if ofx + dr.textlength(of, font=of_f) > 1030:
            return [f"number: '{n} {of}' is too wide"]
        dr.text((ofx, 420), of, font=of_f, fill=WHITE)
        boxes["n"], boxes["of"] = nb, _box(dr, (ofx, 420), of, of_f)
        chosen = None
        for px in range(NUMBER_LINE_MAX, NUMBER_LINE_MIN - 1, -4):
            f = font("ExtraBold", px, fonts)
            lines = wrap(dr, d["line"].strip(), f, 960)
            if len(lines) <= 3 and fits(dr, lines, f, 960):
                chosen = (px, lines)
                break
        if not chosen:
            return [f"number: the line doesn't fit 3 lines at {NUMBER_LINE_MIN} px: shorten it"]
        px, lines = chosen
        f = font("ExtraBold", px, fonts)
        for j, l in enumerate(lines):
            dr.text((70, 770 + j * round(px * 1.09)), l, font=f, fill=INK)
        boxes["line"] = [70, 770, 70 + max(round(dr.textlength(l, font=f)) for l in lines), 770 + len(lines) * round(px * 1.09)]
        ff = font("ExtraBold", 40, fonts)
        for i, (s_, f_, x) in enumerate(zip(srcs, faces, d["faces"])):
            cx = 70 + i * 470
            c, m = _circle(s_, f_, 200, 130)
            im.paste(c, (cx, 1150), m)
            dr.ellipse([cx - 4, 1146, cx + 204, 1354], outline=INK, width=6)
            nm = x["name"].strip().upper()
            room = (cx + 470 - 20 if i == 0 and len(srcs) == 2 else ALT_X1) - (cx + 225)
            if dr.textlength(nm, font=ff) > room:
                return [f"number: face name '{nm}' is wider than {room} px at 40 px: use the last name"]
            dr.text((cx + 225, 1220), nm, font=ff, fill=INK)
            boxes[f"face{i}"] = _box(dr, (cx + 225, 1220), nm, ff)
        sizes = {"n_px": NUMBER_N_PX, "line_px": px, "line_lines": len(lines)}
        text = {"count": c_, "count_text": d["count_text"], "line": d["line"], "faces": [x["name"] for x in d["faces"]]}
    if d.get("tag"):
        # Same pill as the house cover, set right so it clears ONLY / the quote mark (Max 12-22: Deep Dive covers vary)
        dr = ImageDraw.Draw(im)
        tf, tt = font("ExtraBold", TAG_PX, fonts), d["tag"].upper()
        tw = round(dr.textlength(tt, font=tf))
        x0 = X1 - tw - 36
        dr.rounded_rectangle([x0, TAG_Y, X1, TAG_Y + TAG_H], radius=10, fill=ORANGE if lay != "number" else INK)
        dr.text((x0 + 18, TAG_Y + 9), tt, font=tf, fill=INK if lay != "number" else ORANGE)
        boxes["tag"] = [x0, TAG_Y, X1, TAG_Y + TAG_H]
    im.save(out, quality=92)
    stamp = {"spec": SPEC, "layout": lay, "ground": GROUND[lay], "size": [W, H], "sizes": sizes, "boxes": boxes,
             "text": text, "tag": d.get("tag") or None, "story": d.get("story"), "dhash": dhash(Image.open(out))}
    json.dump(stamp, open(out + ".stamp.json", "w"), indent=1, ensure_ascii=False)
    return []


def alt_check(st):
    e, lay, T, S = [], st.get("layout"), st.get("text") or {}, st.get("sizes") or {}
    if st.get("tag") and (st["tag"] not in TAGS or not (st.get("boxes") or {}).get("tag")):
        e.append(f"tag {st['tag']!r} must be one of {TAGS} and drawn")
    for k, b in (st.get("boxes") or {}).items():
        if k == "band":
            continue
        if b[0] < ALT_X0 or b[2] > ALT_X1 or b[1] < 0 or b[3] > ALT_BOTTOM:
            e.append(f"{k} box {b} is outside x {ALT_X0}-{ALT_X1}, y 0-{ALT_BOTTOM}")
    if lay == "split":
        if not SPLIT_FACE_MIN <= S.get("face_h", 0) <= SPLIT_FACE_MAX or S.get("eye") != SPLIT_EYE:
            e.append(f"split faces must share one head size {SPLIT_FACE_MIN}-{SPLIT_FACE_MAX} px on the eye line y {SPLIT_EYE}")
        for i, x in enumerate(T.get("sides") or []):
            if x.get("quote"):
                e += verbatim_errors(x.get("quote"), x.get("said"), f"side {i} quote")
    elif lay == "quote":
        if not QUOTE_WORDS_MIN <= S.get("words_px", 0) <= QUOTE_WORDS_MAX:
            e.append(f"quote words must be {QUOTE_WORDS_MIN}-{QUOTE_WORDS_MAX} px")
        e += verbatim_errors(T.get("quote"), T.get("said"))
    elif lay == "number":
        c = T.get("count") or {}
        if f"{c.get('n')} of {c.get('of')}" not in str(T.get("count_text") or ""):
            e.append("number: count_text doesn't carry the count")
        if not NUMBER_LINE_MIN <= S.get("line_px", 0) <= NUMBER_LINE_MAX:
            e.append(f"number line must be {NUMBER_LINE_MIN}-{NUMBER_LINE_MAX} px")
    else:
        e.append(f"layout {lay} is not one of {LAYOUTS}")
    return e


def pair_errors(full_cover, cut_cover):
    """A Deep Dive's two TikTok covers (the full video and the 30-second cut) must look nothing alike (Max 12-22: "I
    need markedly different covers for my short deep dive and my long deep dive on TikTok."): different layouts and
    different words. The full video leads with the played-down count (number layout); the cut keeps its hot quote."""
    st = []
    for p in (full_cover, cut_cover):
        sp = p + ".stamp.json"
        if not os.path.isfile(sp):
            return [f"{p}: no stamp; draw it with tiktok_cover.py"]
        st.append(json.load(open(sp)))
    lay = [x.get("layout", "house") for x in st]
    e = []
    if lay[0] == lay[1]:
        e.append(f"the full video's cover and the 30-second cut's cover are both '{lay[0]}': the pair must use different "
                 "layouts (full video: number, from production.json played_down; the cut: its hot quote)")
    words = [_norm(str((x.get("text") or {}).get(k) or "")) for x in st for k in ("quote",)]
    if words[0] and words[0] == words[1]:
        e.append("the two covers carry the same quote: give each video its own words")
    return e


def from_production(prod_path):
    """cover.json for the full Deep Dive video. production.json "tiktok_cover" {photo, name, source, quote, question,
    face?, said?} wins; any key it leaves out comes from cold_open (still, quote, label "Name, date", source) and the title."""
    P = json.load(open(prod_path))
    tc, co = dict(P.get("tiktok_cover") or {}), P.get("cold_open") or {}
    label = str(co.get("label") or "")
    src = re.sub(r"^as quoted by\s+", "via ", str(co.get("source") or "").strip(), flags=re.I)
    t = P.get("title") or {}
    title = " ".join(t["lines"]) if t.get("lines") else ""
    faces = (P.get("thumbnail") or {}).get("faces") or []
    d = {"tag": "Daily Deep Dive", "photo": co.get("still") or (faces[0]["photo"] if faces else ""),
         "name": label.split(",")[0].strip() or (faces[0]["name"] if faces else ""),
         "source": src, "quote": " ".join(str(co.get("quote") or "").split()),
         "said": " ".join(str(co.get("said") or co.get("quote") or "").split()),
         "question": title if title.strip().endswith("?") else ""}
    d["story"] = {"who": [d["name"].split()[-1]] if d["name"].strip() else [],
                  "what": [title.rstrip("?").strip()] if title else []}
    d.update(tc)
    base = os.path.dirname(os.path.abspath(prod_path))
    pd = P.get("played_down") or {}
    if "layout" not in tc and isinstance(pd.get("n"), int) and isinstance(pd.get("of"), int) and faces:
        # Max 12-22: the full video's cover must look nothing like the 30-second cut's (which keeps the cold open's
        # face and words), so the full video leads with the played-down count from the page.
        line = "reports played something down."
        if title and len(title) <= 40:
            line += " " + title
        d = {"layout": "number", "tag": "Daily Deep Dive", "count": {"n": pd["n"], "of": pd["of"]},
             "count_text": f"{pd['n']} of {pd['of']} reports played something down.", "line": line,
             "faces": [{"photo": f["photo"], "name": str(f["name"]).split()[-1]} for f in faces[:2]],
             "story": tc.get("story") or {"who": [str(f["name"]).split()[-1] for f in faces[:2]],
                                          "what": [title.rstrip("?").strip()] if title else []}}
        for f in d["faces"]:
            if not os.path.isabs(f["photo"]):
                f["photo"] = os.path.join(base, f["photo"])
        return d
    if d.get("photo") and not os.path.isabs(d["photo"]):
        d["photo"] = os.path.join(base, d["photo"])
    return d


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render"); r.add_argument("cfg"); r.add_argument("out"); r.add_argument("--fonts")
    c = sub.add_parser("check"); c.add_argument("cover"); c.add_argument("--stamp")
    c.add_argument("--recent", nargs="*", default=[], help="the last posted covers, newest first")
    rb = sub.add_parser("rubric", help="the cover rubric rows for a rendered cover"); rb.add_argument("cover")
    c.add_argument("--ledger", action="store_true", help="refuse a layout used by either of the last two covers in pipeline/ledger/tiktok-covers.json")
    rc = sub.add_parser("record"); rc.add_argument("cover"); rc.add_argument("--id", required=True); rc.add_argument("--day", required=True)
    pa = sub.add_parser("pair", help="a Deep Dive's full-video and 30-second covers must differ")
    pa.add_argument("full"); pa.add_argument("cut")
    qk = sub.add_parser("quick", help="the one-minute cover: plain headline, the named person, a recognizable picture")
    qk.add_argument("out"); qk.add_argument("--headline", required=True, help="plain words: who did what to what")
    qk.add_argument("--who", required=True, help="the person's name as printed under their photo, e.g. Trump")
    qk.add_argument("--photo", required=True, help="the person's photo (official portrait or a footage frame)")
    qk.add_argument("--picture", required=True, help="the second picture: the place or thing, or a second person")
    qk.add_argument("--picture-name", required=True, help="its label, e.g. 'Red Cross HQ'")
    qk.add_argument("--person2", action="store_true", help="the second picture is a person (face-matched)")
    qk.add_argument("--what", action="append", required=True, help="a story term the headline must carry (repeat)")
    qk.add_argument("--sub", default="", help="one short line under the names")
    qk.add_argument("--fonts")
    pr = sub.add_parser("production"); pr.add_argument("prod"); pr.add_argument("out"); pr.add_argument("--fonts")
    a = ap.parse_args(argv)
    if a.cmd == "quick":
        side2 = {"photo": os.path.abspath(a.picture), "name": a.picture_name}
        if not a.person2:
            side2["kind"] = "place"
        d = {"layout": "split", "color": True, "question": a.headline, "sub": a.sub,
             "story": {"who": [a.who.split()[-1]] + ([a.picture_name.split()[-1]] if a.person2 else []), "what": a.what},
             "sides": [{"photo": os.path.abspath(a.photo), "name": a.who}, side2]}
        if not d["sub"] and not a.headline.strip().endswith("?"):
            d["question"] = a.headline.strip().rstrip(".") + "?"
        cfg = a.out + ".cover.json"
        json.dump(d, open(cfg, "w"), indent=1, ensure_ascii=False)
        errs = render(cfg, a.out, a.fonts) or check(a.out)
        print("OFF-SPEC: " + " | ".join(errs) if errs else f"ok: {a.out} (cover.json beside it)")
        return 1 if errs else 0
    if a.cmd == "rubric":
        st = json.load(open(a.cover + ".stamp.json")) if os.path.isfile(a.cover + ".stamp.json") else {}
        e = rubric(st) if st else ["no stamp: render the cover with tiktok_cover.py"]
        print("\n".join(e) if e else "PASS R1 who named, R2 who pictured, R3 what named, R4 lead is plain")
        return 1 if e else 0
    if a.cmd == "pair":
        e = pair_errors(a.full, a.cut)
        print("\n".join(e) if e else "ok: the two covers differ")
        return 1 if e else 0
    if a.cmd == "record":
        record(a.cover, a.id, a.day)
        print(f"recorded {a.id} ({a.day})")
        return 0
    if a.cmd in ("render", "production"):
        cfg = a.cfg if a.cmd == "render" else a.out + ".cover.json"
        if a.cmd == "production":
            json.dump(from_production(a.prod), open(cfg, "w"), indent=1)
        errs = render(cfg, a.out, a.fonts)
        if errs and a.cmd == "production":
            errs = errs + ['set the missing parts in production.json "tiktok_cover": {"photo", "name", "source", "quote", "question"}, then re-run from step 7']
        errs = errs or check(a.out)
    else:
        errs = check(a.cover, a.stamp, a.recent, ledger_layouts() if a.ledger else ())
    print("OFF-SPEC: " + " | ".join(errs) if errs else "ok: 1080x1440 cover on spec")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
