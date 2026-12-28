#!/usr/bin/env python3
"""Step 4 of the headlines video: voice every beat in the LITMUS anchor voice and time its words. No model calls
besides the text-to-speech itself.

Usage:
  python3 voice.py <production.json> <work-dir> [--cache DIR] [--dry]
  python3 voice.py --seed <dir> [--cache DIR]     add an existing build's lines.json + <seg>.wav to the cache
Writes <work-dir>/vo/<seg>.wav (b0.., then "signoff") and <work-dir>/vo/voice.json:
  {"segs": [{"seg", "text", "secs", "iv": [[a, b, "words spoken in a..b"], ...], "cached": bool}], "billed": N}
Cache: a line is voiced once. Its wav is kept under its text's hash (voice id + model + text), so a re-run with the
same line is never re-billed (the outline Max approved 2026-12-16: "unchanged lines aren't re-billed").
--dry prints which lines would be billed and exits.
Spoken intervals come from silencedetect (-35 dB, 0.2 s); each pause is matched to the nearest punctuation break in
the text by its share of the speaking time (a word break when no punctuation is near), so a cue lands on its word.
A line with a pause in it is also heard back (whisper-cli from setup.sh): the words heard on each side of a pause decide
the split. 2026-12-27: the anchor paused inside a sentence and the captions ran up to 2.5 s ahead of the voice.
"""
import array, hashlib, json, math, os, re, shutil, subprocess, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from story_vo import VOICE, TRIM  # noqa: E402  same anchor voice and trim as the Deep Dive video
import align_words  # noqa: E402

MODEL = "eleven_v4"
SETTINGS = {"stability": 0.5, "similarity_boost": 0.8, "style": 0}
CACHE = os.path.expanduser(os.environ.get("HEADLINES_VO_CACHE", "~/.cache/litmus-headlines-vo"))
NOISE, MIN_PAUSE = "-35dB", 0.2
HEARD_MIN = 0.35  # share of a line's words that must be heard ("litmusreport.com" for "litmus report dot com" is already 0.5 on the sign-off)


def key(text):
    return hashlib.sha256(f"{VOICE}|{MODEL}|{text.strip()}".encode()).hexdigest()[:24]


def spoken(text, say):
    """The words sent to the voice: production.json "say" maps a written name to how the anchor says it (Max 12-20:
    "Ghislaine" -> "Jih-lane"). Captions, cues and the cache key's display text keep the written words."""
    for w, p in (say or {}).items():
        text = re.sub(rf"\b{re.escape(w)}\b", p, text)
    return text


def segments(prod):
    segs = [{"seg": b["id"], "text": b["line"], **({"bite": b["bite"]} if b.get("bite") else {})} for b in prod["beats"]]
    segs.append({"seg": "signoff", "text": prod["signoff"]["line"]})
    return segs


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def levels(wav, ms=10):
    """Loudness (dB) of each ms-long slice of the wav."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "48000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a, n = array.array("h", raw), 48 * ms
    return [20 * math.log10(math.sqrt(sum(x * x for x in a[i:i + n]) / n) / 32768 + 1e-5) for i in range(0, len(a) - n + 1, n)]


def clipped(lv):
    """(starts_cut, end_s) for a take's 10 ms levels. Max 2026-12-23 heard the anchor clipped: one take began inside its
    first word, and one ended on a chopped half-sound after the last word. starts_cut: the first 10 ms is already at
    speech level. end_s: where to mute the take (its length and every cue stay) when a sound under 0.15 s follows 0.25 s of quiet at the end, else None."""
    starts_cut = bool(lv) and lv[0] > -26
    i = len(lv)
    while i and lv[i - 1] > -50: i -= 1
    q = i
    while q and lv[q - 1] <= -50: q -= 1
    stray = 0 < len(lv) - i < 15 and i - q >= 25 and q > 0
    return starts_cut, (q + 8) / 100 if stray else None


def speech(wav):
    """Speaking intervals [(a, b)] in the wav, from its pauses."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", f"silencedetect=noise={NOISE}:d={MIN_PAUSE}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    D = dur(wav)
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    pauses = [(a, b) for a, b in zip(st, en) if a > 0.05 and b < D - 0.05]
    iv, t = [], 0.0
    for a, b in pauses:
        iv.append((t, a)); t = b
    iv.append((t, D))
    return [(round(a, 3), round(b, 3)) for a, b in iv if b - a > 0.05]


def hear_words(wav, saved=None):
    """[{"w", "t0", "t1"}] heard in the wav (whisper-cli). Kept in `saved`, so a cached take is heard once. Raises when
    whisper is missing: captions nobody timed against the voice are not timed captions."""
    if saved and os.path.exists(saved): return json.load(open(saved))
    wh, model = os.environ.get("WHISPER"), os.environ.get("WHISPER_MODEL")
    if not (wh and model and os.path.exists(wh) and os.path.exists(model)):
        raise RuntimeError("voice: whisper missing: run `source ~/shorts-env/env.sh` (pipeline/setup.sh) so the captions can be timed to the voice")
    with tempfile.TemporaryDirectory() as t:
        w = os.path.join(t, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-af", "apad=pad_dur=0.7", w], check=True)
        subprocess.run([wh, "-m", model, "-f", w, "-ml", "1", "-sow", "-oj", "-of", os.path.join(t, "a")], capture_output=True, check=True)
        rows = json.load(open(os.path.join(t, "a.json"), encoding="utf8", errors="replace"))["transcription"]
    words = [{"w": r["text"].strip(), "t0": r["offsets"]["from"] / 1000, "t1": r["offsets"]["to"] / 1000} for r in rows if align_words.norm(r["text"])]
    if saved: json.dump(words, open(saved, "w"))
    return words


def split_heard(text, iv, heard):
    """split_text, decided by the words heard on each side of every pause. Returns (split, share of the line's words
    heard). Where words next to a pause were misheard ("10" for "Ten"), the break goes to punctuation among them."""
    words = text.split()
    at = align_words.align(words, heard) if heard else []
    share = sum(w["matched"] for w in at) / len(words)
    if share < HEARD_MIN: return split_text(text, iv), share
    known = [i for i, w in enumerate(at) if w["matched"]]
    out, s = [], 0
    for (a, b), (c, _) in zip(iv, iv[1:]):
        # heard times are off by up to ~0.5 s beside a pause, so a word that close to it may belong to either side
        lo = max([i for i in known if at[i]["t0"] < b - 0.25] + [s - 1])
        hi = min([i for i in known if i > lo and at[i]["t0"] > c + 0.25] + [len(words)])
        cand = [i for i in range(max(lo, s), hi) if i < len(words) - 1]
        ends = [i for i in cand if re.search(r"[.?!:;,]['\u2019\"\u201d]?$", words[i])]
        if not cand:  # no new word was heard before this pause: the words go on in the next stretch
            continue
        cut = min(ends or cand, key=lambda i: abs(at[i + 1]["t0"] - c))
        out.append([a, b, " ".join(words[s:cut + 1])]); s = cut + 1
    first = next(a for a, _ in iv if not out or a >= out[-1][1])
    out.append([first, iv[-1][1], " ".join(words[s:])])
    return out, share


def timed(seg, wav, saved=None):
    """The line's spoken intervals with their words. An anchor line that is not heard in its own take stops the run."""
    iv = speech(wav)
    if len(iv) == 1 or len(seg["text"].split()) == 1: return split_text(seg["text"], iv)
    out, share = split_heard(seg["text"], iv, hear_words(wav, saved))
    if share < HEARD_MIN:
        said = f'voice: {seg["seg"]}: only {share:.0%} of the words were heard in the audio, so its captions cannot be timed to the voice'
        if not seg.get("bite"): sys.exit(said + "; listen to the take, then re-voice or reword the line")
        print(said + "; check this clip's captions against its sound by eye")
    return out


def split_text(text, iv):
    """Give each speaking interval its words: each pause goes to the punctuation break nearest its share of the
    speaking time (a word break if no punctuation is within 12% of the line)."""
    words = text.split()
    n = len(words)
    if len(iv) == 1 or n == 1:
        return [[iv[0][0], iv[-1][1], text]]
    pos, acc = [], 0
    for w in words:
        acc += len(w) + 1; pos.append(acc)  # char position after each word
    L = pos[-1]
    punct = [i for i, w in enumerate(words[:-1]) if re.search(r"[.?!:;,]['’\"”]?$", w)]
    speak = sum(b - a for a, b in iv)
    cuts, used, t = [], set(), 0.0
    for j in range(len(iv) - 1):
        t += iv[j][1] - iv[j][0]
        c = L * t / speak
        cand = [i for i in punct if i not in used and (not cuts or i > cuts[-1])]
        best = min(cand, key=lambda i: abs(pos[i] - c)) if cand else None
        if best is None or abs(pos[best] - c) > 0.12 * L:
            cand = [i for i in range(n - 1) if i not in used and (not cuts or i > cuts[-1])]
            if not cand:
                break
            best = min(cand, key=lambda i: abs(pos[i] - c))
        cuts.append(best); used.add(best)
    out, s = [], 0
    for j, c in enumerate(cuts):
        out.append([iv[j][0], iv[j][1], " ".join(words[s:c + 1])]); s = c + 1
    k = len(cuts)
    out.append([iv[k][0], iv[-1][1], " ".join(words[s:])])
    return out


def tts(text, prev, nxt, mp3):
    body = {"text": text, "model_id": MODEL, "voice_settings": SETTINGS}
    if prev: body["previous_text"] = prev
    if nxt: body["next_text"] = nxt
    k = os.environ.get("ELEVENLABS_API_KEY")  # none in the cloud: the proxy adds it. Never printed.
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                                 headers={**({"xi-api-key": k} if k else {}), "Content-Type": "application/json", "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as r:
        billed = int(r.headers.get("x-character-count") or r.headers.get("character-cost") or len(text))
        open(mp3, "wb").write(r.read())
    return billed


def seed(src, cache):
    os.makedirs(cache, exist_ok=True)
    n = 0
    for x in json.load(open(os.path.join(src, "lines.json"))):
        w = os.path.join(src, x["seg"] + ".wav")
        if os.path.exists(w):
            shutil.copyfile(w, os.path.join(cache, key(x["text"]) + ".wav")); n += 1
    print(f"voice: seeded {n} lines into {cache}")


def main():
    a = sys.argv[1:]
    cache = a[a.index("--cache") + 1] if "--cache" in a else CACHE
    if a and a[0] == "--seed":
        return seed(a[1], cache)
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    prod = json.load(open(a[0])); out = os.path.join(a[1], "vo")
    os.makedirs(out, exist_ok=True); os.makedirs(cache, exist_ok=True)
    segs = segments(prod)
    say = prod.get("say") or {}
    texts = ["" if s.get("bite") else spoken(s["text"], say) for s in segs]
    todo = [s["seg"] for i, s in enumerate(segs) if not s.get("bite") and not os.path.exists(os.path.join(cache, key(texts[i]) + ".wav"))]
    if "--dry" in a:
        print(json.dumps({"to_bill": todo, "chars": sum(len(s["text"]) for s in segs if s["seg"] in todo)})); return
    billed = 0
    for i, s in enumerate(segs):
        if s.get("bite"):  # a sound clip: footage.py cut its own audio; the anchor never reads it
            w = os.path.join(out, s["seg"] + ".wav")
            if not os.path.exists(w): sys.exit(f'voice: {s["seg"]} is a sound clip with no audio; run footage.py audio first')
            s.update(cached=True, secs=round(dur(w), 3), iv=timed(s, w))
            continue
        c = os.path.join(cache, key(texts[i]) + ".wav")
        s["cached"] = os.path.exists(c)
        if not s["cached"]:
            mp3, take = c[:-4] + ".mp3", c[:-4] + ".take.wav"
            for n in range(3):
                billed += tts(texts[i], " ".join(t for t in texts[:i] if t), texts[i + 1] if i + 1 < len(texts) else "", mp3)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", TRIM, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", take], check=True)
                if not clipped(levels(take))[0]: break
            else:
                os.remove(take); sys.exit(f'voice: {s["seg"]} starts inside its first word in 3 takes; reword the start of "{texts[i][:40]}"')
            os.replace(take, c)
        w = os.path.join(out, s["seg"] + ".wav")
        cut, end = clipped(levels(c))
        if cut: sys.exit(f'voice: {s["seg"]} (saved take) starts inside its first word; delete {c} and run again')
        if end: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", c, "-af", f"atrim=0:{end:.2f},apad=whole_dur={dur(c)}", "-c:a", "pcm_s16le", w], check=True)
        else: shutil.copyfile(c, w)
        s["secs"] = round(dur(w), 3)
        s["iv"] = timed(s, w, c[:-4] + ".words.json")
    json.dump({"segs": segs, "billed": billed}, open(os.path.join(out, "voice.json"), "w"), indent=1)
    print(json.dumps({"segs": len(segs), "cached": sum(s["cached"] for s in segs), "billed_chars": billed}))


if __name__ == "__main__":
    main()
