#!/usr/bin/env python3
"""Real footage inside the headlines video (Max 2026-12-23: "we only have video at the beginning ... What can we do to make this
more lively?"). The cold open stays cold_open.py's; this file brings footage back through the middle, two ways:

  production.json  "footage": {"<name>": {"clip": "<url|path>", "url": "<page or file it came from>", "start": 12.0, "secs": 4.2,
                                "label": "Gadi Eisenkot, Dec. 22", "source": "CBS News", "caption": "<the speaker's whole line>",
                                "focus": 0.5, "trim_bottom": 0.0}}
                   (focus: 0 left to 1 right, where the face is; trim_bottom: the share of the picture to cut off below, 0 to 0.4,
                   when a network's own banner is burned in there; "crop": [w, h, x, y] in source pixels picks one person out of a
                   wide shot. A tall crop or a phone-shaped clip fills the whole frame.)
                   With "band": true it is a moving strip across the top (1080x270) above the facts card or a count, which stay
                   readable; its "crop" is four times as wide as tall. A strip does not count as footage coming back, and it prints
                   no name, so its source must be credited by a full-screen clip or the cold open.
  a photo          the same block with "clip" a .jpg or .png: a silent picture that moves in slowly. It is a new picture for a line,
                   but it does not count as footage.
  a sound clip     a beat of its own: {"id": "v1", "bite": "<name>", "line": "<the same words as the clip's caption>"}. Its audio is
                   the clip's own sound (never the anchor), its words are captioned, its length is whole beats of the theme.
  silent footage   a show item over a beat while the anchor talks: {"v": "<name>", "in": cue, "out": cue, "from": 0.0}. It covers
                   the cards under it; its cuts snap to the nearest beat of the theme.

Usage: python3 footage.py audio  <production.json> <work>   (run.py step 4, before voice.py: fetch, cut each sound clip, hear it)
       python3 footage.py frames <work>                     (run.py step 6, after plan.py: the pictures, 30 a second)
Exit 1 names the clip and why. A picture that goes black for 0.2 s fails (12-29), unless its block says "dark_ok": "<why>".
A clip that flashes to white fails (12-31), unless its block says "flash_ok": "<why>".
A clip that cuts to another shot fails (2027-01-01), unless its block says "cut_ok": "<why>".
A name label or caption over a face fails (12-30), unless its block says "face_ok": "<why>". A sound clip whose line is not heard whole fails (Max 12-22: never cut a speaker off).
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cold_open  # noqa: E402

FPS = 30
BITE = (1.5, 12.0)       # seconds a sound clip may run inside the video
FG = (1080, 1010, 270)   # the picture: full width, this tall, from this y; a blurred copy fills the frame behind it
OFFICIAL = re.compile(r"(\.gov|\.mil)(\.[a-z]{2})?$|\.(gov|gob|gouv|go)\.[a-z]{2}$|(^|\.)(dvidshub\.net|x\.com|twitter\.com|europa\.eu|un\.org)$")  # an official's own page or post
NEWS_SECS = 6.0          # Max 12-23 on news companies' clips: "Yeah, short credited clips are okay." The longest one in that day's cut ran 6 s
MIN_SRC_H = 480          # a smaller source looks soft at this size
VOICE_LUFS = -18.0       # the clip's sound sits level with the anchor's takes


def is_photo(s):
    return bool(re.search(r"\.(jpe?g|png|webp)$", str(s.get("clip", "")).split("?")[0], re.I))


def used(prod):
    """[(beat id, footage name, kind)] in order; kind "bite" (own sound) or "v" (silent, over a beat)."""
    out = []
    for b in prod.get("beats", []):
        if b.get("bite"): out.append((b["id"], b["bite"], "bite"))
        out += [(b["id"], it["v"], "v") for it in b.get("show", []) if it.get("v")]
    return out


def problems(prod):
    """[errors] in the footage block: every clip used is described, credited, from a page we can name, and a sound clip's beat
    says exactly the clip's caption."""
    F, out = prod.get("footage") or {}, []
    beats = {b.get("id"): b for b in prod.get("beats", [])}
    for bid, name, kind in used(prod):
        s = F.get(name)
        if not isinstance(s, dict): out.append(f'beat {bid}: footage "{name}" is not in production.footage'); continue
        if kind == "bite":
            if cold_open._words(s.get("caption", "")) != cold_open._words(beats[bid].get("line", "")) or not s.get("caption"):
                out.append(f'beat {bid}: its line must be the clip\'s caption, the speaker\'s whole line word for word')
            if not BITE[0] <= float(s.get("secs") or 0) <= BITE[1]: out.append(f"footage {name}: a sound clip runs {BITE[0]} to {BITE[1]:.0f} s (secs)")
            if is_photo(s): out.append(f"footage {name}: a photo has no sound, use it as a v item")
            if beats[bid].get("show"): out.append(f"beat {bid}: a sound clip fills the screen, it takes no show list")
    for name, s in F.items():
        if not str(s.get("clip", "")).strip(): out.append(f"footage {name}: clip (a url or a downloaded file) missing")
        if not str(s.get("label", "")).strip() or not str(s.get("source", "")).strip(): out.append(f"footage {name}: label (who, when) and source (whose footage) are both printed on screen, and one is missing")
        u = str(s.get("url") or (s.get("clip") if str(s.get("clip", "")).startswith("http") else ""))
        if not u.startswith("https://"): out.append(f"footage {name}: url (the https page the footage came from) missing")
        elif any(u.split("/")[2].lower().endswith(b) for b in cold_open.BAD_HOSTS): out.append(f"footage {name}: {u.split('/')[2]} is not a source we use (YouTube and C-SPAN never)")
        if float(s.get("start", 0) or 0) < 0: out.append(f"footage {name}: start is before the clip begins")
    printed = {F[n].get("source") for b in prod.get("beats", []) for n in [b.get("bite")] + [it.get("v") for it in b.get("show", []) if not it.get("band")] if n in F} | {(prod.get("cold_open") or {}).get("source")}
    for b in prod.get("beats", []):
        for it in b.get("show", []):
            if it.get("band") and it.get("v") in F and F[it["v"]].get("source") not in printed: out.append(f'beat {b["id"]}: the strip "{it["v"]}" prints no credit, so a full-screen clip must carry the same source')
    return out


def is_news(s):
    """A clip from a news company: anything not on an official's page. Photos carry their own credit and are not counted."""
    u = str(s.get("url") or s.get("clip") or "")
    return not is_photo(s) and not (u.startswith("https://") and OFFICIAL.search(u.split("/")[2].lower()))


def news_problems(prod, tl):
    """[errors]: a news company's footage on screen longer than NEWS_SECS without a break, back-to-back clips and strips included."""
    F, out, run = prod.get("footage") or {}, [], {}
    for it in sorted((it for b in tl["beats"] for it in b["items"] if it["kind"] in ("clip", "band") and is_news(F.get(it["name"], {}))), key=lambda it: it["tin"]):
        a, z = run.get(it["source"], (None, None))
        run[it["source"]] = (a, max(z, it["tout"])) if a is not None and it["tin"] <= z + 0.05 else (it["tin"], it["tout"])
        a, z = run[it["source"]]
        if z - a > NEWS_SECS + 0.05: out.append(f"{it['source']} footage runs {z - a:.1f} s without a break from {a:.1f} s: a news company's clip stays short (at most {NEWS_SECS:.0f} s) and credited; shorten it")
    return out


def probe(p):
    r = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", p]))
    return r["streams"][0]["width"], r["streams"][0]["height"], float(r["format"]["duration"])


def probe_size(p):
    s = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", p]))["streams"][0]
    return s["width"], s["height"]


def fetch(prod, work, prod_dir="."):
    d = os.path.join(work, "footage"); os.makedirs(d, exist_ok=True)
    meta = {}
    for name in dict.fromkeys(n for _, n, _ in used(prod)):
        s = prod["footage"][name]
        src = str(s["clip"])
        if not src.startswith("http"): path = src if os.path.isabs(src) else os.path.join(prod_dir, src)
        else:
            import hashlib
            path = os.path.join(d, hashlib.sha1(src.encode()).hexdigest()[:12] + ".src")
            if not os.path.exists(path):
                cold_open._get(src, path + ".part"); os.replace(path + ".part", path)
        w, h, secs = probe(path) if not is_photo(s) else (*probe_size(path), 1e9)
        if s.get("crop"):
            cw, ch, cx, cy = s["crop"]
            if cx < 0 or cy < 0 or cx + cw > w or cy + ch > h: raise ValueError(f"footage {name}: crop {s['crop']} is outside the {w}x{h} picture")
            w, h = cw, ch
        band = all(it.get("band") for b in prod["beats"] for it in b.get("show", []) if it.get("v") == name) and not any(b.get("bite") == name for b in prod["beats"])
        if h < (240 if band else MIN_SRC_H): raise ValueError(f"footage {name} is {w}x{h}: too small to look sharp (needs {MIN_SRC_H} lines)")
        if float(s.get("start", 0)) + float(s.get("secs") or 0) > secs + 0.05: raise ValueError(f"footage {name}: the clip ends at {secs:.1f} s, before start + secs")
        meta[name] = {"path": os.path.abspath(path), "w": w, "h": h, "secs": secs, **{k: s.get(k) for k in ("start", "label", "source", "focus", "trim_bottom", "crop", "dark_ok", "flash_ok", "face_ok", "cut_ok")}, "photo": is_photo(s)}
    json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
    return meta


def audio(prod, work, prod_dir="."):
    """Each sound clip's own audio as <work>/vo/<beat>.wav, level with the anchor, and heard to the last word."""
    meta = fetch(prod, work, prod_dir)
    os.makedirs(os.path.join(work, "vo"), exist_ok=True)
    for b in prod["beats"]:
        if not b.get("bite"): continue
        s, m = prod["footage"][b["bite"]], meta[b["bite"]]
        secs, wav = float(s["secs"]), os.path.join(work, "vo", b["id"] + ".wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("start", 0)), "-t", f"{secs:.3f}", "-i", m["path"], "-vn", "-ac", "1",
                        "-af", f"loudnorm=I={VOICE_LUFS}:TP=-3,aresample=48000,apad=whole_dur={secs:.3f},atrim=0:{secs:.3f},afade=t=in:d=0.02,afade=t=out:st={secs - 0.04:.3f}:d=0.04",
                        "-c:a", "pcm_s16le", wav], check=True)
        cut = cold_open.cut_off_problems(s["caption"], heard := cold_open.hear(wav))
        if cut: raise ValueError(f"beat {b['id']} ({b['bite']}): " + "; ".join(cut) + f' (heard: "{heard}")')
    return meta


def vf(m, secs, band=False):
    """One clip as full 1080x1920 frames: the picture cropped to FG around `focus`, over a blurred copy of itself; a tall one fills
    the frame. A photo moves in slowly."""
    w, h, y = FG
    fx = min(1.0, max(0.0, float(m.get("focus") if m.get("focus") is not None else 0.5)))
    trim = min(0.4, max(0.0, float(m.get("trim_bottom") or 0)))
    pre = f"fps={FPS}," + ("crop={}:{}:{}:{},".format(*m["crop"]) if m.get("crop") else "") + f"crop=iw:trunc(ih*{1 - trim:.3f}/2)*2:0:0"
    if band:
        return f"{pre},scale=1080:270:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:270,tpad=stop_mode=clone:stop_duration={secs:.2f}"
    if m.get("photo"):
        n = round(secs * FPS)
        return f"{pre},scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880:(iw-1620)*{fx}:(ih-2880)*0.25,zoompan=z='1+0.12*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.25':d=1:s={w}x1920:fps={FPS}"
    if m.get("w") and m["w"] / (m["h"] * (1 - trim)) <= 0.65:
        return f"{pre},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{fx}:(ih-1920)*0.3,tpad=stop_mode=clone:stop_duration={secs:.2f}"
    return (f"{pre},split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=8,eq=brightness=-0.18,scale=1080:1920[bg];"
            f"[b]scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}:(iw-{w})*{fx}:(ih-{h})*0.3[fg];[bg][fg]overlay=0:{y},tpad=stop_mode=clone:stop_duration={secs:.2f}")


# A clip stays on one shot (2027-01-01: three clips ran on past their "secs" into the network's next shot, one of them under the wrong name,
# and every check passed). Measured on the 64 full-screen clips of eight videos, 12-24 to 01-01: 3 score over 0.44, and all three
# really change shot; the next highest is 0.27, a jet rolling past. A scene allowed to go black or white jumps too, so its reason covers this.
SHOT_CUT = 0.35


def shot_changes(pictures):
    """[seconds] where the clip cuts to another shot. pictures = ffmpeg's pattern for the cut pictures."""
    w, h, y = FG
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostats", "-framerate", str(FPS), "-i", pictures, "-vf",
                          f"crop={w}:{h}:0:{y},scale=270:-2,select='gt(scene,{SHOT_CUT})',metadata=print:file=-", "-f", "null", "-"], capture_output=True, text=True, check=True).stdout
    return [float(t) for t in re.findall(r"pts_time:([\d.]+)", raw)]


def shot_problems(name, at, ok=None):
    if str(ok or "").strip(): return []
    return [f'{name}: the picture cuts to another shot {t:.1f} s into it; end its time on screen before that, or start it elsewhere (or "cut_ok": "<why both shots are meant, with the same people as the label>")' for t in at[:1]]


def frames(work):
    """The pictures for every clip on the timeline: assets/footage/<item>/0001.jpg ..., as many as it is on screen."""
    tl = json.load(open(os.path.join(work, "timeline.json"))); mp = os.path.join(work, "footage", "meta.json")
    items = [it for b in tl["beats"] for it in b["items"] if it["kind"] in ("clip", "band")]
    if not items: return 0
    meta, jobs = json.load(open(mp)), []
    for it in items:
        m = meta[it["name"]]; out = os.path.join(work, "assets", it["dir"])
        shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        jobs.append((it, out, subprocess.Popen(["ffmpeg", "-v", "error", "-y", *(["-loop", "1"] if m.get("photo") else ["-ss", f"{float(m['start'] or 0) + it['from']:.3f}"]), "-i", m["path"], "-an", "-filter_complex",
                                                vf(m, it["n"] / FPS, it["kind"] == "band"), "-frames:v", str(it["n"]), "-q:v", "3", os.path.join(out, "%04d.jpg")])))
        if len(jobs) % 2 == 0: jobs[-1][2].wait(); jobs[-2][2].wait()  # two at a time
    for it, out, p in jobs:
        if p.wait() or len(os.listdir(out)) != it["n"]: raise ValueError(f"footage {it['name']}: {len(os.listdir(out))} of {it['n']} pictures cut")
        # what the viewer sees, to the end of its beat: a sound clip's picture runs on past its own "secs"
        dark = [] if meta[it["name"]].get("photo") else cold_open.dark_problems(f"footage {it['name']}", cold_open.dark_spells("-framerate", str(FPS), "-i", os.path.join(out, "%04d.jpg")), meta[it["name"]].get("dark_ok"))
        if dark: raise ValueError("; ".join(dark))
        flash = [] if meta[it["name"]].get("photo") else cold_open.flash_problems(f"footage {it['name']}", cold_open.flash_spells("-framerate", str(FPS), "-i", os.path.join(out, "%04d.jpg")), meta[it["name"]].get("flash_ok"))
        if flash: raise ValueError("; ".join(flash))
        cut = [] if meta[it["name"]].get("photo") or it["kind"] != "clip" else shot_problems(f"footage {it['name']}", shot_changes(os.path.join(out, "%04d.jpg")), next((meta[it["name"]][k] for k in ("cut_ok", "dark_ok", "flash_ok") if meta[it["name"]].get(k)), None))
        if cut: raise ValueError("; ".join(cut))
        if it["kind"] == "clip":  # a strip across the top carries no label
            pics = [os.path.join(out, f"{i:04d}.jpg") for i in range(1, it["n"] + 1, 10)]
            hid = cold_open.face_problems(f"footage {it['name']}", pics, [cold_open.LABEL_BOX, cold_open.CAPTION_BOX], meta[it["name"]].get("face_ok"))
            if hid: raise ValueError("; ".join(hid))
    return len(items)


def main():
    try:
        if len(sys.argv) >= 4 and sys.argv[1] == "audio":
            prod = json.load(open(sys.argv[2]))
            bad = problems(prod)
            if bad: raise ValueError("; ".join(bad))
            print(json.dumps({"footage": list(audio(prod, sys.argv[3], os.path.dirname(os.path.abspath(sys.argv[2]))))}))
        elif len(sys.argv) >= 3 and sys.argv[1] == "frames": print(json.dumps({"clips_cut": frames(sys.argv[2])}))
        else: print(__doc__); sys.exit(2)
    except (ValueError, RuntimeError, subprocess.CalledProcessError) as e:
        sys.exit(f"footage: {e}")


if __name__ == "__main__":
    main()
