#!/usr/bin/env python3
"""check_turns: fail when a speaker change in the spec sits inside one speaker's continuous speech.

Max 12-17 (Warren/Lutnick Shorts): the fixture's turn list put the host label in the middle of Lutnick's answer, so the
meter switched to Warren halfway through his first reply. Turns are typed by hand from a transcript with no speaker marks.
Check: at every speaker change, the median pitch (f0) of the speech just before and just after the boundary must differ by
at least --min-jump Hz (a female host and a male guest differ by about 100 Hz). Same voice on both sides = fail.
Same-sex pairs cannot be judged by pitch: use a diarization check instead.

Second check, from the footage (Senate camera follows the speaker): a page labelled host must show the host (Warren's
teal blazer) in at least one frame, and a page labelled guest must not show the host in every frame. Camera lag makes a
single frame unreliable, so only a whole page without (host) or with (guest) the host on screen fails.
Pitch alone is advisory (a loud guest raises his pitch): boundaries without a jump are listed under "review" and the
builder listens to them. A FAIL is a footage contradiction. Usage: check_turns.py <dash-spec.json> <clip.wav> <clip.mp4>
[--min-jump 30] [--host-frame host.jpg --guest-frame guest.jpg] (frames of each person on camera: for a host who does not wear Warren's teal blazer). Exit 1 on a footage contradiction. numpy + Pillow + ffmpeg.
"""
import json, subprocess, sys, tempfile, wave, glob, os
import numpy as np


def f0(seg, sr):
    seg = seg - seg.mean()
    if np.sqrt((seg ** 2).mean()) < 300:
        return None
    ac = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = int(sr / 300), int(sr / 70)
    k = lo + int(np.argmax(ac[lo:hi]))
    return sr / k if ac[k] > 0.3 * ac[0] else None


def span_f0(x, sr, t0, t1):
    v, t = [], max(0.0, t0)
    while t + 0.04 <= t1:
        a = f0(x[int(t * sr):int((t + 0.04) * sr)].astype(float), sr)
        if a:
            v.append(a)
        t += 0.04
    return float(np.median(v)) if len(v) >= 8 else None


def check(spec, x, sr, min_jump=30.0, win=0.8):
    pages = [p for p in spec["pages"] if not p.get("ack")]
    bad, unsure = [], []
    for a, b in zip(pages, pages[1:]):
        if a["role"] == b["role"]:
            continue
        t = b["t0"]
        before = span_f0(x, sr, max(a["t0"], t - win), t - 0.05)
        after = span_f0(x, sr, t + 0.02, min(b["t1"], t + win))
        rec = {"t": round(t, 2), "from": a["role"], "to": b["role"],
               "f0_before": None if before is None else round(before), "f0_after": None if after is None else round(after),
               "text_after": " ".join(w["w"] for w in b["words"])[:50]}
        if before is None or after is None:
            unsure.append(rec)
        elif abs(before - after) < min_jump:
            bad.append(rec)
    return bad, unsure


def _hist(img):
    """16-bin-per-channel colour histogram of a 160x90 RGB frame, as shares (a look for the person on camera)."""
    a = np.array(img.convert("RGB").resize((160, 90))).reshape(-1, 3)
    return np.concatenate([np.bincount(a[:, c] // 16, minlength=16) for c in range(3)]) / len(a)


def host_on_screen(video, t0, t1, refs=None):
    """fraction of frames in [t0,t1] showing the host. Default: the teal blazer covers more than 3% of the frame (Warren).
    With refs = {"host": host.jpg, "guest": guest.jpg} (frames of each person on camera, any host: Kennedy), a frame is the host's
    when its colour histogram is nearer the host reference than the guest reference (Max 12-17, Kennedy/Lutnick: no blazer rule)."""
    from PIL import Image
    if refs:
        hh, gh = _hist(Image.open(refs["host"])), _hist(Image.open(refs["guest"]))
    else:
        hh = gh = None
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(max(t1 - t0, 0.3)), "-i", video, "-vf", "fps=4,scale=160:90",
                    os.path.join(d, "f%03d.png")], check=True)
    hits = []
    for f in sorted(glob.glob(os.path.join(d, "f*.png"))):
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if hh is not None:
            h = _hist(Image.fromarray(a.astype(np.uint8)))
            hits.append(np.abs(h - hh).sum() < np.abs(h - gh).sum())
        else:
            hits.append(((a[..., 2] > a[..., 0] + 40) & (a[..., 1] > a[..., 0] + 10)).mean() > 0.03)
        os.remove(f)
    os.rmdir(d)
    return sum(hits) / len(hits) if hits else None


def check_footage(spec, video, refs=None):
    refs = refs or spec.get("footage_refs")
    bad = []
    for p in spec["pages"]:
        if p.get("ack") or p["t1"] - p["t0"] < 2.5:
            continue
        frac = host_on_screen(video, p["t0"], p["t1"], refs)
        if frac is None:
            continue
        host = p["role"] in ("host", "interviewer")
        if (host and frac == 0) or (not host and frac == 1):
            bad.append({"t0": round(p["t0"], 2), "t1": round(p["t1"], 2), "label": p["role"], "host_on_screen": round(frac, 2),
                        "text": " ".join(w["w"] for w in p["words"])[:50]})
    return bad


def main(argv):
    a = [s for s in argv if not s.startswith("--")]
    mj = float(argv[argv.index("--min-jump") + 1]) if "--min-jump" in argv else 30.0
    if "--min-jump" in argv:
        a = [s for s in a if s != argv[argv.index("--min-jump") + 1]]
    for fl in ("--host-frame", "--guest-frame"):
        if fl in argv:
            a = [s for s in a if s != argv[argv.index(fl) + 1]]
    spec = json.load(open(a[0]))
    w = wave.open(a[1])
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    if w.getnchannels() > 1:
        x = x[:: w.getnchannels()]
    review, unsure = check(spec, x, w.getframerate(), mj)
    refs = {"host": argv[argv.index("--host-frame") + 1], "guest": argv[argv.index("--guest-frame") + 1]} if "--host-frame" in argv else None
    bad = check_footage(spec, a[2], refs) if len(a) > 2 else []
    print(json.dumps({"turn_check": "fail" if bad else "ok", "footage_contradictions": bad, "pitch_review": review, "unsure": unsure}, indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
