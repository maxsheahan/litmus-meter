#!/usr/bin/env python3
"""Polish gates for the Deep Dive / headlines video (Max 2026-12-18: "captures have to look sharp... the facts page has to be
visually impressive... look at our Kennedy shorts"). Seven deterministic checks; each one fails the run. Pure functions, so
every one has a fixture test (test_polish.py). Bound to productions dated POLISH_FROM or later (plan.py sets
timeline["polish_required"]); older pieces are untouched.
  1 captures crisp        crisp_problems     capture PNG at least 2x the output box, never upscaled
  2 facts card dark       facts_card_problems the facts beat on screen is the dark styled card (PR 130), not a plain list
  3 no flashing           flash_problems     cards hold words/4 + 0.7 s (rubric.dwell_need); at most 2 new elements in any 1 s
  4 beat after the hook   hook_gap_problems  >= 0.5 s of quiet between the spoken hook and the first facts item
  5 music starts once     music_problems     audio cross-correlation finds ONE theme onset at 0: no restart, no doubling
  6 people have faces     people_problems    every person named on screen has a photo and a name card (production "people")
  7 TikTok cover fits     cover_problems     cover is 1080x1920 and its centre 810x1440 (y 240-1680) is the thumbnail
  8 question early        spine_problems     (from 2026-12-19, plan.py) the spine question is asked by 40 s of the finished
                                             video (cold open included) and before the headline cards; the headline-card
                                             beat is voiced in 16 s or less (Max 2026-12-18 on the Massie video)
"""
import os, re, sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import facts_block  # noqa: E402

POLISH_FROM = "2026-12-18"
CRISP_MIN = 2.0                      # source pixels per output pixel
MAX_NEW, NEW_WINDOW = 2, 1.0         # at most 2 new elements inside any 1 s
HOOK_GAP = 0.5
DARK_BG, DARK_MIN = 0x30, 0.85       # dark card: 85% of the frame under 0x30 on every channel
TAB_MIN = 0.002                      # and the orange "Just the facts" tab (F07F2A) on at least 0.2% of it
COVER_BOX, COVER_DIFF = (135, 240, 945, 1680), 14.0   # tiktok_cover_box: the thumbnail shrunk to 810x1440, centred
ONSET_MAX, EXTRA_PEAK = 0.1, 0.5     # theme starts within 0.1 s of file 0; any peak the bed itself does not explain, over 0.5, fails


def crisp_problems(tl):
    out = []
    for b in tl["beats"]:
        for it in b["items"]:
            if it.get("kind") != "img": continue
            sw = it.get("src_w")
            if sw is None: out.append(f"{b['id']} graphic {it['name']}: capture width not recorded, cannot prove it is sharp (re-run capture.mjs)")
            elif sw < CRISP_MIN * it["w"]: out.append(f"{b['id']} graphic {it['name']} is a {sw:.0f} px capture drawn {it['w']:.0f} px wide ({sw / it['w']:.1f}x, needs {CRISP_MIN:.0f}x): it would look soft; capture at a higher scale or rebuild it as our own chip")
    return out


def flash_problems(tl):
    """Dwell is rubric.lint_timeline; this is the pile-up half: no more than 2 elements arriving in any 1 s (the facts card is one element)."""
    t = []
    for b in tl["beats"]:
        ins = [i["tin"] for i in b["items"]]
        t += [min(ins)] if b["id"] == "facts" and ins else ins
    if (tl.get("echo") or {}).get("tin") is not None: t.append(tl["echo"]["tin"])
    if (tl.get("payoff") or {}).get("tin") is not None: t.append(tl["payoff"]["tin"])
    t.sort()
    for i, a in enumerate(t):
        n = sum(1 for x in t[i:] if x < a + NEW_WINDOW - 1e-9)
        if n > MAX_NEW: return [f"{n} new elements arrive within 1 s from {a:.2f} s (limit {MAX_NEW}): stagger them or drop one, that reads as flashing"]
    return []


def hook_gap_problems(tl):
    segs = tl.get("segs") or {}
    fb = next((b for b in tl["beats"] if b["id"] == "facts" and b["items"]), None)
    if not segs or not fb: return []
    title = min(segs.values(), key=lambda s: s["start"])
    gap = min(i["tin"] for i in fb["items"]) - (title["vs"] + title["secs"])
    return [f"only {gap:.2f} s between the spoken hook and the first facts card (needs {HOOK_GAP} s): give the hook a beat to land"] if gap < HOOK_GAP - 1e-6 else []


SPINE_FROM = "2026-12-19"
QUESTION_BY, HEADLINES_MAX = 40.0, 16.0   # Max 2026-12-18: too many headlines before the hook is a failure; question by ~40 s. The approved Massie v2 voiced its card beat in ~15 s (framing line plus four cards), so 16 s is the ceiling


def _card_beat(prod):
    G = prod.get("graphics", {})
    for b in prod.get("beats", [])[1:]:
        if sum(1 for it in b.get("show", []) if G.get(it.get("g"), {}).get("card")) >= 2: return b
    return None


def spine_problems(prod, tl):
    """[errors] Max 2026-12-18 (Massie v1 put the question at 61 s behind a wall of headlines; v2 at 38 s with ~12 s of
    headlines was the fix): the first beat after the facts whose line asks a question ("?") is the spine question. Its first
    spoken word lands by QUESTION_BY seconds of the finished video (the cold open's seconds count), it comes before the
    beat that shows the headline cards, and that beat is voiced in HEADLINES_MAX seconds or less."""
    if str(prod.get("date", "")) < SPINE_FROM: return []
    beats = prod.get("beats", [])
    if facts_block.is_dd30(prod):  # the 30-second cut: the voiced title is the spine question (deep-dive-30s.md beat 2)
        return [] if beats and "?" in str(beats[0].get("line", "")) else ['dd30: the title (first beat) is the spine question and ends in "?"']
    segs = tl.get("segs") or {}
    q = next((b for b in beats[2:] if "?" in str(b.get("line", ""))), None)
    if q is None: return ['no spine question: a beat after "facts" must ask the Deep Dive\'s question in plain words (ending in "?")']
    out = []
    co = prod.get("cold_open") or {}
    lead = float(co.get("secs", 0) or 0) if not co.get("skip") else 0.0
    if q["id"] in segs:
        at = segs[q["id"]]["vs"] + lead
        if at > QUESTION_BY + 1e-6:
            out.append(f'the spine question (beat {q["id"]}) starts at {at:.1f} s of the finished video ({lead:.1f} s cold open + {segs[q["id"]]["vs"]:.1f} s), after {QUESTION_BY:.0f} s: cut or move what comes before it')
    cb = _card_beat(prod)
    if cb is not None:
        ids = [b.get("id") for b in beats]
        if ids.index(cb["id"]) < ids.index(q["id"]):
            out.append(f'the headline cards (beat {cb["id"]}) come before the spine question (beat {q["id"]}): ask the question first')
        if cb["id"] in segs and segs[cb["id"]]["secs"] > HEADLINES_MAX + 1e-6:
            out.append(f'the headline-card beat {cb["id"]} is voiced for {segs[cb["id"]]["secs"]:.1f} s (limit {HEADLINES_MAX:.0f} s): fewer cards or a shorter line')
    return out


def timeline_problems(tl):
    if not tl.get("polish_required"): return []
    return crisp_problems(tl) + flash_problems(tl) + hook_gap_problems(tl)


def facts_card_problems(rgb):
    """rgb: HxWx3 uint8 frame from the middle of the facts beat. The Shorts card (intro_render.mjs dark): #0F1014 full frame, orange tab."""
    a = rgb.astype(np.int16)
    dark = float((a.max(axis=2) < DARK_BG).mean())
    tab = float(((np.abs(a[..., 0] - 0xF0) < 24) & (np.abs(a[..., 1] - 0x7F) < 24) & (np.abs(a[..., 2] - 0x2A) < 28)).mean())
    out = []
    if dark < DARK_MIN: out.append(f"the facts screen is {dark:.0%} dark (needs {DARK_MIN:.0%}): it is not the dark Just the facts card (PR 130)")
    if tab < TAB_MIN: out.append(f"no orange Just the facts tab on the facts screen ({tab:.2%} orange, needs {TAB_MIN:.1%}): it is a plain list, not the styled card")
    return out


def _xcorr(tpl, sig):
    n = 1 << int(np.ceil(np.log2(len(sig) + len(tpl))))
    c = np.fft.irfft(np.fft.rfft(sig, n) * np.conj(np.fft.rfft(tpl, n)), n)[:len(sig)]
    e = np.sqrt(np.convolve(sig.astype(np.float64) ** 2, np.ones(len(tpl)), "full")[len(tpl) - 1:len(sig)] + 1e-9)
    c = c[:len(e)] / (e * np.sqrt(float((tpl.astype(np.float64) ** 2).sum()) + 1e-9))
    return c


def music_problems(bed, mix, sr, tpl_secs=6.0, offset=0.0):
    """bed: the theme file, mix: the finished file's audio, both mono float at rate sr, bed trimmed to the mix's length. The theme's first
    tpl_secs are slid along the mix (normalised cross-correlation) and along the bed itself; a peak in the mix that the bed's own
    repetition does not explain is a second onset (a restart or a doubled copy)."""
    k = int(offset * sr); bed = np.concatenate([np.zeros(k, bed.dtype), bed]) if k else bed  # bed starts at the offset in the mix
    n = min(len(bed), len(mix)); bed, mix = bed[:n], mix[:n]
    tpl_src = bed[k:] if k else bed
    tpl = tpl_src[:int(tpl_secs * sr)]
    rm, rb = _xcorr(tpl, mix), _xcorr(tpl, bed)
    top = int(np.argmax(rm >= 0.9 * rm.max())); out = []  # first strong peak: a looping bed repeats, the first copy is the onset
    # offset: a cold open (cold_open.py) puts the one onset right after the clip, so the bed is compared from there
    if abs(top / sr - offset) > ONSET_MAX: out.append(f"the theme's first onset is at {top / sr:.2f} s, not at {'the start of the file' if not offset else f'{offset:.2f} s, right after the cold open'} (limit {ONSET_MAX} s)")
    guard = int(0.03 * sr)
    extra = [i for i in np.where(rm >= EXTRA_PEAK)[0] if abs(i - top) > guard and rb[min(i, len(rb) - 1)] < EXTRA_PEAK]
    if extra:
        out.append(f"a second theme onset at {extra[0] / sr:.2f} s (correlation {rm[extra[0]]:.2f}): the music restarted or doubled; it must start once, from file 0")
    return out


def _last(name):
    return name.split()[-1].lower()


def people_problems(prod, dd):
    """Every person the page names (spine.people, else justFacts.who) who appears on screen needs a face and a name card:
    prod["people"] = [{"name", "photo" (an existing file; autofill.py makes it absolute), "name_card": true}]. On-screen text = title, hook, strips, quotes, cites, payoff."""
    if str(prod.get("date", "")) < POLISH_FROM: return []
    names = [str(x) for x in ((dd.get("spine") or {}).get("people") or [])] or [str(w.get("name", "")) for w in ((dd.get("justFacts") or {}).get("who") or [])]
    shown = [prod.get("title", {}).get("lines") and " ".join(prod["title"]["lines"]) or "", prod.get("thumbnail", {}).get("hook", "")]
    for b in prod.get("beats", []):
        for it in b.get("show", []):
            shown += [str(it.get(k, "")) for k in ("strip", "quote", "cite", "stat", "label")]
    cl = prod.get("closing", {})
    shown += list((cl.get("payoff") or {}).get("lines", [])) + [str((cl.get(k) or {}).get(f, "")) for k in ("pull_quote", "echo") for f in ("text", "cite")]
    text = " ".join(shown).lower()
    have = {_last(p.get("name", "")): p for p in prod.get("people", []) if p.get("name")}
    out = []
    for n in names:
        if not n.strip() or not re.search(r"\b" + re.escape(_last(n)) + r"\b", text): continue
        p = have.get(_last(n))
        if not p: out.append(f'{n} is named on screen but has no entry in "people" (face + name card)')
        elif not str(p.get("photo", "")).strip(): out.append(f"{n} is named on screen with no face photo")
        elif not os.path.isfile(str(p["photo"])): out.append(f'{n}\'s face photo "{p["photo"]}" is not a file here (plan.py drops it silently): run autofill.py with portraits.json so photos are absolute paths')
        elif p.get("name_card") is not True: out.append(f"{n} is named on screen with no name card")
    return out


def cover_problems(cover_rgb, thumb_rgb810):
    """cover_rgb: the TikTok cover as 1920x1080x3 array; thumb_rgb810: the uploaded thumbnail resized to 1440x810x3."""
    if cover_rgb.shape[:2] != (1920, 1080): return [f"TikTok cover is {cover_rgb.shape[1]}x{cover_rgb.shape[0]}, not 1080x1920"]
    x0, y0, x1, y1 = COVER_BOX
    d = float(np.abs(cover_rgb[y0:y1, x0:x1].astype(np.int16) - thumb_rgb810.astype(np.int16)).mean())
    return [f"the TikTok cover's 3:4 centre (y {y0}-{y1}) is not the thumbnail (mean difference {d:.1f}, limit {COVER_DIFF:.0f}): words or faces would be cut off"] if d > COVER_DIFF else []


def _raw(args):
    import subprocess
    return subprocess.check_output(["ffmpeg", "-v", "error", *args, "-"])


def file_problems(final, bed, thumb=None, cover=None, facts_at=None, offset=0.0):
    """The checks that read the finished file: dark facts card at facts_at seconds (if given), one theme onset, TikTok cover (if given)."""
    out, SR = [], 8000
    if facts_at is not None:
        fr = np.frombuffer(_raw(["-ss", f"{facts_at:.2f}", "-i", final, "-frames:v", "1", "-vf", "scale=270:480,format=rgb24", "-f", "rawvideo"]), np.uint8).reshape(480, 270, 3)
        out += facts_card_problems(fr)
    audio = lambda *a: np.frombuffer(_raw([*a, "-ac", "1", "-ar", str(SR), "-f", "f32le"]), np.float32)
    mix = audio("-i", final)
    out += music_problems(audio("-t", f"{len(mix) / SR:.2f}", "-i", bed), mix, SR, offset=offset)
    if cover is not None:
        import os
        if not os.path.exists(cover): out.append("no thumb-tiktok-cover.jpg: thumb_card.mjs writes it next to thumb.jpg (TikTok keeps only the 3:4 centre)")
        else:
            im = lambda p, sz: np.frombuffer(_raw(["-i", p, "-vf", f"scale={sz},format=rgb24", "-f", "rawvideo"]), np.uint8)
            out += cover_problems(im(cover, "1080:1920").reshape(1920, 1080, 3), im(thumb, "810:1440").reshape(1440, 810, 3))
    return out


if __name__ == "__main__":
    import argparse, sys
    a = argparse.ArgumentParser(description="Polish gates on a finished video: one theme onset, TikTok cover, optional dark facts card. Exit 1 on any failure.")
    a.add_argument("final"); a.add_argument("bed"); a.add_argument("--thumb"); a.add_argument("--cover"); a.add_argument("--facts-at", type=float); a.add_argument("--offset", type=float, default=0.0, help="seconds of cold open before the theme")
    r = a.parse_args()
    f = file_problems(r.final, r.bed, r.thumb, r.cover, r.facts_at, r.offset)
    print("polish: FAIL\n  " + "\n  ".join(f) if f else "polish: PASS"); sys.exit(1 if f else 0)
