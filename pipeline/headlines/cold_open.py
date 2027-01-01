#!/usr/bin/env python3
"""Cold open for the Deep Dive video (Max 2026-12-18): 3-5 s of real public footage of the key moment (the presiding officer
announcing the override) BEFORE the spine hook, with a lower-third label. The theme starts once, after the clip (the body's
audio begins with the bed at file 0, so prefixing the clip makes the single onset land at the clip's length).

Sources: public-domain / US-government footage reachable from the cloud (house.gov, senate.gov, whitehouse.gov, DVIDS). Never
YouTube or C-SPAN. No clean clip: a still with a quote card, and the result says so. No still either: mode "none" with a note.
A cold open that is present but wrong fails the run, and so does a production.json with no "cold_open" block (Max 2026-12-18:
every Deep Dive video gets one): write the block, or {"skip": "<why>"} when no clip or still exists.

production.json:  "cold_open": {"clip": "<url|path>", "start": 12.0, "secs": 4.0, "label": "House overrides veto, 415-5",
                  "source": "house.gov", "caption": "<the speaker's words, optional>",
                  "still": "<url|path>", "quote": "<the line>"}
Usage: python3 cold_open.py <work-dir> <production.json> [--bed theme.mp3]   (after checks.py passes: body.mp4 <- final.mp4)
Writes <work>/cold_open.json and replaces final.mp4 (the body is kept as body.mp4).
"""
import json, os, re, shutil, subprocess, sys, glob, textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MIN_SECS, MAX_SECS, WHOLE_MAX_SECS = 3.0, 5.0, 15.0
OK_HOSTS = ("house.gov", "senate.gov", "whitehouse.gov", "dvidshub.net", "defense.gov")
BAD_HOSTS = ("youtube.com", "youtu.be", "c-span.org")
SAFE = (60, 270, 860, 1500)  # x0, y0, x1, y1 house box (analysis/safe-areas/profiles.json)


def host_ok(url):
    if not url.startswith("http"): return True
    h = url.split("/")[2].lower()
    if any(h == b or h.endswith("." + b) for b in BAD_HOSTS): return False
    return any(h == g or h.endswith("." + g) for g in OK_HOSTS)


def _font():
    for p in glob.glob(os.path.join(os.path.dirname(__file__), "..", "longform", "ref-2026-12-07", "build", "fonts", "**", "*.ttf"), recursive=True) + \
             ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return p
    return ""


def _txt(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019").replace("%", "\\%")


QUOTE_CHARS, QUOTE_LINES = 20, 5  # 54 px type in the 800 px house box: ~20 characters a line, 5 lines fill the 420 px card


def wrap_quote(q):
    """The still's quote card text, wrapped to QUOTE_CHARS a line (12-19: an unwrapped quote ran off the card and every run
    hand-typed the line breaks). Breaks the writer already put in are kept."""
    return "\n".join(l for part in str(q).split("\n") for l in (textwrap.wrap(part.strip(), QUOTE_CHARS) or [""]))


def quote_problems(spec):
    """[errors] a still's quote that cannot fit the card even wrapped."""
    q = (spec or {}).get("quote")
    if not q or not (spec or {}).get("still"): return []
    lines = wrap_quote(q).split("\n")
    if len(lines) > QUOTE_LINES: return [f"cold_open.quote wraps to {len(lines)} lines, the card holds {QUOTE_LINES}: cut it to the spoken line (about {QUOTE_CHARS * QUOTE_LINES} characters)"]
    if max(len(l) for l in lines) > QUOTE_CHARS + 4: return [f"cold_open.quote has a word too long for the card: \"{max(lines, key=len)}\""]
    return []


# Never cut a speaker off (Max 12-22: "we cut off the cold open before she says stand ... we do that a lot"). The 12-22
# clip ended 0.03 s before "stand" and a 0.15 s fade swallowed the rest; the gate only compared the quote's first 40
# characters. Now the clip's caption is the speaker's whole line, and every word of it must be heard in the clip itself.
def _words(t):
    return re.findall(r"[a-z0-9]+", str(t).lower().replace("\u2019", "'").replace("'", ""))


def cut_off_problems(said, heard):
    """[errors] when the clip does not carry every word of `said` (the speaker's line), above all its last word.
    said = the caption / quote; heard = a transcript of the clip's own audio (only the clip, not what follows)."""
    want, got = _words(said), _words(heard)
    if not want: return ["the clip has no caption: write the speaker's whole line in cold_open.caption so the gate can hear it all"]
    i, missed = 0, []
    for w in want:
        j = got.index(w, i) if w in got[i:] else -1
        if j < 0: missed.append(w)
        else: i = j + 1
    if not missed: return []
    if missed[-1] == want[-1] or want[-1] not in got:
        return [f"the clip cuts the speaker off: \"{want[-1]}\" (the line's last word) is not heard; end the clip after it, on a pause"]
    if missed[0] == want[0]:
        return [f"the clip starts after the speaker's first word \"{want[0]}\"; start it on a pause before the line"]
    return [f"words of the line not heard in the clip: {', '.join(missed)}"] if len(missed) > 1 else []


def hear(path, secs=None):
    """Transcript of the first `secs` of path's audio (whisper-cli from setup.sh). Raises when whisper is missing: an
    unchecked clip is not a passed clip."""
    wh, model = os.environ.get("WHISPER"), os.environ.get("WHISPER_MODEL")
    if not (wh and model and os.path.exists(wh) and os.path.exists(model)):
        raise RuntimeError("whisper missing: run `source /root/shorts-env/env.sh` (pipeline/setup.sh) so the clip can be heard")
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        wav = os.path.join(t, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *(["-t", f"{secs:.3f}"] if secs else []), "-i", path, "-vn", "-ac", "1",
                        "-ar", "16000", "-af", "apad=pad_dur=0.7", wav], check=True)
        return subprocess.run([wh, "-m", model, "-f", wav, "-nt"], capture_output=True, text=True, check=True).stdout.strip()


DARK_SECS = 0.2  # a picture gone black this long is seen as a hole


def dark_spells(*inp):
    """[(start, seconds)] where the picture is black. inp = ffmpeg's input arguments. 12-29: a network's shot cut to black for 0.7 s
    under the speaker's words, every check passed, and it was found by eye. Only true black counts: night footage has grain and lights."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *inp, "-an", "-vf", f"scale=180:-2,blackdetect=d={DARK_SECS}:pic_th=0.98:pix_th=0.04", "-f", "null", "-"],
                         capture_output=True, text=True, check=True).stderr
    return [(float(a), float(d)) for a, d in re.findall(r"black_start:\s*([\d.]+).*?black_duration:\s*([\d.]+)", log)]


def dark_problems(name, spells, ok=None):
    """[errors] unless the clip's "dark_ok" says why the scene really is black."""
    if str(ok or "").strip(): return []
    return [f'{name}: the picture is black for {d:.1f} s from {a:.1f} s into it; use an unbroken shot of the same words (or "dark_ok": "<why the scene is really black>")' for a, d in spells]


# 12-31: NBC's clip flashes white right after the speaker's last word. The cut showed it for 0.6 s, every check passed, and it was found
# by eye. A wash lifts the darkest tenth of the picture AND flattens it. A hard cut to a hazy scene does both too (measured on a Navy
# missile launch), so a wash also has to reach white, or be the last picture, which is held to the end of the beat.
WASH_LIFT = 40       # of 255: how far the darkest tenth rises over the clip's usual level
WASH_FLAT = 0.8      # the light-to-dark range shrinks below this share of the usual one
WASH_WHITE = 0.35    # ... and below this share at its whitest
WASH_FRAMES = 3      # a press camera's flash lasts one or two pictures


def flash_spells(*inp):
    """[(start, seconds)] where the picture washes out to white, or stops on a washed-out picture. inp = ffmpeg's input arguments."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostats", *inp, "-an", "-vf", "fps=30,scale=180:-2,format=yuv420p,signalstats,metadata=print:file=-", "-f", "null", "-"],
                         capture_output=True, text=True, check=True).stdout
    low, high = ([float(v) for v in re.findall(rf"signalstats\.{k}=([\d.]+)", raw)] for k in ("YLOW", "YHIGH"))
    return wash_spells(low, high)


def wash_spells(low, high, fps=30):
    """low, high = the 10th and 90th percentile of brightness in each picture."""
    if not low: return []
    mid = lambda a: sorted(a)[len(a) // 2]
    rng = [h - l for l, h in zip(low, high)]
    base, usual = mid(low), mid(rng)
    washed = [l - base >= WASH_LIFT and r <= WASH_FLAT * usual for l, r in zip(low, rng)]
    out, i, n = [], 0, len(washed)
    while i < n:
        j = i
        while j < n and washed[j]: j += 1
        if j > i:
            white = j - i >= WASH_FRAMES and min(rng[i:j]) <= WASH_WHITE * usual
            held = j == n and (j - i <= WASH_FRAMES or len(set(zip(low[-3:], high[-3:]))) == 1)
            if white or held: out.append((i / fps, (j - i) / fps))
        i = max(j, i + 1)
    return out


def flash_problems(name, spells, ok=None):
    """[errors] unless the clip's "flash_ok" says why the picture really goes white."""
    if str(ok or "").strip(): return []
    return [f'{name}: the picture washes out to white for {d:.1f} s from {a:.1f} s into it; end the clip before the flash, or hold its last clean picture (or "flash_ok": "<why it is really white>")' for a, d in spells]


# A name label or caption never sits on the speaker's face (12-30: in the first render of the Waltz video both did, in two clips; no
# check looked, and it was found by eye). Faces are looked for in the bare pictures, before anything is drawn on them.
FACE_MIN = 200          # px, on the 1080x1920 frame: smaller finds are mostly hands, medals and faces far back in a crowd
FACE_COVERED = 0.25     # of the face box's height under one box (the published videos of 12-24 and 12-26 to 12-30, both cuts, reach 0.16 in one picture)
LABEL_BOX = (60, 1140, 860, 1256)     # stage.html .clip .l3
CAPTION_BOX = (60, 1330, 860, 1490)   # stage.html #cap


def cold_boxes(caption):
    """The boxes _caption and _lower_third draw on the cold open."""
    boxes = [(SAFE[0], 1280, SAFE[2], 1430)]
    n = len(caption_lines(caption))
    return boxes + ([(SAFE[0], 1210 - 66 * n, SAFE[2], 1250)] if n else [])


def find_faces(path):
    """[(x, y, w, h)] of the frontal faces in one picture. Needs OpenCV (setup.sh): an unchecked clip is not a passed clip."""
    try: import cv2
    except ImportError: raise RuntimeError("OpenCV missing: run `bash pipeline/setup.sh` so the faces can be checked")
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if g is None: raise RuntimeError(f"cannot read {path}")
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    k = 0.4
    g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    found = [tuple(int(v / k) for v in f) for f in det.detectMultiScale(g, 1.05, 6, minSize=(int(FACE_MIN * k),) * 2)]
    return [f for f in found if not any(_collar(f, o) for o in found)]


def _collar(f, o):
    """A smaller find on or just under a bigger face is its collar and tie knot, which the detector also takes for a face."""
    return f[2] < 0.8 * o[2] and min(f[0] + f[2], o[0] + o[2]) - max(f[0], o[0]) > 0.5 * f[2] and o[1] < f[1] < o[1] + 1.3 * o[3]


def covered(faces, boxes):
    """True when one box hides FACE_COVERED of a face's height across at least half its width."""
    for x, y, w, h in faces:
        for x0, y0, x1, y1 in boxes:
            if min(x + w, x1) - max(x, x0) >= w / 2 and min(y + h, y1) - max(y, y0) >= FACE_COVERED * h: return True
    return False


def face_problems(name, pictures, boxes, ok=None):
    """[errors] when a face is covered in two of the sampled pictures and in a third of them. "face_ok" says why it is fine."""
    if str(ok or "").strip(): return []
    hit = sum(covered(find_faces(p), boxes) for p in pictures)
    if hit < min(2, len(pictures)) or hit * 3 < len(pictures): return []
    return [f'{name}: the name label or caption covers a face in {hit} of {len(pictures)} pictures looked at; recrop so every face ends above y {min(b[1] for b in boxes)} (or "face_ok": "<why it is not a speaker\'s face>")']


def bare_pictures(src, start, secs, tmp):
    """The cold open's pictures as FIT draws them, with no label or caption: about three a second."""
    d = os.path.join(tmp, "faces"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", f"{secs:.2f}", "-i", src, "-filter_complex", FIT + ",fps=3[v]", "-map", "[v]", "-q:v", "3", os.path.join(d, "%03d.jpg")], check=True)
    return sorted(glob.glob(os.path.join(d, "*.jpg")))


def _get(src, dest):
    if src.startswith("http"):
        subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", dest, src], check=True)
    else:
        shutil.copy(src, dest)


def _lower_third(label, source):
    f = _font(); ff = f":fontfile={f}" if f else ""
    return (f"drawbox=x={SAFE[0]}:y=1280:w={SAFE[2]-SAFE[0]}:h=150:color=black@0.72:t=fill,"
            f"drawtext=text='{_txt(label)}'{ff}:fontcolor=white:fontsize=46:x={SAFE[0]+24}:y=1304,"
            f"drawtext=text='{_txt(source)}'{ff}:fontcolor=0xF07F2A:fontsize=34:x={SAFE[0]+24}:y=1376")


def caption_lines(text, width=26):
    lines, cur = [], ""
    for w in str(text or "").split():
        if cur and len(cur) + 1 + len(w) > width: lines.append(cur); cur = w
        else: cur = f"{cur} {w}".strip()
    return lines + ([cur] if cur else [])


def _caption(text, width=26):
    """The speaker's own words on the clip (Max 12-19: "caption her words only"), in lines of about 26 characters, in a dark
    box above the lower third. Empty text draws nothing. Returns a filter prefix ending in a comma, or ""."""
    lines = caption_lines(text, width)
    if not lines: return ""
    f = _font(); ff = f":fontfile={f}" if f else ""
    lh, top = 66, 1260 - 30 - 66 * len(lines) - 20
    out = f"drawbox=x={SAFE[0]}:y={top}:w={SAFE[2]-SAFE[0]}:h={66 * len(lines) + 40}:color=black@0.72:t=fill,"
    for i, l in enumerate(lines):
        out += f"drawtext=text='{_txt(l)}'{ff}:fontcolor=white:fontsize=52:x={SAFE[0]+24}:y={top + 22 + i * lh},"
    return out


FIT = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30[bg];"
       "[b]scale=1080:-2:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2")


def build_prefix(spec, tmp):
    """Returns (path, mode, note). Tries the clip, then the still + quote card; mode 'none' when neither works."""
    secs = float(spec.get("secs") or 4.0)
    label, source = spec.get("label", ""), spec.get("source", "")
    tail = f",{_caption(spec.get('caption', ''))}{_lower_third(label, source)},fade=t=out:st={secs-0.15:.2f}:d=0.15,fps=30,format=yuv420p[v]"
    out = os.path.join(tmp, "prefix.mp4")
    note = ""
    clip = spec.get("clip")
    if clip and not host_ok(clip): note = f"clip host not allowed ({clip.split('/')[2]}); "
    elif clip:
        try:
            src = os.path.join(tmp, "clip.src"); _get(clip, src)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(spec.get("start", 0)), "-t", f"{secs:.2f}", "-i", src,
                            "-filter_complex", FIT + tail, "-map", "[v]", "-map", "0:a:0?", "-af", f"aresample=48000,loudnorm=I=-16:TP=-2,apad=whole_dur={secs:.2f},atrim=0:{secs:.2f},afade=t=out:st={secs-0.04:.2f}:d=0.04",
                            "-ac", "2", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-t", f"{secs:.2f}", out], check=True, capture_output=True)
            return out, "clip", note.strip()
        except Exception as e:
            note += f"clip failed ({type(e).__name__}); "
    still = spec.get("still")
    if still and host_ok(still):
        try:
            img = os.path.join(tmp, "still.src"); _get(still, img)
            q = wrap_quote(spec.get("quote", "")) if spec.get("quote") else ""
            f = _font(); ff = f":fontfile={f}" if f else ""
            qcard = f",drawbox=x={SAFE[0]}:y=560:w={SAFE[2]-SAFE[0]}:h=420:color=black@0.7:t=fill,drawtext=text='\u201c{_txt(q)}\u201d'{ff}:fontcolor=white:fontsize=54:x={SAFE[0]+30}:y=640:line_spacing=12" if q else ""
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{secs:.2f}", "-i", img, "-f", "lavfi", "-t", f"{secs:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
                            "-filter_complex", FIT + qcard + tail, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-t", f"{secs:.2f}", out], check=True, capture_output=True)
            return out, "still", (note + "no clean clip: still with quote card").strip()
        except Exception as e:
            note += f"still failed ({type(e).__name__}); "
    return None, "none", (note + "no clip and no still: video runs without a cold open").strip()


TAIL_SECS = 0.3  # the clip's room tone runs this far past the cut (dd30_gate MIN_XFADE_S = 0.25)
TAIL_UNDER_DB = 12.0  # a tail this close to the clip's loudest moment is somebody's next word, not room tone


def room_tail(x, k, sr):
    """x = the clip's sound from its start on (mono or stereo float), k = the cut in samples. Returns (tail, kind): the sound to run past the
    cut, faded to nothing. First choice is what the recording goes on with; when that is a word, or the file ends there, the clip's own last
    moment played backwards; when that is loud too, None. The body is never touched, so the theme starts whole at the cut (12-24: the room
    tone stopped dead at 4.60 s, dd30_gate failed "abrupt jump", and the run mixed the tail by hand)."""
    import numpy as np
    n, w = int(TAIL_SECS * sr), int(0.05 * sr)
    lev = lambda a: max((float(np.sqrt((a[i:i + w] ** 2).mean())) for i in range(0, max(len(a) - w + 1, 1), w)), default=0.0)
    limit = lev(x[:k]) * 10 ** (-TAIL_UNDER_DB / 20)
    fade = np.linspace(1, 0, n, dtype=np.float32).reshape((n,) + (1,) * (x.ndim - 1))
    for tail, kind in ((x[k:k + n], "its own"), (x[max(k - n, 0):k][::-1], "mirrored")):
        if len(tail) == n and 0 < lev(tail) <= limit: return tail * fade, kind
    return None, "none"


def opening_sound(src, start, secs, cut, tmp):
    """opening.wav: the clip's sound up to the cut plus its room tail. Returns (path, kind), or (None, "none") to keep the plain cut."""
    import wave
    import numpy as np
    sr = 48000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", f"{secs + TAIL_SECS + 0.1:.2f}", "-i", src, "-vn", "-af", "aresample=48000,loudnorm=I=-16:TP=-2",
                          "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    x, k = np.frombuffer(raw, np.float32).reshape(-1, 2), int(round(cut * sr))
    if len(x) < k: return None, "none"
    tail, kind = room_tail(x, k, sr)
    if tail is None: return None, "none"
    out = os.path.join(tmp, "opening.wav")
    with wave.open(out, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(np.concatenate([x[:k], tail]), -1, 1) * 32767).astype("<i2").tobytes())
    return out, kind


LOOP_SECS = 0.6  # stage.html's loop hold: the last frames of the file


def loop_overlay(prefix, body, tmp):
    """(still, seconds) to draw the cold open's first frame over the body's last LOOP_SECS (Max 12-23: an ending that leads back
    into the opening), so a replay runs on into the speaker's line. Sound untouched."""
    still = os.path.join(tmp, "loop.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", prefix, "-frames:v", "1", still], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", body]).decode())
    return still, d - LOOP_SECS


def attach(work, spec, loop=False):
    body, final = os.path.join(work, "body.mp4"), os.path.join(work, "final.mp4")
    # body.mp4 is always the latest step-8 mix: a final.mp4 newer than body.mp4 is a fresh mix (checks.py rewrote it); after
    # attaching, body is stamped to final's time, so a re-run of 8.5 alone does not wrap the cold open around itself.
    if not os.path.exists(body) or os.path.getmtime(final) > os.path.getmtime(body): shutil.copy(final, body)
    tmp = os.path.join(work, "cold_open_tmp"); os.makedirs(tmp, exist_ok=True)
    pre, mode, note = build_prefix(spec, tmp)
    res = {"mode": mode, "note": note, "secs": 0.0, "whole": bool(spec.get("whole_announcement"))}
    if pre:
        res["secs"] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", pre]).decode())
        extra, v1 = [], "[1:v]setsar=1,fps=30[v1];"
        if loop and mode == "clip":
            still, at = loop_overlay(pre, body, tmp)
            extra, v1 = ["-i", still], f"[1:v][2:v]overlay=0:0:enable='gte(t,{at:.3f})',setsar=1,fps=30,format=yuv420p[v1];"
            res["loops_to"] = "the cold open's first frame"
        snd, res["room_tail"] = opening_sound(os.path.join(tmp, "clip.src"), spec.get("start", 0), float(spec.get("secs") or 4.0), res["secs"], tmp) if mode == "clip" else (None, "none")
        if snd:  # the room tone fades out under the theme's first moment; the body plays as mixed, delayed to the cut
            extra += ["-i", snd]
            joined = (f"[v0][v1]concat=n=2:v=1:a=0[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay={round(res['secs'] * 48000)}S:all=1[a1];"
                      f"[a1][{1 + len(extra) // 2}:a]amix=inputs=2:duration=first:normalize=0[a]")
        else:
            joined = ("[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];"
                      "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-i", body, *extra, "-filter_complex",
                        "[0:v]setsar=1,fps=30[v0];" + v1 + joined, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", final], check=True)
    st = os.stat(final); os.utime(body, ns=(st.st_atime_ns, st.st_mtime_ns))
    json.dump(res, open(os.path.join(work, "cold_open.json"), "w"), indent=1)
    return res


def problems(res, onset):
    """res = cold_open.json; onset = the theme's measured first onset in final.mp4 (seconds) or None when not measured.
    Passes: clip present, or the fallback noted, length 3-5 s, one theme onset at the clip's end. mode 'none' passes only with a note."""
    out = []
    mode = res.get("mode")
    if mode not in ("clip", "still", "none"): return ["cold open: no result recorded (cold_open.json missing or malformed)"]
    if mode == "none":
        return [] if res.get("note") else ["cold open: skipped with no reason noted"]
    if mode == "still" and not res.get("note"): out.append("cold open: still used but the fallback is not noted")
    top = WHOLE_MAX_SECS if res.get("whole") else MAX_SECS  # Max 12-18: "the whole clip": a whole spoken announcement may run to 15 s
    if not MIN_SECS - 0.05 <= res.get("secs", 0) <= top + 0.05: out.append(f"cold open runs {res.get('secs', 0):.2f} s, needs {MIN_SECS:.0f} to {top:.0f}")
    if onset is not None and abs(onset - res.get("secs", 0)) > 0.1: out.append(f"theme onset at {onset:.2f} s, not right after the cold open ({res.get('secs', 0):.2f} s)")
    return out


def missing_spec(spec):
    """The failure text when production.json has no cold_open block (Max 2026-12-18: every Deep Dive video gets one), else None."""
    if spec: return None
    return 'cold_open: production.json has no "cold_open" block; add {"clip", "start", "secs", "label", "source"} (or a still + quote), or {"skip": "<why>"}'


def main():
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    work, prod_p = sys.argv[1:3]
    spec = json.load(open(prod_p)).get("cold_open")
    if not spec: sys.exit(missing_spec(None))
    bad = quote_problems(spec)
    if bad: sys.exit("cold_open: " + "; ".join(bad))
    if spec.get("skip"):
        json.dump({"mode": "none", "note": spec["skip"], "secs": 0.0}, open(os.path.join(work, "cold_open.json"), "w")); return
    import lively
    res = attach(work, spec, loop=lively.applies(json.load(open(prod_p))))
    if res["mode"] == "clip":
        try: res["heard"] = hear(os.path.join(work, "final.mp4"), res["secs"])
        except Exception as e: sys.exit(f"cold_open: could not hear the clip ({e})")
        json.dump(res, open(os.path.join(work, "cold_open.json"), "w"), indent=1)
        cut = cut_off_problems(spec.get("caption") or spec.get("quote") or "", res["heard"])
        if cut: sys.exit("cold_open: " + "; ".join(cut) + f' (heard: "{res["heard"]}")')
        dark = dark_problems("the clip", dark_spells("-ss", str(spec.get("start", 0)), "-t", str(spec.get("secs") or 4.0), "-i", os.path.join(work, "cold_open_tmp", "clip.src")), spec.get("dark_ok"))
        if dark: sys.exit("cold_open: " + "; ".join(dark))
        flash = flash_problems("the clip", flash_spells("-ss", str(spec.get("start", 0)), "-t", str(spec.get("secs") or 4.0), "-i", os.path.join(work, "cold_open_tmp", "clip.src")), spec.get("flash_ok"))
        if flash: sys.exit("cold_open: " + "; ".join(flash))
        tmp = os.path.join(work, "cold_open_tmp")
        hid = face_problems("the clip", bare_pictures(os.path.join(tmp, "clip.src"), spec.get("start", 0), float(spec.get("secs") or 4.0), tmp), cold_boxes(spec.get("caption")), spec.get("face_ok"))
        if hid: sys.exit("cold_open: " + "; ".join(hid))
    print(json.dumps(res))
    bed = sys.argv[sys.argv.index("--bed") + 1] if "--bed" in sys.argv else None
    if res["mode"] != "none" and bed:
        import numpy as np, polish
        SR = 8000
        aud = lambda *a: np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", *a, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32)
        mix = aud("-i", os.path.join(work, "final.mp4"))
        errs = polish.music_problems(aud("-t", f"{len(mix)/SR:.2f}", "-i", bed), mix, SR, offset=res["secs"])
        errs += problems(res, None)
        # the 90 s limit counts the cold open too (12-19: checks.py passed an 85.3 s body that ran 90.3 s with its clip)
        import checks, rubric
        tot = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(work, "final.mp4")]).decode())
        if tot > checks.MAX_SECS + 0.05 and not rubric.length_waived(json.load(open(os.path.join(work, "timeline.json"))), tot):
            errs.append(f"final.mp4 runs {tot:.1f} s with the cold open, over {checks.MAX_SECS:.0f} s: shorten a line or the clip")
        if errs: sys.exit("cold_open: " + "; ".join(errs))


if __name__ == "__main__":
    main()
