#!/usr/bin/env python3
"""A "What TikTok left out" video from one file, in one command. Claude writes gap.json; scripts do the rest.

  gap_build.py script <gap.json>                              the script as Max reads it (send this first)
  gap_build.py run <gap.json> --out <dir> [--work <dir>]      gate, voice, timeline, stills, render, mix, checks, cover, caption
  gap_build.py run ... --stills                               stop after the voice and the stills

Needs `source ~/shorts-env/env.sh` (pipeline/setup.sh) for speech-to-text. A run stops at the first step that fails.
gap.json is explained in plugins/litmus/skills/tiktok-left-out/SKILL.md; worked example: examples/2026-12-23-trump-accounts/.
The render waits for Max: "script_ok" holds his words and the time, or "held": true for a run he scheduled.
"""
import argparse, base64, difflib, hashlib, html.parser, json, os, re, shutil, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..")
sys.path[:0] = [HERE, os.path.join(PIPE, "tools"), os.path.join(PIPE, "headlines")]
import tiktok_count as C  # noqa: E402
import gap_gate as gate  # noqa: E402
from story_vo import VOICE  # noqa: E402

FONTS = os.path.join(PIPE, "longform", "ref-2026-12-07", "build", "fonts")
BED = os.path.join(PIPE, "music", "litmus-reading-take3-straight-bd9a4700.mp3")
MODEL, SETTINGS, PACE = "eleven_v4", {"stability": 0.5, "similarity_boost": 0.8, "style": 0}, 1.12
CACHE = os.path.expanduser("~/.cache/litmus-gap-vo")
LONGEST = 35.0


def die(m):
    sys.exit("build: " + m)


def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode:
        die(f"{os.path.basename(str(cmd[0]))} failed: {(r.stderr or r.stdout).strip()[-700:]}")
    return r


def fetch(src, base, dest):
    """A local file next to gap.json, a TikTok page, or a direct https link."""
    p = os.path.join(base, src)
    if not src.startswith("http"):
        return p if os.path.exists(p) else die(f"no file {p}")
    if not os.path.exists(dest):
        if "tiktok.com/" in src:
            sh(C.YT + ["-f", "b[ext=mp4]/b", "-o", dest, src])
        else:
            sh(["curl", "-sSfL", "--max-time", "120", "-A", "Mozilla/5.0", "-o", dest, src])
    return dest


def hear(path, start=None, secs=None):
    """[(word, start, end)] heard in a file."""
    w, m = os.environ.get("WHISPER"), os.environ.get("WHISPER_MODEL")
    if not (w and m):
        die("speech-to-text is not set up: run pipeline/setup.sh, then source ~/shorts-env/env.sh")
    wav = path + ".16k.wav"
    sh(["ffmpeg", "-v", "error", "-y"] + (["-ss", str(start), "-t", str(secs)] if secs else []) + ["-i", path, "-ac", "1", "-ar", "16000", wav])
    sh([w, "-m", m, "-f", wav, "-ml", "1", "-sow", "-np", "-oj", "-of", wav])
    return [(s["text"].strip(), s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000) for s in json.load(open(wav + ".json"))["transcription"] if s["text"].strip()]


def bare(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def place(said, heard, secs):
    """Times for the checked words of the clip, from the words heard in it. Refuses a clip whose end is not heard."""
    a, h = said.split(), [x for x in heard if bare(x[0])]
    m = difflib.SequenceMatcher(None, [bare(x) for x in a], [bare(x[0]) for x in h], autojunk=False)
    at = {i + k: h[j + k][1] for i, j, n in m.get_matching_blocks() for k in range(n)}
    if len(at) < .6 * len(a):
        die(f"the clip does not say clip.said. Heard: {' '.join(x[0] for x in h)!r}")
    if len(a) - 1 not in at and len(a) - 2 not in at:
        die("the end of clip.said is not heard in the clip: make clip.secs longer")
    known = sorted(at)
    for i in range(len(a)):
        if i not in at:
            lo, hi = max((k for k in known if k < i), default=None), min((k for k in known if k > i), default=None)
            t0, t1 = at[lo] if lo is not None else 0, at[hi] if hi is not None else secs - .1
            i0, i1 = lo if lo is not None else -1, hi if hi is not None else len(a)
            at[i] = t0 + (t1 - t0) * (i - i0) / (i1 - i0)
    return [[w, round(at[i], 3), 0] for i, w in enumerate(a)]


def voice(lines, work, say):
    """The anchor's lines with every word timed. A line whose words and neighbours did not change is not billed again."""
    os.makedirs(CACHE, exist_ok=True); os.makedirs(os.path.join(work, "vo"), exist_ok=True)

    def spoken(t):
        for k, v in (say or {}).items():
            t = t.replace(k, v)
        return t

    def one(i):
        body = {"text": spoken(lines[i]), "model_id": MODEL, "voice_settings": SETTINGS}
        if i: body["previous_text"] = " ".join(map(spoken, lines[:i]))
        if i < len(lines) - 1: body["next_text"] = spoken(lines[i + 1])
        key = os.path.join(CACHE, hashlib.sha256((VOICE + json.dumps(body, sort_keys=True)).encode()).hexdigest()[:24] + ".json")
        fresh = not os.path.exists(key)
        if fresh:
            req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json", "xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy")})
            j = json.load(urllib.request.urlopen(req, timeout=120)); json.dump({"audio": j["audio_base64"], "alignment": j["alignment"]}, open(key, "w"))
        j = json.load(open(key)); mp3 = os.path.join(work, "vo", f"{i + 1:02d}.mp3"); open(mp3, "wb").write(base64.b64decode(j["audio"]))
        sh(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", f"atempo={PACE}", "-ar", "48000", mp3[:-3] + "wav"])
        a, words, cur = j["alignment"], [], None
        for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
            if ch.isspace():
                cur = None
            elif cur is None:
                cur = [ch, s, e]; words.append(cur)
            else:
                cur[0] += ch; cur[2] = e
        shown = lines[i].split()
        if len(shown) == len(words):   # captions keep the written word when "say" changes how it is read
            words = [[w, s, e] for w, (_, s, e) in zip(shown, words)]
        return [[w, s / PACE, e / PACE] for w, s, e in words], fresh

    with ThreadPoolExecutor(3) as ex:
        got = list(ex.map(one, range(len(lines))))
    print(f"voice: {sum(f for _, f in got)} of {len(got)} lines billed, {sum(len(l) for l, (_, f) in zip(lines, got) if f)} characters")
    return [w for w, _ in got]


class PdfWords(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.page, self.words, self.box = 0, [], None

    def handle_starttag(self, tag, at):
        if tag == "page": self.page += 1
        if tag == "word":
            d = dict(at); self.box = (self.page, float(d["xmin"]), float(d["ymin"]), float(d["xmax"]), float(d["ymax"]))

    def handle_data(self, t):
        if self.box and t.strip(): self.words.append((t.strip(), *self.box)); self.box = None


def pdf_shot(pdf, quote, out):
    """A crop of the PDF page around the quoted words, and where each quoted line sits in it."""
    p = PdfWords(); p.feed(sh(["pdftotext", "-bbox", pdf, "-"]).stdout)
    flat, q = [bare(w[0]) for w in p.words], [bare(w) for w in quote.split()]
    k = next((i for i in range(len(flat)) if flat[i:i + len(q)] == q), None)
    if k is None:
        die(f"those words are not in the PDF: {quote!r}")
    hit = p.words[k:k + len(q)]; page = hit[0][1]; lines = []
    for w in hit:
        if lines and abs(lines[-1][1] - w[3]) < 4: lines[-1][2] = max(lines[-1][2], w[4])
        else: lines.append([w[2], w[3], w[4], w[5]])
    x0, x1 = min(l[0] for l in lines), max(l[2] for l in lines)
    z = min(2.6, 740 / (x1 - x0)); left, top = max(0, x0 - 25 / z), max(0, lines[0][1] - 190 / z)
    sh(["pdftoppm", "-png", "-singlefile", "-f", str(page), "-l", str(page), "-r", f"{72 * z * 2:.2f}", "-x", f"{left * z * 2:.0f}", "-y", f"{top * z * 2:.0f}", "-W", "1600", "-H", "836", pdf, out[:-4]])
    return [[(a - left) * z, (t - top) * z, (b - a) * z, (y - t) * z] for a, t, b, y in lines]


def doc_picture(d, i, base, work):
    if d.get("card"):
        return {"quote": d["quote"]}
    name = f"doc-{i}.png"; out = os.path.join(work, name)
    if d.get("pdf"):
        marks = pdf_shot(fetch(d["pdf"], base, os.path.join(work, f"doc-{i}.pdf")), d["quote"], out)
    else:
        marks = json.loads(sh(["node", os.path.join(HERE, "doc.mjs"), d["url"], d["quote"], out]).stdout)["marks"]
    return {"img": name, "marks": marks}


def note(g, c):
    """The small print under the tally, from the count itself."""
    import datetime as dt
    f = lambda s: dt.datetime.strptime(s, "%Y-%m-%d").strftime("%b. %-d").replace("May.", "May")
    t = C.tally(c)
    s = f"The 10 most-viewed TikToks we found on {c['topic'] if C.on_claim(c) == C.TOP else c['covers']}, {f(c['from'])} to {f(c['to'])}, {c['to'][:4]}, spoken and on screen."
    if C.on_claim(c) < C.TOP:
        s += " " + C.claim_line(c)
    if t["later"]:
        s += f" No. {t['later']['rank']}, {t['later']['name'] if t['later']['name'] != 'Creator' else 'a creator'}, did say it" + (f": {g['later_said']}." if g.get("later_said") else ".")
    return s


def hole(l):
    """Seconds a scene stands without its big words, which land on the spoken word "big_at" (stage.html cue)."""
    b = str(l["scene"].get("big_at") or "").lower()
    return next((w[1] for w in l["words"] if b and w[0].lower().startswith(b)), l["start"]) - l["start"]


def timeline(g, c, base, work):
    k = g["clip"]; src = fetch(k["file"], base, os.path.join(work, "source.mp4")); s0, n = float(k["start"]), float(k["secs"])
    shutil.rmtree(os.path.join(work, "clip"), ignore_errors=True); os.makedirs(os.path.join(work, "clip"))
    fx = float(k.get("focus", .5))
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(s0), "-t", str(n + .3), "-i", src, "-vf", f"fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{fx}:0", "-q:v", "2", os.path.join(work, "clip", "%04d.jpg")])
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(s0), "-t", str(n), "-i", src, "-vn", "-ar", "48000", "-ac", "2", os.path.join(work, "clip.wav")])
    frames = sorted(os.listdir(os.path.join(work, "clip"))); bg = "clip/" + frames[min(len(frames) - 1, int(float(k.get("still", n / 2)) * 30))]
    words = place(k["said"], hear(src, s0, n), n)
    lines = [{"start": 0, "end": n, "words": words, "scene": {"type": "hook", "y": k.get("y", 400), "frames": len(frames), **g["hook"]}}]
    vo, t = voice([s["line"].strip() for s in g["scenes"]], work, g.get("say")), n + .12
    for i, (s, w) in enumerate(zip(g["scenes"], vo)):
        s = {x: y for x, y in s.items() if x != "line"}
        if s["type"] == "tally":
            s.update({x: y for x, y in C.tally(c).items() if x != "later"}, note=note(g, c))
        if s["type"] in ("card", "ask"):
            s["bg"] = bg
        if s.get("doc"):
            s["doc"] = doc_picture(s["doc"], i, base, work)
        w = [[a, round(t + b, 3), round(t + e, 3)] for a, b, e in w]
        lines.append({"start": round(t, 3), "end": w[-1][2], "words": w, "scene": s, "vo": i + 1})
        t = w[-1][2] + (.28 if i == len(vo) - 2 else .2)
    fonts = [["A", "archivo/files/archivo-latin-wdth-normal.woff2", ";font-weight:100 900;font-stretch:62% 125%"], ["N", "newsreader/files/newsreader-latin-500-normal.woff2"], ["I", "instrument-sans/files/instrument-sans-latin-600-normal.woff2"]]
    tl = {"lines": lines, "total": round(lines[-1]["end"] + 2.4, 2), "fonts": [[f[0], "file://" + os.path.abspath(os.path.join(FONTS, f[1])), *f[2:]] for f in fonts]}
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False)
    print(f"timeline: {tl['total']} s")
    for i, l in enumerate(lines):
        if (gap := hole(l)) > 1.5:
            print(f"LOOK: scene {i}'s headline is empty for {gap:.1f} s, which no still shows: put big_at on an earlier word, or leave it out")
    if tl["total"] > LONGEST:
        die(f"{tl['total']} s is over {LONGEST:.0f} s: cut words")
    return tl


def mix(tl, work):
    """The speaker's own sound, the anchor, and the theme ducked under both, at -14.5 LUFS."""
    v, T, clip = [l for l in tl["lines"] if l.get("vo")], tl["total"], tl["lines"][0]["end"]
    ins = ["-i", BED, "-i", os.path.join(work, "clip.wav")] + [x for l in v for x in ("-i", os.path.join(work, "vo", f"{l['vo']:02d}.wav"))]
    lv = sh(["ffmpeg", "-hide_banner", "-i", os.path.join(work, "clip.wav"), "-af", "loudnorm=print_format=json", "-f", "null", "-"]).stderr
    gain = max(-12, min(24, -16 - float(re.search(r'"input_i" : "(-?[\d.]+)"', lv)[1])))   # the clip as loud as the anchor
    f = f"[1:a]highpass=f=70,volume={gain:.1f}dB,acompressor=threshold=0.125:ratio=2.5:attack=10:release=150,afade=t=in:d=0.02,afade=t=out:st={clip - .1}:d=0.1[tr];"
    f += "".join(f"[{k + 2}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,areverse,afade=t=in:d=0.06,areverse,adelay={int(l['start'] * 1000)}:all=1[v{k}];" for k, l in enumerate(v))
    f += "[tr]" + "".join(f"[v{k}]" for k in range(len(v))) + f"amix=inputs={len(v) + 1}:normalize=0,acompressor=threshold=0.125:ratio=2:attack=15:release=200,apad=whole_dur={T}[vo];[vo]asplit[a1][a2];"
    f += f"[0:a]aresample=48000,atrim=0:{T},volume=0.28[bed];[bed][a1]sidechaincompress=threshold=0.05:ratio=4:attack=80:release=600[d];[d][a2]amix=inputs=2:normalize=0,afade=t=out:st={T - 1.2}:d=1.2,alimiter=limit=0.28:attack=5:release=80:level=false"
    ln = "loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json"
    last = lambda o: json.loads(o[o.rindex("{"):o.rindex("}") + 1])
    m = last(sh(["ffmpeg", "-hide_banner", *ins, "-filter_complex", f"{f},{ln}[a]", "-map", "[a]", "-f", "null", "-"]).stderr)
    ln += f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    m = last(sh(["ffmpeg", "-hide_banner", "-y", *ins, "-filter_complex", f"{f},{ln}[a]", "-map", "[a]", "-ar", "48000", "-t", str(T), os.path.join(work, "mix.wav")]).stderr)
    return {"lufs": float(m["output_i"]), "peak": float(m["output_tp"])}


NUMBER = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion percent dollars".split())


def plain_words(t):
    """Words without the numbers: speech-to-text writes "fifty-eight hundred" as 5,800, so numbers are listed for a listen instead."""
    return [w for w in (bare(x) for x in re.sub(r"[-\u2013\u2014]", " ", t).split()) if w.isalpha() and w not in NUMBER]


OPENER_HEARD = .85


def opener_heard(said, cut, secs):
    """The share of the speaker's opening words heard in the finished file, music included, and what was heard. The piece is heard alone, because
    speech-to-text can skip an opener inside a long file; three lengths, because a hard cut can blank a short one. The best one counts."""
    want, best = plain_words(said), (0.0, "")
    for more in (.3, 0, .8):
        got = [w[0] for w in hear(cut, 0.0001, secs + more)]
        n = sum(b.size for b in difflib.SequenceMatcher(None, want, plain_words(" ".join(got)), autojunk=False).get_matching_blocks())
        best = max(best, (n / max(1, len(want)), " ".join(got)), key=lambda x: x[0])
        if best[0] >= OPENER_HEARD: break
    return best


def cover_look(g, jpg):
    """What videos_page.py stage will say about this cover against the last 14 days, said before the render (2027-01-01: it was refused after it)."""
    import cover_gate, videos_page as vp
    day = g.get("date") or vp.today_pt(); own = f"tiktok-gap-{g.get('slug', '')}-{day.replace('-', '')}"
    return cover_gate.problems(cover_gate.fingerprint(jpg), vp.prior_covers(vp.load(), None, own), day, own)


def checks(tl, cut, m):
    """What is measured on the finished file."""
    e, d = [], float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cut]).stdout)
    if abs(d - tl["total"]) > .15: e.append(f"length {d:.2f} s, planned {tl['total']}")
    if not -15.5 <= m["lufs"] <= -13.5 or m["peak"] > -1: e.append(f"loudness {m['lufs']} LUFS, peak {m['peak']} dB")
    log = sh(["ffmpeg", "-hide_banner", "-i", cut, "-vf", "scale=270:-2,blackdetect=d=0.05:pic_th=0.995,freezedetect=n=0.0003:d=4", "-an", "-f", "null", "-"]).stderr
    if "black_start" in log: e.append("a black frame")
    fz = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", log)]
    if fz: e.append(f"the picture stands still for {max(fz):.1f} s")
    text = " ".join(w[0] for w in hear(cut)); want, got = plain_words(" ".join(w[0] for l in tl["lines"] for w in l["words"])), plain_words(text)
    miss = [w for op, i, j, _, _ in difflib.SequenceMatcher(None, want, got, autojunk=False).get_opcodes() if op in ("delete", "replace") for w in want[i:j]]
    nums = [x for x in text.split() if re.search(r"\d", x) or bare(x) in NUMBER]
    heard = 1 - len(miss) / max(1, len(want))
    print(f"heard {heard:.0%} of the script's words; numbers heard: {' '.join(nums)}" + (f"; listen for: {' '.join(miss)}" if miss else ""))
    if heard < .85: e.append("the finished file does not say the script")
    op = tl["lines"][0]; share, got = opener_heard(" ".join(w[0] for w in op["words"]), cut, op["end"])
    if share < OPENER_HEARD:
        e.append(f"the speaker's opening words are not clear in the finished file ({share:.0%} heard: {got!r}): use a cleaner recording of the same words, or start the clip on the part that is clear")
    return e, {"seconds": round(d, 2), **m, "heard": round(heard, 2), "opener_heard": round(share, 2), "numbers_heard": nums, "listen_for": miss}


def show_script(g, c):
    t = C.tally(c); out = [f"\"What TikTok left out\": {c['topic']}", "", f"Opens on {g['clip']['speaker']}: \"{g['clip']['said']}\"",
                           f"On screen from the first frame: {g['hook']['top']} / {g['hook']['big']} {g['hook']['side']} / {g['hook']['below']}".replace("\n", " "), ""]
    out += [f"Anchor: {s['line']}" for s in g["scenes"]]
    out += ["", f"Count: {t['n']} of the 10 most-viewed we found said it." + (f" No. {t['later']['rank']} did ({t['later']['name']})." if t["later"] else ""), f"On the claim: {C.claim_line(c)}", f"Source: {g['missing']['source']}, {g['missing']['url']}"]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["script", "run"]); ap.add_argument("gap"); ap.add_argument("--out"); ap.add_argument("--work"); ap.add_argument("--stills", action="store_true")
    a = ap.parse_args(); base = os.path.dirname(os.path.abspath(a.gap)); g, c = json.load(open(a.gap)), C.load(base)
    bad = gate.errors(g, c, base)
    if bad:
        die("the gate refuses this video:\n  " + "\n  ".join(bad))
    if a.cmd == "script":
        print(show_script(g, c)); return
    if not a.out: die("--out is needed")
    if not a.stills and not (str(g.get("script_ok", "")).strip() or g.get("held") is True):
        die('Max has not seen this script. Send him `gap_build.py script`, then put his words in "script_ok".')
    work, out = os.path.abspath(a.work or os.path.join("/tmp", "gap-" + os.path.basename(base))), os.path.abspath(a.out)
    os.makedirs(work, exist_ok=True); os.makedirs(out, exist_ok=True); t0 = time.time()
    said = lambda s: print(f"[{time.time() - t0:4.0f} s] {s}", flush=True)
    tl = timeline(g, c, base, work); said("voice and timeline")
    sh(["node", os.path.join(HERE, "render.mjs"), work] + (["--stills"] if a.stills else [])); said("stills" if a.stills else "frames")
    shutil.copytree(os.path.join(work, "stills"), os.path.join(out, "stills"), dirs_exist_ok=True)
    cover = os.path.join(work, "cover.json"); cv = dict(g["cover"]); cv["photo"] = os.path.abspath(os.path.join(base, cv["photo"])) if cv.get("photo") else die("cover.photo is needed")
    json.dump(cv, open(cover, "w"), ensure_ascii=False); jpg = os.path.join(out, "tiktok-cover.jpg"); tool = os.path.join(PIPE, "tools", "tiktok_cover.py")
    sh([sys.executable, tool, "render", cover, jpg]); sh([sys.executable, tool, "check", jpg]); said("cover")
    near = cover_look(g, jpg)
    if near:
        die("staging will refuse this cover, so change the photo, the words or the ground now:\n  " + "\n  ".join(near))
    open(os.path.join(out, "caption.txt"), "w").write(g["caption"]["text"].strip() + "\n" + " ".join(g["caption"]["hashtags"]) + "\n")
    open(os.path.join(out, "SCRIPT.md"), "w").write(show_script(g, c) + "\n")
    if a.stills:
        print("stills only: look at every one in " + os.path.join(out, "stills")); return
    m = mix(tl, work); cut = os.path.join(out, "cut-1080.mp4")
    sh(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(work, "frames", "%05d.jpg"), "-i", os.path.join(work, "mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", cut]); said("video")
    bad, res = checks(tl, cut, m); json.dump({**res, "fails": bad}, open(os.path.join(out, "checks.json"), "w"), indent=1); said("checks")
    if bad:
        die("the finished file fails:\n  " + "\n  ".join(bad))
    print(f"DONE {cut} ({res['seconds']} s, {res['lufs']} LUFS). TikTok AI label: ON (the anchor is an AI voice). Not posted: Max posts it.")


if __name__ == "__main__":
    main()
