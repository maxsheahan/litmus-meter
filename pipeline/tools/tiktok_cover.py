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


def errors_in(d):
    e = []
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
    return e


def render(cfg_path, out, fonts=None):
    from PIL import Image, ImageChops, ImageDraw, ImageFilter
    d = json.load(open(cfg_path))
    errs = errors_in(d)
    if errs:
        return errs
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
    stamp = {"spec": SPEC, "size": [W, H], "face": {"h": FACE_H, "top": FACE_TOP, "cx": FACE_CX, "scale": round(s, 4),
                                                      "from": "cover.json" if d.get("face") else "detector"},
             "tag": d.get("tag") or None, "name_px": NAME_PX, "quote_px": qpx, "quote_lines": len(ql), "question_px": QUESTION_PX,
             "question_lines": len(al), "boxes": boxes, "text": {"name": name, "quote": quote, "question": d["question"].strip()},
             "dhash": dhash(Image.open(out))}
    json.dump(stamp, open(out + ".stamp.json", "w"), indent=1)
    return []


def check(path, stamp_path=None):
    """Reasons the cover is off-spec (empty = on spec)."""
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


def from_production(prod_path):
    """cover.json for the full Deep Dive video. production.json "tiktok_cover" {photo, name, source, quote, question,
    face?} wins; any key it leaves out comes from cold_open (still, quote, label "Name, date", source) and the title."""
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
         "question": title if title.strip().endswith("?") else ""}
    d.update(tc)
    base = os.path.dirname(os.path.abspath(prod_path))
    if d.get("photo") and not os.path.isabs(d["photo"]):
        d["photo"] = os.path.join(base, d["photo"])
    return d


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render"); r.add_argument("cfg"); r.add_argument("out"); r.add_argument("--fonts")
    c = sub.add_parser("check"); c.add_argument("cover"); c.add_argument("--stamp")
    pr = sub.add_parser("production"); pr.add_argument("prod"); pr.add_argument("out"); pr.add_argument("--fonts")
    a = ap.parse_args(argv)
    if a.cmd in ("render", "production"):
        cfg = a.cfg if a.cmd == "render" else a.out + ".cover.json"
        if a.cmd == "production":
            json.dump(from_production(a.prod), open(cfg, "w"), indent=1)
        errs = render(cfg, a.out, a.fonts)
        if errs and a.cmd == "production":
            errs = errs + ['set the missing parts in production.json "tiktok_cover": {"photo", "name", "source", "quote", "question"}, then re-run from step 7']
        errs = errs or check(a.out)
    else:
        errs = check(a.cover, a.stamp)
    print("OFF-SPEC: " + " | ".join(errs) if errs else "ok: 1080x1440 cover on spec")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
